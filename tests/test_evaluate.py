import json

import numpy as np
import pytest

from training import evaluate
from training.evaluate import aurc, bootstrap_macro_f1, brier, evaluate_run, matched_coverage


def one_hot_probs(targets: np.ndarray, confidence: float, num_classes: int = 5) -> np.ndarray:
    """Every photo predicted as its true class with the given confidence; the rest spread evenly."""
    probs = np.full((len(targets), num_classes), (1 - confidence) / (num_classes - 1))
    probs[np.arange(len(targets)), targets] = confidence
    return probs


def test_aurc_matches_a_hand_computed_example():
    # accepted in order 0.9, 0.8, 0.7, 0.6 -> risks 0, 0, 1/3, 1/4
    value = aurc(np.array([0.9, 0.8, 0.7, 0.6]), np.array([True, True, False, True]))
    assert value == pytest.approx((0 + 0 + 1 / 3 + 1 / 4) / 4)


def test_aurc_is_lower_when_errors_get_low_scores():
    correct = np.array([True, True, False, True, False])
    good_order = np.array([0.9, 0.8, 0.2, 0.7, 0.1])
    bad_order = np.array([0.2, 0.8, 0.9, 0.7, 0.95])
    assert aurc(good_order, correct) < aurc(bad_order, correct)
    assert aurc(np.array([0.5, 0.4]), np.array([True, True])) == 0.0
    assert aurc(np.array([]), np.array([], dtype=bool)) == 0.0


def test_brier_bounds():
    targets = np.array([0, 1, 2, 3, 4])
    assert brier(np.eye(5)[targets], targets) == pytest.approx(0.0)
    assert brier(np.full((5, 5), 0.2), targets) == pytest.approx(0.8)


def test_bootstrap_interval_is_repeatable_and_contains_the_estimate():
    rng = np.random.default_rng(3)
    targets = rng.integers(0, 5, 120)
    predicted = np.where(rng.random(120) < 0.85, targets, rng.integers(0, 5, 120))
    probs = np.eye(5)[predicted]
    low, high = bootstrap_macro_f1(probs, targets, samples=300, seed=1)
    assert (low, high) == bootstrap_macro_f1(probs, targets, samples=300, seed=1)
    point = evaluate.macro_f1(predicted, targets)
    assert low <= point <= high
    assert bootstrap_macro_f1(np.eye(5)[targets], targets, samples=50) == (1.0, 1.0)


def test_matched_coverage_picks_thresholds_on_val_and_applies_them_to_test():
    rng = np.random.default_rng(0)

    def row(guess: int, confidence: float) -> np.ndarray:
        probs = np.full(5, (1 - confidence) / 4)
        probs[guess] = confidence
        return probs

    def split(n: int):
        targets = rng.integers(0, 5, n)
        weak = rng.random(n) < 0.4  # 40% of photos are unsure (confidence 0.3-0.5), and half of those are wrong
        wrong = weak & (rng.random(n) < 0.5)
        probs = np.array([
            row((t + 1) % 5 if w else t, rng.uniform(0.3, 0.5) if u else rng.uniform(0.75, 0.99))
            for t, u, w in zip(targets, weak, wrong)
        ])
        return probs, targets

    val_probs, val_targets = split(400)
    test_probs, test_targets = split(400)
    ood_probs = np.array([row(0, c) for c in rng.uniform(0.3, 0.5, 50)])

    rows = matched_coverage(val_probs, val_targets, test_probs, test_targets, ood_probs)
    assert [r["target_coverage"] for r in rows] == list(evaluate.COVERAGE_TARGETS)
    sixty = next(r for r in rows if r["target_coverage"] == 0.6)
    # The confident 60% are all right: accepting only them has no errors, on val and on test.
    assert sixty["b1_confidence"]["risk"] == 0.0
    assert sixty["b1_confidence"]["test"]["risk"] == 0.0
    assert sixty["b1_confidence"]["test"]["coverage"] == pytest.approx(0.6, abs=0.1)
    # The unsure out-of-scope photos (confidence 0.4) are refused by a threshold that keeps only confident ones.
    assert sixty["b1_confidence"]["ood_accepted_rate"] == 0.0
    assert "b2_confidence_margin" in sixty
    ninety = next(r for r in rows if r["target_coverage"] == 0.9)
    assert ninety["b1_confidence"]["test"]["risk"] > 0.0


def test_evaluate_run_end_to_end_on_saved_logits(tmp_path):
    rng = np.random.default_rng(5)

    def save(name: str, n: int, with_targets: bool = True):
        targets = rng.integers(0, 5, n) if with_targets else np.full(n, -1)
        logits = rng.normal(0, 1, (n, 5))
        if with_targets:
            logits[np.arange(n), targets] += 3.0
        np.savez(tmp_path / f"logits_{name}.npz", logits=logits, targets=targets,
                 paths=np.array([f"{name}/{i}.jpg" for i in range(n)]), labels=np.array(["X"] * n))

    save("val", 150)
    save("test", 150)
    save("ood", 60, with_targets=False)

    report = evaluate_run(tmp_path)

    assert report["temperature"] > 0
    assert 0 <= report["test"]["macro_f1"] <= 1
    low, high = report["test"]["macro_f1_ci95"]
    assert low <= report["test"]["macro_f1"] <= high
    assert report["test"]["aurc_confidence"] >= 0
    assert len(report["matched_coverage"]) == len(evaluate.COVERAGE_TARGETS)
    assert len(report["doc_grid"]) == len(evaluate.DOC_CONFIDENCE_GRID) * len(evaluate.DOC_MARGIN_GRID)
    assert report["ood_count"] == 60
    assert json.loads((tmp_path / "metrics.json").read_text(encoding="utf-8"))["run"] == tmp_path.name
    text = (tmp_path / "report.md").read_text(encoding="utf-8")
    assert "Policies at matched coverage" in text and "AURC" in text
    assert (tmp_path / "confusion_test.png").exists()
