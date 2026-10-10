"""Turn a training run into a versioned artifact the service can load.

    python -m training.export --run runs/<run> --version 0.1.0

The artifact folder (artifacts/<name>-<version>/) is never overwritten. Its manifest carries what the backend needs
for the `ai_models` row: name, version, architecture, framework, input size, class labels, metrics.
"""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import torch

from agrisage_ai import artifact
from agrisage_ai.models import build_model

ARTIFACTS_DIR = Path("artifacts")


def git_commit() -> str:
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, check=True).stdout
        return commit + ("-dirty" if dirty.strip() else "")
    except (OSError, subprocess.CalledProcessError):
        return ""


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--version", required=True, help="semantic version, e.g. 0.1.0")
    parser.add_argument("--name", default="agrisage-rice-classifier")
    args = parser.parse_args(argv)

    config = json.loads((args.run / "config.json").read_text(encoding="utf-8"))
    metrics_path = args.run / "metrics.json"
    if not metrics_path.exists():
        raise SystemExit(f"{args.run}: no metrics.json; run training.evaluate first")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    summary = json.loads((args.run / "train_summary.json").read_text(encoding="utf-8"))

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
            "split_sha256": hashlib.sha256(split.read_bytes()).hexdigest() if split.exists() else "",
            "git_commit": git_commit(),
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
