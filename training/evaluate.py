"""Calibrate a run and measure what a reject policy would do (AI master document §21-27, Task 4 §17-20).

    python -m training.evaluate --run runs/<run>

Uses the logits saved by training.train:
  - temperature fitted on val only; test stays untouched until the final numbers;
  - accuracy, balanced accuracy, per-class precision / recall / F1, macro F1 with a bootstrap 95% CI, confusion
    matrix, NLL, Brier and ECE before / after calibration;
  - AURC (area under the risk-coverage curve) ordered by confidence and by margin;
  - policies compared at matched coverage: B0 always answer, B1 confidence only, B2 confidence + margin. Thresholds are
    chosen on val and applied unchanged to test and to the out-of-scope photos;
  - the document's own (confidence, margin) grid, and thresholds picked for a few target risks.
The service does not apply these thresholds: they are suggestions for the backend `ai_policy_configs` row.
Writes metrics.json, report.md and PNG charts into the run folder.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, f1_score, precision_recall_fscore_support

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
# The grid the master document (§26) proposes to start from.
DOC_CONFIDENCE_GRID = (0.60, 0.70, 0.75, 0.80, 0.85, 0.90)
DOC_MARGIN_GRID = (0.10, 0.15, 0.20, 0.25, 0.30)
TARGET_RISKS = (0.01, 0.02, 0.05, 0.10)
COVERAGE_TARGETS = (0.5, 0.6, 0.7, 0.8, 0.9)
COVERAGE_TOLERANCE = 0.03
MIN_ACCEPTED = 20  # a threshold judged on fewer accepted photos than this says nothing
BOOTSTRAP_SAMPLES = 1000


def load_logits(run: Path, split: str) -> dict | None:
    path = run / f"logits_{split}.npz"
    if not path.exists():
        return None
    data = np.load(path, allow_pickle=False)
    return {key: data[key] for key in data.files}


def macro_f1(predicted: np.ndarray, targets: np.ndarray) -> float:
    return float(f1_score(targets, predicted, average="macro", labels=list(range(len(CLASS_CODES))), zero_division=0))


def brier(probabilities: np.ndarray, targets: np.ndarray) -> float:
    """Mean over photos of the squared distance between the probability vector and the one-hot truth."""
    onehot = np.eye(probabilities.shape[1])[targets]
    return float(((probabilities - onehot) ** 2).sum(axis=1).mean())


def aurc(score: np.ndarray, correct: np.ndarray) -> float:
    """Area under the risk-coverage curve: the mean selective risk when photos are accepted in order of `score`.

    Lower is better; a model that is right on everything scores 0.
    """
    if len(score) == 0:
        return 0.0
    order = np.argsort(-score, kind="stable")
    errors = (~correct[order]).astype(float)
    accepted = np.arange(1, len(errors) + 1)
    return float((np.cumsum(errors) / accepted).mean())


def bootstrap_macro_f1(probabilities: np.ndarray, targets: np.ndarray, samples: int = BOOTSTRAP_SAMPLES,
                       seed: int = 0) -> tuple[float, float]:
    """95% percentile interval of macro F1 over resamples of the photos."""
    predicted = probabilities.argmax(axis=1)
    rng = np.random.default_rng(seed)
    n = len(targets)
    scores = [macro_f1(predicted[idx], targets[idx]) for idx in rng.integers(0, n, size=(samples, n))]
    low, high = np.percentile(scores, [2.5, 97.5])
    return round(float(low), 4), round(float(high), 4)


def classification_metrics(probabilities: np.ndarray, targets: np.ndarray) -> dict:
    predicted = probabilities.argmax(axis=1)
    labels = list(range(len(CLASS_CODES)))
    precision, recall, f1, support = precision_recall_fscore_support(
        targets, predicted, labels=labels, zero_division=0)
    return {
        "n": int(len(targets)),
        "accuracy": round(float((predicted == targets).mean()), 4),
        "balanced_accuracy": round(float(balanced_accuracy_score(targets, predicted)), 4),
        "macro_f1": round(float(f1.mean()), 4),
        "brier": round(brier(probabilities, targets), 4),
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


def _apply(policy: dict, test_probs, test_targets, ood_probs) -> dict:
    result = {**policy}
    if test_probs is not None:
        result["test"] = selective(test_probs, test_targets, policy["min_confidence"], policy["min_margin"])
    if ood_probs is not None:
        result["ood_accepted_rate"] = acceptance_rate(ood_probs, policy["min_confidence"], policy["min_margin"])
    return result


def matched_coverage(val_probs, val_targets, test_probs=None, test_targets=None, ood_probs=None) -> list[dict]:
    """B1 (confidence only) and B2 (confidence + margin) at each coverage target.

    Thresholds are chosen on val alone: B1 takes the confidence that gives the target coverage; B2 takes, among
    pairs whose val coverage is within COVERAGE_TOLERANCE of the target, the one with the lowest val risk.
    """
    confidence, _ = confidence_and_margin(val_probs)
    ordered = np.sort(confidence)[::-1]
    grid = [
        {"min_confidence": c, "min_margin": m, **selective(val_probs, val_targets, c, m)}
        for c in CONFIDENCE_GRID for m in MARGIN_GRID
    ]
    rows = []
    for target in COVERAGE_TARGETS:
        row: dict = {"target_coverage": target}
        cutoff = float(ordered[max(0, int(np.ceil(target * len(ordered))) - 1)])
        b1 = {"min_confidence": round(cutoff, 4), "min_margin": 0.0,
              **selective(val_probs, val_targets, cutoff, 0.0)}
        row["b1_confidence"] = _apply(b1, test_probs, test_targets, ood_probs)

        near = [g for g in grid if abs(g["coverage"] - target) <= COVERAGE_TOLERANCE and g["accepted"] > 0]
        if near:
            best = min(near, key=lambda g: (g["risk"], abs(g["coverage"] - target), -g["min_margin"]))
            row["b2_confidence_margin"] = _apply(best, test_probs, test_targets, ood_probs)
        rows.append(row)
    return rows


def doc_grid(val_probs, val_targets, test_probs=None, test_targets=None, ood_probs=None) -> list[dict]:
    """The grid the master document proposes, each pair measured on val, test and the out-of-scope photos."""
    rows = []
    for c in DOC_CONFIDENCE_GRID:
        for m in DOC_MARGIN_GRID:
            policy = {"min_confidence": c, "min_margin": m, **selective(val_probs, val_targets, c, m)}
            rows.append(_apply(policy, test_probs, test_targets, ood_probs))
    return rows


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
            "brier_raw": round(brier(raw, data["targets"]), 4),
            "ece_raw": round(expected_calibration_error(raw, data["targets"]), 4),
            "ece_calibrated": round(expected_calibration_error(calibrated, data["targets"]), 4),
        }

    val_probs = softmax(val["logits"], temperature)
    test_probs = softmax(test["logits"], temperature) if test is not None else None
    test_targets = test["targets"] if test is not None else None
    ood_probs = softmax(ood["logits"], temperature) if ood is not None else None

    if test_probs is not None:
        confidence, margin = confidence_and_margin(test_probs)
        correct = test_probs.argmax(axis=1) == test_targets
        low, high = bootstrap_macro_f1(test_probs, test_targets)
        report["test"]["macro_f1_ci95"] = [low, high]
        report["test"]["aurc_confidence"] = round(aurc(confidence, correct), 4)
        report["test"]["aurc_margin"] = round(aurc(margin, correct), 4)
        report["no_reject_test"] = selective(test_probs, test_targets, 0.0, 0.0)

    candidates = choose_thresholds(val_probs, val["targets"])
    for candidate in candidates:
        if not candidate["found"]:
            continue
        applied = _apply(candidate, test_probs, test_targets, ood_probs)
        candidate.update(applied)
        if test_probs is not None:
            candidate["test_per_class_coverage"] = per_class_coverage(
                test_probs, test_targets, candidate["min_confidence"], candidate["min_margin"])
    report["policy_candidates"] = candidates
    report["matched_coverage"] = matched_coverage(val_probs, val["targets"], test_probs, test_targets, ood_probs)
    report["doc_grid"] = doc_grid(val_probs, val["targets"], test_probs, test_targets, ood_probs)
    if ood_probs is not None:
        report["ood_count"] = int(len(ood_probs))

    (run / "metrics.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (run / "report.md").write_text(render_report(report), encoding="utf-8")
    try:
        draw_charts(run, report, test_probs, test_targets, ood_probs)
    except ImportError:
        pass
    print(render_summary(report))
    return report


def render_summary(report: dict) -> str:
    lines = [f"temperature {report['temperature']}"]
    for name in ("val", "test"):
        if name in report:
            r = report[name]
            ci = f" CI95 {r['macro_f1_ci95']}" if "macro_f1_ci95" in r else ""
            lines.append(f"{name}: accuracy {r['accuracy']:.4f}, macro F1 {r['macro_f1']:.4f}{ci}, "
                         f"ECE {r['ece_raw']:.4f} -> {r['ece_calibrated']:.4f}")
    for c in report["policy_candidates"]:
        if c["found"] and "test" in c:
            lines.append(f"risk<={c['target_risk']:.0%}: conf>={c['min_confidence']}, margin>={c['min_margin']} "
                         f"-> test coverage {c['test']['coverage']:.1%}, risk {c['test']['risk']:.1%}, "
                         f"out-of-scope accepted {c.get('ood_accepted_rate', float('nan')):.1%}")
    return "\n".join(lines)


def _cell(policy: dict | None) -> str:
    if policy is None:
        return "—"
    test = policy.get("test")
    body = f"{test['coverage']:.1%} / {test['risk']:.1%}" if test else "—"
    ood = f" · bệnh lạ {policy['ood_accepted_rate']:.0%}" if "ood_accepted_rate" in policy else ""
    return f"{body}{ood}"


def render_report(report: dict) -> str:
    lines = [f"# Evaluation — {report['run']}", "",
             f"Temperature (fitted on val): **{report['temperature']}**", ""]
    for name in ("val", "test"):
        if name not in report:
            continue
        r = report[name]
        ci = f" (95% CI {r['macro_f1_ci95'][0]:.3f}–{r['macro_f1_ci95'][1]:.3f})" if "macro_f1_ci95" in r else ""
        lines += [f"## {name} ({r['n']} photos)", "",
                  f"- accuracy {r['accuracy']:.4f}, balanced accuracy {r['balanced_accuracy']:.4f}, "
                  f"macro F1 {r['macro_f1']:.4f}{ci}",
                  f"- NLL {r['nll_raw']:.4f} → {r['nll_calibrated']:.4f}, "
                  f"ECE {r['ece_raw']:.4f} → {r['ece_calibrated']:.4f}, "
                  f"Brier {r['brier_raw']:.4f} → {r['brier']:.4f} (before → after calibration)"]
        if "aurc_confidence" in r:
            lines.append(f"- AURC (lower is better): by confidence {r['aurc_confidence']:.4f}, "
                         f"by margin {r['aurc_margin']:.4f}")
        lines += ["", "| Class | Precision | Recall | F1 | Support |", "|---|---|---|---|---|"]
        for code, m in r["per_class"].items():
            lines.append(f"| {code} | {m['precision']:.3f} | {m['recall']:.3f} | {m['f1']:.3f} | {m['support']} |")
        lines += ["", "Confusion matrix (rows = true, columns = predicted, order as above):", "", "```"]
        lines += [" ".join(f"{v:4d}" for v in row) for row in r["confusion_matrix"]]
        lines += ["```", ""]

    lines += ["## Policies at matched coverage (thresholds chosen on val)", "",
              f"Cells show **test coverage / test risk**, then the share of {report.get('ood_count', 0)} out-of-scope "
              "photos (Leaf Scald, Narrow Brown Leaf Spot, Rice Hispa; never seen in training) that the policy still "
              "accepts: lower is better.", "",
              "| Target coverage | B1: confidence only | B2: confidence + margin |", "|---|---|---|"]
    if "no_reject_test" in report:
        t = report["no_reject_test"]
        lines.append(f"| B0: always answer | {t['coverage']:.1%} / {t['risk']:.1%} · bệnh lạ 100% | — |")
    for row in report["matched_coverage"]:
        b1, b2 = row["b1_confidence"], row.get("b2_confidence_margin")
        b1_cell = f"{_cell(b1)} (≥{b1['min_confidence']})"
        b2_cell = f"{_cell(b2)} (≥{b2['min_confidence']}, margin ≥{b2['min_margin']})" if b2 else "—"
        lines.append(f"| {row['target_coverage']:.0%} | {b1_cell} | {b2_cell} |")

    lines += ["", "## Policy candidates by target risk (chosen on val, measured on test)", "",
              "| Target risk | min_confidence | min_margin | Val coverage / risk | Test coverage / risk | "
              "Out-of-scope accepted |", "|---|---|---|---|---|---|"]
    for c in report["policy_candidates"]:
        if not c["found"]:
            lines.append(f"| {c['target_risk']:.0%} | — | — | not reachable with ≥{MIN_ACCEPTED} accepted | — | — |")
            continue
        test = c.get("test", {})
        lines.append(
            f"| {c['target_risk']:.0%} | {c['min_confidence']} | {c['min_margin']} | "
            f"{c['coverage']:.1%} / {c['risk']:.1%} | "
            f"{test.get('coverage', 0):.1%} / {test.get('risk', 0):.1%} | {c.get('ood_accepted_rate', 0):.1%} |")

    lines += ["", "## The master document's grid (§26)", "",
              "| min_confidence | min_margin | Val coverage / risk | Test coverage / risk | Out-of-scope accepted |",
              "|---|---|---|---|---|"]
    for g in report["doc_grid"]:
        test = g.get("test", {})
        lines.append(f"| {g['min_confidence']} | {g['min_margin']} | {g['coverage']:.1%} / {g['risk']:.1%} | "
                     f"{test.get('coverage', 0):.1%} / {test.get('risk', 0):.1%} | {g.get('ood_accepted_rate', 0):.1%} |")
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

        bins = np.linspace(0, 1, 11)
        confidence_all, _ = confidence_and_margin(test_probs)
        correct = test_probs.argmax(axis=1) == test_targets
        mids, accuracy, sizes = [], [], []
        for lo, hi in zip(bins[:-1], bins[1:]):
            in_bin = (confidence_all > lo) & (confidence_all <= hi)
            if in_bin.any():
                mids.append((lo + hi) / 2)
                accuracy.append(correct[in_bin].mean())
                sizes.append(in_bin.sum())
        fig, ax = plt.subplots(figsize=(4.5, 4.5))
        ax.plot([0, 1], [0, 1], color="grey", linestyle=":")
        ax.scatter(mids, accuracy, s=[20 + 3 * n for n in sizes], color="tab:green")
        ax.set_xlabel("confidence (calibrated)")
        ax.set_ylabel("accuracy")
        ax.set_title("Reliability diagram (test)", fontsize=9)
        fig.tight_layout()
        fig.savefig(run / "reliability_test.png", dpi=130)
        plt.close(fig)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True)
    evaluate_run(parser.parse_args(argv).run)


if __name__ == "__main__":
    sys.exit(main())
