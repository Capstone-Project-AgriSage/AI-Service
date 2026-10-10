"""Linear probe on frozen features of a pretrained backbone: does a stronger, untouched representation travel better?

    python -m training.probe --split splits/pool-hold-hx6.csv --backbone dinov2_small --name loso-probe

Fine-tuning a small CNN on ~1,000 photos from one dataset learns the dataset (background, camera) along with the
disease. A foundation model's features, with only a linear classifier trained on top, are often more robust to that
shift. This extracts the features once per (backbone, photo), fits a logistic regression on the split's train photos,
chooses its regularisation on val only, and writes a run folder with logits_{val,test,ood}.npz like training.train, so
`training.evaluate` (calibration, policies at matched coverage) and `training.compare` work unchanged.

Hugging Face downloads go to data/hf-cache (set HF_HOME before running to move them).
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

os.environ.setdefault("HF_HOME", str(Path("data/hf-cache").resolve()))

import numpy as np
import torch
from PIL import Image
from sklearn.linear_model import LogisticRegression

from agrisage_ai.images import eval_view
from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import pick_device
from training.data import Record, read_split
from training.prepare import cache_dir
from training.provenance import file_sha256, git_commit, utf8_console

FEATURES_DIR = Path("data/features")
RUNS_DIR = Path("runs")
BACKBONES = ("dinov2_small", "dinov2_base", "clip_b16", "resnet50", "convnext_tiny")
C_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)

# Normalisation of each backbone (mean, std) and the square input it expects.
_IMAGENET = ((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))
_CLIP = ((0.4815, 0.4578, 0.4082), (0.2686, 0.2613, 0.2758))


def load_extractor(name: str, device: torch.device):
    """Returns (function from a normalised NCHW batch to an N x D feature matrix, (mean, std), input size)."""
    if name.startswith("dinov2"):
        from transformers import AutoModel

        model = AutoModel.from_pretrained(f"facebook/{name.replace('_', '-')}").to(device).eval()

        def dino(batch: torch.Tensor) -> torch.Tensor:
            tokens = model(pixel_values=batch).last_hidden_state
            return torch.cat([tokens[:, 0], tokens[:, 1:].mean(dim=1)], dim=1)

        return dino, _IMAGENET, 224
    if name == "clip_b16":
        from transformers import CLIPModel

        model = CLIPModel.from_pretrained("openai/clip-vit-base-patch16").to(device).eval()
        return (lambda batch: model.get_image_features(pixel_values=batch)), _CLIP, 224

    import torchvision

    if name == "resnet50":
        model = torchvision.models.get_model("resnet50", weights="DEFAULT")
        model.fc = torch.nn.Identity()
    elif name == "convnext_tiny":
        model = torchvision.models.get_model("convnext_tiny", weights="DEFAULT")
        model.classifier[-1] = torch.nn.Identity()
    else:
        raise ValueError(f"unknown backbone {name!r}; choose one of {', '.join(BACKBONES)}")
    model = model.to(device).eval()

    return (lambda batch: model(batch)), _IMAGENET, 224


def _batch(images: list[Image.Image], mean, std) -> torch.Tensor:
    array = np.stack([np.asarray(i, dtype=np.float32) / 255.0 for i in images])
    array = (array - np.asarray(mean, dtype=np.float32)) / np.asarray(std, dtype=np.float32)
    return torch.from_numpy(np.ascontiguousarray(array.transpose(0, 3, 1, 2)))


def extract(records: list[Record], backbone: str, cache_short_side: int, device: torch.device,
            batch_size: int = 32) -> dict[tuple[str, str], np.ndarray]:
    """Features of every photo, read from data/features/<backbone>/<source>.npz or computed and appended there."""
    wanted: dict[str, list[str]] = {}
    for r in records:
        wanted.setdefault(r.source, []).append(r.sha1)

    result: dict[tuple[str, str], np.ndarray] = {}
    extractor = None
    for source, sha1s in wanted.items():
        path = FEATURES_DIR / backbone / f"{source}.npz"
        known: dict[str, np.ndarray] = {}
        if path.exists():
            data = np.load(path, allow_pickle=False)
            known = dict(zip(data["sha1"].tolist(), data["features"]))
        missing = sorted(set(sha1s) - set(known))
        if missing:
            if extractor is None:
                extractor = load_extractor(backbone, device)
            function, (mean, std), size = extractor
            started = time.time()
            for start in range(0, len(missing), batch_size):
                chunk = missing[start:start + batch_size]
                images = []
                for sha1 in chunk:
                    with Image.open(cache_dir(source, cache_short_side) / f"{sha1}.jpg") as photo:
                        images.append(eval_view(photo.convert("RGB"), size, size))
                with torch.inference_mode(), torch.autocast(device.type, dtype=torch.float16, enabled=device.type == "cuda"):
                    features = function(_batch(images, mean, std).to(device)).float().cpu().numpy()
                known.update(zip(chunk, features))
            print(f"  {backbone}/{source}: {len(missing)} new photos in {time.time() - started:.0f}s", flush=True)
            path.parent.mkdir(parents=True, exist_ok=True)
            keys = sorted(known)
            np.savez(path, sha1=np.array(keys), features=np.stack([known[k] for k in keys]))
        result.update({(source, s): known[s] for s in set(sha1s)})
    return result


def _matrix(records: list[Record], features: dict[tuple[str, str], np.ndarray]) -> np.ndarray:
    return np.stack([features[(r.source, r.sha1)] for r in records]) if records else np.zeros((0, 1))


def _normalise(x: np.ndarray) -> np.ndarray:
    return x / np.clip(np.linalg.norm(x, axis=1, keepdims=True), 1e-8, None)


def fit_probe(train_x, train_y, val_x, val_y, class_weight="balanced"):
    """Logistic regression whose C is the one with the best val macro F1 (ties: the stronger regularisation)."""
    from sklearn.metrics import f1_score

    best, best_f1 = None, -1.0
    for c in C_GRID:
        model = LogisticRegression(C=c, max_iter=2000, class_weight=class_weight)
        model.fit(train_x, train_y)
        f1 = f1_score(val_y, model.predict(val_x), average="macro", labels=list(range(len(CLASS_CODES))), zero_division=0)
        if f1 > best_f1 + 1e-9:
            best, best_f1 = (model, c), f1
    return best[0], best[1], best_f1


def logits_of(model: LogisticRegression, x: np.ndarray) -> np.ndarray:
    """(n, 5) scores in CLASS_CODES order, with -inf-like columns for a class absent from the training split."""
    scores = np.full((len(x), len(CLASS_CODES)), -20.0)
    if len(x):
        scores[:, model.classes_] = model.decision_function(x) if len(model.classes_) > 2 else np.stack(
            [-model.decision_function(x), model.decision_function(x)], axis=1)
    return scores


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--split", type=Path, required=True)
    parser.add_argument("--backbone", choices=BACKBONES, required=True)
    parser.add_argument("--name", default="", help="run name, e.g. group.variant.s1 for training.compare")
    parser.add_argument("--cache-short-side", type=int, default=320)
    parser.add_argument("--device", default="auto")
    parser.add_argument("--no-eval", action="store_true")
    args = parser.parse_args(argv)
    utf8_console()

    device = pick_device(args.device)
    records = read_split(args.split)
    index = {code: i for i, code in enumerate(CLASS_CODES)}
    subsets = {s: [r for r in records if r.split == s] for s in ("train", "val", "test", "ood")}
    subsets["train"] = [r for r in subsets["train"] if r.label in index]
    print(f"{args.backbone} on {args.split.name}: " + ", ".join(f"{s} {len(v)}" for s, v in subsets.items()), flush=True)

    features = extract(records, args.backbone, args.cache_short_side, device)
    x = {s: _normalise(_matrix(v, features)) for s, v in subsets.items()}
    y = {s: np.array([index.get(r.label, -1) for r in subsets[s]]) for s in subsets}

    model, c, val_f1 = fit_probe(x["train"], y["train"], x["val"], y["val"])
    print(f"C={c}, val macro F1 {val_f1:.4f}", flush=True)

    run_dir = RUNS_DIR / "-".join(p for p in (datetime.now().strftime("%Y%m%d-%H%M%S"), f"probe_{args.backbone}", args.name) if p)
    run_dir.mkdir(parents=True)
    for split in ("val", "test", "ood"):
        if subsets[split]:
            np.savez(run_dir / f"logits_{split}.npz", logits=logits_of(model, x[split]), targets=y[split],
                     paths=np.array([r.relative_path for r in subsets[split]]),
                     labels=np.array([r.label for r in subsets[split]]))
    (run_dir / "config.json").write_text(json.dumps({
        "name": args.name, "arch": f"probe_{args.backbone}", "seed": 0, "split": str(args.split), "input_size": 224,
        "method": "linear probe on frozen features", "C": c, "git_commit": git_commit(),
        "split_sha256": file_sha256(args.split), "class_labels": list(CLASS_CODES),
        "counts": {s: len(v) for s, v in subsets.items()},
    }, indent=2) + "\n", encoding="utf-8")
    (run_dir / "train_summary.json").write_text(json.dumps(
        {"best_epoch": 0, "best_val_macro_f1": val_f1, "epochs_run": 0}) + "\n", encoding="utf-8")

    if not args.no_eval:
        from training.evaluate import evaluate_run

        evaluate_run(run_dir)


if __name__ == "__main__":
    sys.exit(main())
