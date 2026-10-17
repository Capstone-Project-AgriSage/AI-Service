"""Transfer learning in two stages (AI master document §19), then evaluation of the best epoch.

    python -m training.train --split splits/mendeley-hx6f852hw4-v2-v1.csv --arch mobilenet_v2

Stage 1 trains only the new head on a frozen ImageNet backbone; stage 2 unfreezes everything with a small learning
rate. The epoch kept is the one with the best validation macro F1 (never the test set). Everything lands in
runs/<time>-<arch>[-<name>]/: config, per-epoch history, best weights, and the logits of val / test / ood for
`training.evaluate` (run automatically at the end).
"""

import argparse
import copy
import csv
import json
import random
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
from sklearn.metrics import f1_score
from torch import nn
from torch.utils.data import DataLoader, WeightedRandomSampler

from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import ARCHITECTURES, build_model, head_parameters, pick_device, set_backbone_trainable
from training.backgrounds import MASK_VERSION, PaperMasks
from training.data import AUGMENT_LEVELS, PAPER_MODES, CachedPhotos, read_split, source_balanced_weights
from training.prepare import cache_dir
from training.provenance import file_sha256, git_commit

RUNS_DIR = Path("runs")


def seed_everything(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def class_weights(targets: list[int], mode: str) -> torch.Tensor | None:
    if mode == "none":
        return None
    counts = Counter(targets)
    total = len(targets)
    return torch.tensor([total / (len(CLASS_CODES) * counts[i]) for i in range(len(CLASS_CODES))], dtype=torch.float32)


def keep_frozen_batchnorm_in_eval(model: nn.Module) -> None:
    """A frozen backbone keeps its ImageNet BatchNorm statistics instead of drifting on small batches."""
    for module in model.modules():
        if isinstance(module, nn.modules.batchnorm._BatchNorm) and not any(
            p.requires_grad for p in module.parameters()
        ):
            module.eval()


def run_epoch(model, loader, device, criterion, optimizer=None, scaler=None) -> tuple[float, np.ndarray, np.ndarray]:
    """One pass. Trains when an optimizer is given. Returns (mean loss, logits, targets)."""
    training = optimizer is not None
    model.train(training)
    if training:
        keep_frozen_batchnorm_in_eval(model)
    total_loss, all_logits, all_targets = 0.0, [], []
    use_amp = device.type == "cuda"
    with torch.set_grad_enabled(training):
        for images, targets in loader:
            images = images.to(device, non_blocking=True)
            targets = targets.to(device, non_blocking=True)
            with torch.autocast(device_type=device.type, dtype=torch.float16, enabled=use_amp):
                logits = model(images)
            known = targets >= 0
            loss = criterion(logits.float()[known], targets[known]) if known.any() else None
            if training:
                optimizer.zero_grad(set_to_none=True)
                scaler.scale(loss).backward()
                scaler.step(optimizer)
                scaler.update()
            if loss is not None:
                total_loss += loss.item() * int(known.sum())
            all_logits.append(logits.float().detach().cpu().numpy())
            all_targets.append(targets.cpu().numpy())
    logits = np.concatenate(all_logits) if all_logits else np.zeros((0, len(CLASS_CODES)))
    targets = np.concatenate(all_targets) if all_targets else np.zeros(0, dtype=int)
    known_count = max(1, int((targets >= 0).sum()))
    return total_loss / known_count, logits, targets


def macro_f1(logits: np.ndarray, targets: np.ndarray) -> float:
    return float(f1_score(targets, logits.argmax(axis=1), average="macro", labels=list(range(len(CLASS_CODES))),
                          zero_division=0))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--split", type=Path, required=True)
    parser.add_argument("--arch", choices=ARCHITECTURES, default="mobilenet_v2")
    parser.add_argument("--name", default="", help="short label added to the run folder")
    parser.add_argument("--input-size", type=int, default=224)
    parser.add_argument("--resize-short-side", type=int, default=0, help="eval resize; 0 means input size")
    parser.add_argument("--cache-short-side", type=int, default=320, help="must match training.prepare")
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--epochs-head", type=int, default=5)
    parser.add_argument("--epochs-finetune", type=int, default=30)
    parser.add_argument("--lr-head", type=float, default=1e-3)
    parser.add_argument("--lr-finetune", type=float, default=1e-4)
    parser.add_argument("--weight-decay", type=float, default=1e-4)
    parser.add_argument("--dropout", type=float, default=0.2)
    parser.add_argument("--class-weights", choices=("balanced", "none"), default="balanced")
    parser.add_argument("--augment", choices=AUGMENT_LEVELS, default="mild")
    parser.add_argument("--label-smoothing", type=float, default=0.0)
    parser.add_argument("--balance", choices=("none", "source-class"), default="none",
                        help="source-class: sample every class equally and its sources by the square root of their "
                             "size (replaces --class-weights)")
    parser.add_argument("--paper-background", choices=PAPER_MODES, default="keep",
                        help="replace: crop leaves on paper and swap the paper for random backgrounds in training, "
                             "the neutral colour in evaluation (needs python -m training.backgrounds first)")
    parser.add_argument("--patience", type=int, default=8, help="fine-tune epochs without a better val macro F1")
    parser.add_argument("--seed", type=int, default=42)
    # 0 = load photos in the main process. The cached photos are small, so this is fast enough, and on Windows every
    # worker process loads its own copy of torch (about 1 GB of memory each).
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--no-eval", action="store_true")
    args = parser.parse_args(argv)
    args.resize_short_side = args.resize_short_side or args.input_size
    if args.balance != "none" and args.class_weights != "none":
        # The sampler already gives every class the same share; weighting the loss as well would count it twice.
        print("--balance replaces --class-weights: class weights set to none")
        args.class_weights = "none"

    seed_everything(args.seed)
    device = pick_device(args.device)
    records = read_split(args.split)
    subsets = {s: [r for r in records if r.split == s] for s in ("train", "val", "test", "ood")}
    subsets["train"] = [r for r in subsets["train"] if r.label in CLASS_CODES]
    if not subsets["train"] or not subsets["val"]:
        raise SystemExit(f"{args.split}: needs train and val photos")

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = RUNS_DIR / "-".join(x for x in (stamp, args.arch, args.name) if x)
    run_dir.mkdir(parents=True)
    masks = PaperMasks(args.cache_short_side) if args.paper_background == "replace" else None
    # Backgrounds for leaves taken off their paper: healthy field photos of the training set, so no lesion of
    # another class (and nothing of a held-out source) can appear behind a leaf.
    background_pool = [cache_dir(r.source, args.cache_short_side) / f"{r.sha1}.jpg" for r in subsets["train"]
                       if masks is not None and r.label == "HEALTHY" and masks.get(r.source, r.sha1) is None]
    if masks is not None and not background_pool:
        print("no healthy field photo in train: paper is replaced by plain colours only")
    config = {**{k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()},
              "device": str(device), "torch": torch.__version__,
              "git_commit": git_commit(), "split_sha256": file_sha256(args.split),
              "counts": {s: len(v) for s, v in subsets.items()}, "class_labels": list(CLASS_CODES)}
    if masks is not None:
        config["paper_mask_version"] = MASK_VERSION
        config["background_pool"] = len(background_pool)
    (run_dir / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"run {run_dir} on {device}: " + ", ".join(f"{s} {len(v)}" for s, v in subsets.items()))

    def loader(split: str, train: bool) -> DataLoader:
        dataset = CachedPhotos(subsets[split], args.cache_short_side, args.input_size, args.resize_short_side, train,
                               augment=args.augment, paper=args.paper_background, masks=masks,
                               background_pool=background_pool)
        workers = args.workers if train else 0  # evaluation passes are short; extra processes cost more than they save
        sampler = None
        if train and args.balance == "source-class":
            sampler = WeightedRandomSampler(source_balanced_weights(subsets[split]), num_samples=len(dataset),
                                            replacement=True, generator=torch.Generator().manual_seed(args.seed))
        return DataLoader(dataset, batch_size=args.batch_size, shuffle=train and sampler is None, sampler=sampler,
                          num_workers=workers, pin_memory=device.type == "cuda", persistent_workers=workers > 0,
                          drop_last=False)

    train_loader, val_loader = loader("train", True), loader("val", False)
    model = build_model(args.arch, len(CLASS_CODES), pretrained=True, dropout=args.dropout).to(device)
    weights = class_weights(train_loader.dataset.targets(), args.class_weights)
    criterion = nn.CrossEntropyLoss(weight=weights.to(device) if weights is not None else None,
                                    label_smoothing=args.label_smoothing)
    scaler = torch.amp.GradScaler(device.type, enabled=device.type == "cuda")

    history, best = [], {"f1": -1.0, "loss": float("inf"), "epoch": 0, "state": None}
    head = head_parameters(model, args.arch)
    head_ids = {id(p) for p in head}
    stages = [("head", args.epochs_head), ("finetune", args.epochs_finetune)]
    epoch = 0
    for stage, epochs in stages:
        if epochs <= 0:
            continue
        if stage == "head":
            set_backbone_trainable(model, args.arch, False)
            optimizer = torch.optim.AdamW(head, lr=args.lr_head, weight_decay=args.weight_decay)
        else:
            set_backbone_trainable(model, args.arch, True)
            backbone = [p for p in model.parameters() if id(p) not in head_ids]
            optimizer = torch.optim.AdamW(
                [{"params": backbone, "lr": args.lr_finetune}, {"params": head, "lr": args.lr_finetune * 10}],
                weight_decay=args.weight_decay,
            )
        scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
        stale = 0
        for _ in range(epochs):
            epoch += 1
            started = time.time()
            train_loss, train_logits, train_targets = run_epoch(model, train_loader, device, criterion, optimizer, scaler)
            val_loss, val_logits, val_targets = run_epoch(model, val_loader, device, criterion)
            scheduler.step()
            row = {
                "epoch": epoch, "stage": stage,
                "train_loss": round(train_loss, 5), "train_acc": round(float((train_logits.argmax(1) == train_targets).mean()), 4),
                "val_loss": round(val_loss, 5), "val_acc": round(float((val_logits.argmax(1) == val_targets).mean()), 4),
                "val_macro_f1": round(macro_f1(val_logits, val_targets), 4), "seconds": round(time.time() - started, 1),
            }
            history.append(row)
            improved = row["val_macro_f1"] > best["f1"] or (
                row["val_macro_f1"] == best["f1"] and val_loss < best["loss"])
            if improved:
                best = {"f1": row["val_macro_f1"], "loss": val_loss, "epoch": epoch,
                        "state": copy.deepcopy({k: v.detach().cpu() for k, v in model.state_dict().items()})}
                stale = 0
            elif stage == "finetune":
                stale += 1
            print(f"epoch {epoch:3d} {stage:8s} loss {row['train_loss']:.4f}/{row['val_loss']:.4f} "
                  f"acc {row['train_acc']:.3f}/{row['val_acc']:.3f} val F1 {row['val_macro_f1']:.4f} "
                  f"{'*' if improved else ' '} {row['seconds']}s")
            if stage == "finetune" and stale >= args.patience:
                print(f"early stop: no better val macro F1 for {args.patience} epochs")
                break

    with open(run_dir / "history.csv", "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(history[0]))
        writer.writeheader()
        writer.writerows(history)

    model.load_state_dict(best["state"])
    torch.save(best["state"], run_dir / "best.pt")
    print(f"best epoch {best['epoch']} (val macro F1 {best['f1']:.4f})")
    for split in ("val", "test", "ood"):
        if not subsets[split]:
            continue
        _, logits, targets = run_epoch(model, loader(split, False), device, criterion)
        np.savez(run_dir / f"logits_{split}.npz", logits=logits, targets=targets,
                 paths=np.array([r.relative_path for r in subsets[split]]),
                 labels=np.array([r.label for r in subsets[split]]))
    summary = {"best_epoch": best["epoch"], "best_val_macro_f1": best["f1"], "epochs_run": epoch,
               "seconds_per_epoch": round(float(np.mean([h["seconds"] for h in history])), 2)}
    (run_dir / "train_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    if not args.no_eval:
        from training.evaluate import evaluate_run

        evaluate_run(run_dir)


if __name__ == "__main__":
    sys.exit(main())
