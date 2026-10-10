"""Calibrate a run and measure what a reject policy would do (AI master document §21-27).

    python -m training.evaluate --run runs/<run>

Uses the logits saved by training.train:
  - temperature fitted on val only; test stays untouched until the final numbers;
  - per-class precision / recall / F1, macro F1, confusion matrix, NLL and ECE before/after calibration;
  - a sweep of (minimum_confidence, minimum_margin) on val -> coverage and selective risk;
  - for a few target risks, the val-chosen thresholds, then their coverage / risk on test and how many
    OUT_OF_SCOPE photos (diseases the model never saw) they would still accept.
The service does not apply these thresholds: they are suggestions for the backend `ai_policy_configs` row.
Writes metrics.json, report.md and PNG charts into the run folder.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.metrics import confusion_matrix, precision_recall_fscore_support

from agrisage_ai.calibration import (
    confidence_and_margin,
    expected_calibration_error,
    fit_temperature,
    nll,
    softmax,
)
from agrisage_ai.labels import CLASS_CODES

CONFIDENCE_GRID = [0.0] + [round(x, 2) for x in np.arange(0.30, 0.995, 0.01)]
MARGIN_GRID = [round(x, 2) for x in np.arange(0.0, 0.61, 0.05)]
TARGET_RISKS = (0.01, 0.02, 0.05, 0.10)
MIN_ACCEPTED = 20  # a threshold judged on fewer accepted photos than this says nothing


def load_logits(run: Path, split: str) -> dict | None:
    path = run / f"logits_{split}.npz"
    if not path.exists():
        return None
    data = np.load(path, allow_pickle=False)
    return {key: data[key] for key in data.files}


def classification_metrics(probabilities: np.ndarray, targets: np.ndarray) -> dict:
    predicted = probabilities.argmax(axis=1)
    labels = list(range(len(CLASS_CODES)))
    precision, recall, f1, support = precision_recall_fscore_support(
        targets, predicted, labels=labels, zero_division=0)
    return {
        "n": int(len(targets)),
        "accuracy": round(float((predicted == targets).mean()), 4),
        "macro_f1": round(float(f1.mean()), 4),
        "per_class": {
            code: {"precision": round(float(precision[i]), 4), "recall": round(float(recall[i]), 4),
                   "f1": round(float(f1[i]), 4), "support": int(support[i])}
            for i, code in enumerate(CLASS_CODES)
        },
        "confusion_matrix": confusion_matrix(targets, predicted, labels=labels).tolist(),
    }


def selective(probabilities: np.ndarray, targets: np.ndarray, min_conf: float, min_margin: float) -> dict:
    confidence, margin = confidence_and_margin(probabilities)
    accepted = (confidence >= min_conf) & (margin >= min_margin)
    n_accepted = int(accepted.sum())
    errors = int((probabilities.argmax(axis=1)[accepted] != targets[accepted]).sum()) if n_accepted else 0
    return {
        "accepted": n_accepted,
        "coverage": round(n_accepted / len(targets), 4) if len(targets) else 0.0,
        "risk": round(errors / n_accepted, 4) if n_accepted else 0.0,
    }


def acceptance_rate(probabilities: np.ndarray, min_conf: float, min_margin: float) -> float:
    confidence, margin = confidence_and_margin(probabilities)
    return round(float(((confidence >= min_conf) & (margin >= min_margin)).mean()), 4)


def choose_thresholds(probabilities: np.ndarray, targets: np.ndarray) -> list[dict]:
    """For each target risk: the (confidence, margin) with the most val coverage whose val risk stays within it."""
    sweep = [
        {"min_confidence": c, "min_margin": m, **selective(probabilities, targets, c, m)}
        for c in CONFIDENCE_GRID for m in MARGIN_GRID
    ]
    chosen = []
    for target in TARGET_RISKS:
        fits = [s for s in sweep if s["risk"] <= target and s["accepted"] >= MIN_ACCEPTED]
        if not fits:
            chosen.append({"target_risk": target, "found": False})
            continue
        best = max(fits, key=lambda s: (s["coverage"], -s["min_confidence"], -s["min_margin"]))
        chosen.append({"target_risk": target, "found": True, **best})
    return chosen


def per_class_coverage(probabilities: np.ndarray, targets: np.ndarray, min_conf: float, min_margin: float) -> dict:
    confidence, margin = confidence_and_margin(probabilities)
    accepted = (confidence >= min_conf) & (margin >= min_margin)
    return {
        code: round(float(accepted[targets == i].mean()), 4) if (targets == i).any() else None
        for i, code in enumerate(CLASS_CODES)
    }


def evaluate_run(run: Path) -> dict:
    val, test, ood = (load_logits(run, s) for s in ("val", "test", "ood"))
    if val is None:
        raise SystemExit(f"{run}: no logits_val.npz; train first")

    temperature = fit_temperature(val["logits"], val["targets"])
    report: dict = {"run": run.name, "temperature": round(temperature, 4), "class_labels": list(CLASS_CODES)}
    for name, data in (("val", val), ("test", test)):
        if data is None:
            continue
        raw, calibrated = softmax(data["logits"]), softmax(data["logits"], temperature)
        report[name] = {
            **classification_metrics(calibrated, data["targets"]),
            "nll_raw": round(nll(data["logits"], data["targets"]), 4),
            "nll_calibrated": round(nll(data["logits"], data["targets"], temperature), 4),
            "ece_raw": round(expected_calibration_error(raw, data["targets"]), 4),
            "ece_calibrated": round(expected_calibration_error(calibrated, data["targets"]), 4),
        }

    val_probs = softmax(val["logits"], temperature)
    candidates = choose_thresholds(val_probs, val["targets"])
    test_probs = softmax(test["logits"], temperature) if test is not None else None
    ood_probs = softmax(ood["logits"], temperature) if ood is not None else None
    for candidate in candidates:
        if not candidate["found"]:
            continue
        c, m = candidate["min_confidence"], candidate["min_margin"]
        if test_probs is not None:
            candidate["test"] = selective(test_probs, test["targets"], c, m)
            candidate["test_per_class_coverage"] = per_class_coverage(test_probs, test["targets"], c, m)
        if ood_probs is not None:
            candidate["ood_accepted_rate"] = acceptance_rate(ood_probs, c, m)
    report["policy_candidates"] = candidates
    if test_probs is not None:
        report["no_reject_test"] = selective(test_probs, test["targets"], 0.0, 0.0)
    if ood_probs is not None:
        report["ood_count"] = int(len(ood_probs))

    (run / "metrics.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (run / "report.md").write_text(render_report(report), encoding="utf-8")
    try:
        draw_charts(run, report, test_probs, test["targets"] if test is not None else None, ood_probs)
    except ImportError:
        pass
    print(render_summary(report))
    return report


def render_summary(report: dict) -> str:
    lines = [f"temperature {report['temperature']}"]
    for name in ("val", "test"):
        if name in report:
            r = report[name]
            lines.append(f"{name}: accuracy {r['accuracy']:.4f}, macro F1 {r['macro_f1']:.4f}, "
                         f"ECE {r['ece_raw']:.4f} -> {r['ece_calibrated']:.4f}")
    for c in report["policy_candidates"]:
        if c["found"] and "test" in c:
            lines.append(f"risk<={c['target_risk']:.0%}: conf>={c['min_confidence']}, margin>={c['min_margin']} "
                         f"-> test coverage {c['test']['coverage']:.1%}, risk {c['test']['risk']:.1%}, "
                         f"out-of-scope accepted {c.get('ood_accepted_rate', float('nan')):.1%}")
    return "\n".join(lines)


def render_report(report: dict) -> str:
    lines = [f"# Evaluation — {report['run']}", "",
             f"Temperature (fitted on val): **{report['temperature']}**", ""]
    for name in ("val", "test"):
        if name not in report:
            continue
        r = report[name]
        lines += [f"## {name} ({r['n']} photos)", "",
                  f"- accuracy {r['accuracy']:.4f}, macro F1 {r['macro_f1']:.4f}",
                  f"- NLL {r['nll_raw']:.4f} → {r['nll_calibrated']:.4f}, "
                  f"ECE {r['ece_raw']:.4f} → {r['ece_calibrated']:.4f} (before → after calibration)", "",
                  "| Class | Precision | Recall | F1 | Support |", "|---|---|---|---|---|"]
        for code, m in r["per_class"].items():
            lines.append(f"| {code} | {m['precision']:.3f} | {m['recall']:.3f} | {m['f1']:.3f} | {m['support']} |")
        lines += ["", "Confusion matrix (rows = true, columns = predicted, order as above):", "", "```"]
        lines += [" ".join(f"{v:4d}" for v in row) for row in r["confusion_matrix"]]
        lines += ["```", ""]

    lines += ["## Reject policy candidates (chosen on val, measured on test)", "",
              "Confidence and margin are calibrated probabilities, as the service returns them. "
              f"Out-of-scope = {report.get('ood_count', 0)} photos of Leaf Scald, Narrow Brown Leaf Spot and Rice "
              "Hispa, which the model never saw: the lower their acceptance, the better the policy refuses the unknown.",
              "", "| Target risk | min_confidence | min_margin | Val coverage / risk | Test coverage / risk | "
              "Out-of-scope accepted |", "|---|---|---|---|---|---|"]
    if "no_reject_test" in report:
        t = report["no_reject_test"]
        lines.append(f"| (no reject) | 0 | 0 | — | {t['coverage']:.1%} / {t['risk']:.1%} | 100% |")
    for c in report["policy_candidates"]:
        if not c["found"]:
            lines.append(f"| {c['target_risk']:.0%} | — | — | not reachable with ≥{MIN_ACCEPTED} accepted | — | — |")
            continue
        test = c.get("test", {})
        lines.append(
            f"| {c['target_risk']:.0%} | {c['min_confidence']} | {c['min_margin']} | "
            f"{c['coverage']:.1%} / {c['risk']:.1%} | "
            f"{test.get('coverage', 0):.1%} / {test.get('risk', 0):.1%} | {c.get('ood_accepted_rate', 0):.1%} |")
    lines += ["", "Small validation sets make these thresholds noisy: treat them as a starting point for "
              "`ai_policy_configs`, not a guarantee.", ""]
    return "\n".join(lines)


def draw_charts(run: Path, report: dict, test_probs, test_targets, ood_probs) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    if "test" in report:
        matrix = np.array(report["test"]["confusion_matrix"])
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.imshow(matrix, cmap="Greens")
        ax.set_xticks(range(len(CLASS_CODES)), CLASS_CODES, rotation=40, ha="right", fontsize=8)
        ax.set_yticks(range(len(CLASS_CODES)), CLASS_CODES, fontsize=8)
        for (i, j), v in np.ndenumerate(matrix):
            ax.text(j, i, str(v), ha="center", va="center", fontsize=9)
        ax.set_xlabel("predicted")
        ax.set_ylabel("true")
        ax.set_title(f"Test confusion matrix — {report['run']}", fontsize=9)
        fig.tight_layout()
        fig.savefig(run / "confusion_test.png", dpi=130)
        plt.close(fig)

    if test_probs is not None:
        confidence, _ = confidence_and_margin(test_probs)
        order = np.argsort(-confidence)
        wrong = (test_probs.argmax(axis=1) != test_targets)[order]
        accepted = np.arange(1, len(order) + 1)
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.plot(accepted / len(order), np.cumsum(wrong) / accepted, label="test (in scope)")
        if ood_probs is not None:
            ood_conf, _ = confidence_and_margin(ood_probs)
            thresholds = np.sort(confidence)[::-1]
            ax2 = ax.twinx()
            ax2.plot(accepted / len(order), [(ood_conf >= t).mean() for t in thresholds], color="tab:red",
                     linestyle="--", label="out-of-scope accepted")
            ax2.set_ylabel("out-of-scope accepted", color="tab:red")
        ax.set_xlabel("coverage (share of in-scope photos accepted)")
        ax.set_ylabel("selective risk (errors among accepted)")
        ax.set_title("Risk–coverage by minimum confidence", fontsize=9)
        fig.tight_layout()
        fig.savefig(run / "risk_coverage_test.png", dpi=130)
        plt.close(fig)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True)
    evaluate_run(parser.parse_args(argv).run)


if __name__ == "__main__":
    sys.exit(main())
