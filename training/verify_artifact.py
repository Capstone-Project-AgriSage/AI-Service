"""Checks that an exported artifact answers like the run it came from.

    python -m training.verify_artifact --artifact artifacts/<name>-<version> --run runs/<run> --limit 60

The artifact is loaded through the service's own predictor and given the ORIGINAL photos of the run's test split
(training evaluated resized copies from the cache), so this also covers decoding and preprocessing in the service. The
calibrated probabilities are compared with the run's raw logits passed through the artifact's own temperature. Exit
code 1 when the two disagree.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from agrisage_ai.calibration import softmax
from agrisage_ai.images import decode_image
from training.data import read_split
from training.download import extracted_dir
from training.sources import SOURCES

# Resizing from the original instead of from the cached short side moves probabilities slightly; a wrong temperature,
# class order or preprocessing moves them a lot.
MAX_MEAN_ABS_DIFF = 0.02
MIN_CLASS_AGREEMENT = 0.97


def compare_probabilities(actual: np.ndarray, expected: np.ndarray) -> dict:
    """How closely `actual` (N x C) follows `expected` (N x C): class agreement and absolute differences."""
    actual = np.asarray(actual, dtype=np.float64)
    expected = np.asarray(expected, dtype=np.float64)
    if actual.shape != expected.shape or actual.ndim != 2:
        raise ValueError(f"shapes differ: {actual.shape} vs {expected.shape}")
    difference = np.abs(actual - expected)
    return {
        "n": int(actual.shape[0]),
        "class_agreement": float((actual.argmax(axis=1) == expected.argmax(axis=1)).mean()),
        "mean_abs_diff": float(difference.mean()),
        "max_abs_diff": float(difference.max()),
    }


def is_faithful(result: dict) -> bool:
    return result["class_agreement"] >= MIN_CLASS_AGREEMENT and result["mean_abs_diff"] <= MAX_MEAN_ABS_DIFF


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--artifact", type=Path, required=True)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--limit", type=int, default=60, help="how many test photos, evenly spread")
    args = parser.parse_args(argv)

    from agrisage_ai.service.predictor import TorchPredictor

    config = json.loads((args.run / "config.json").read_text(encoding="utf-8"))
    logits = np.load(args.run / "logits_test.npz", allow_pickle=True)

    records = [r for r in read_split(Path(config["split"])) if r.split == "test"]
    if [r.relative_path for r in records] != [str(p) for p in logits["paths"]]:
        raise SystemExit("the test photos of the split and of the run's logits are not the same list in the same order")

    predictor = TorchPredictor(args.artifact)
    if predictor.info.class_labels != list(config["class_labels"]):
        raise SystemExit("the artifact's class labels differ from the run's")

    step = max(1, len(records) // max(1, args.limit))
    chosen = list(range(0, len(records), step))[: args.limit]
    actual, expected = [], []
    for i in chosen:
        photo = (extracted_dir(SOURCES[records[i].source]) / records[i].relative_path).read_bytes()
        actual.append(predictor.predict(decode_image(photo)).probabilities)
        expected.append(softmax(logits["logits"][i], predictor.info.temperature))

    result = compare_probabilities(np.array(actual), np.array(expected))
    print(json.dumps(result, indent=2))
    if not is_faithful(result):
        print("FAIL: the artifact does not answer like the run it was exported from")
        return 1
    print("OK: the artifact answers like its run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
