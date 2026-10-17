"""Turn a training run into a versioned artifact the service can load.

    python -m training.export --run runs/<run> --version 0.1.0

The artifact folder (artifacts/<name>-<version>/) is never overwritten. Its manifest carries what the backend needs
for the `ai_models` row: name, version, architecture, framework, input size, class labels, metrics.
"""

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch

from agrisage_ai import artifact
from agrisage_ai.models import build_model
from training.provenance import file_sha256, git_commit

ARTIFACTS_DIR = Path("artifacts")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--version", required=True, help="semantic version, e.g. 0.1.0")
    parser.add_argument("--name", default="agrisage-rice-classifier")
    parser.add_argument(
        "--shift-calibration", type=Path,
        help="results/<name>.json from training.shift_calibration: use its temperature (fitted on photos of sources "
             "the model did not train on) instead of the in-domain one, and re-choose the threshold candidates with it")
    args = parser.parse_args(argv)

    config = json.loads((args.run / "config.json").read_text(encoding="utf-8"))
    if config.get("paper_background", "keep") != "keep":
        # The service only resizes and centre-crops; this model was evaluated on photos with the paper removed.
        raise SystemExit(f"{args.run}: trained with --paper-background {config['paper_background']}, which the "
                         "service does not do yet; it cannot be exported until it does")
    metrics_path = args.run / "metrics.json"
    if not metrics_path.exists():
        raise SystemExit(f"{args.run}: no metrics.json; run training.evaluate first")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    summary = json.loads((args.run / "train_summary.json").read_text(encoding="utf-8"))
    if args.shift_calibration:
        from training.evaluate import load_logits
        from training.shift_calibration import recalibrate_metrics

        shift = json.loads(args.shift_calibration.read_text(encoding="utf-8"))
        val = load_logits(args.run, "val")
        if val is None:
            raise SystemExit(f"{args.run}: no logits_val.npz")
        metrics = recalibrate_metrics(
            metrics, val, load_logits(args.run, "test"), load_logits(args.run, "ood"), shift["temperature"],
            f"{args.shift_calibration.as_posix()} (held-out answers of {', '.join(shift['sources'])})")

    model = build_model(config["arch"], len(config["class_labels"]), pretrained=False, dropout=config["dropout"])
    model.load_state_dict(torch.load(args.run / "best.pt", map_location="cpu", weights_only=True))

    split = Path(config["split"])
    manifest = artifact.Manifest(
        name=args.name,
        version=args.version,
        architecture=config["arch"],
        class_labels=config["class_labels"],
        input_width=config["input_size"],
        input_height=config["input_size"],
        resize_short_side=config["resize_short_side"],
        temperature=metrics["temperature"],
        dropout=config["dropout"],
        created_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        training={
            "run": args.run.name,
            "split_file": split.as_posix(),
            "split_sha256": file_sha256(split),
            # The commit of the code that TRAINED the model (recorded in the run), not of the exporting checkout.
            "git_commit": config.get("git_commit") or git_commit(),
            "seed": config["seed"],
            "best_epoch": summary["best_epoch"],
            "counts": config["counts"],
        },
    )
    folder = artifact.save(ARTIFACTS_DIR / manifest.full_name, model, manifest, metrics)
    for extra in ("report.md", "confusion_test.png", "risk_coverage_test.png"):
        if (args.run / extra).exists():
            shutil.copy2(args.run / extra, folder / extra)
    print(f"exported {folder} (sha256 {manifest.model_sha256[:12]}...)")


if __name__ == "__main__":
    sys.exit(main())
