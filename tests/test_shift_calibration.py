import numpy as np

from agrisage_ai.calibration import softmax
from training.shift_calibration import analyse, choose, recalibrate_metrics


def _fold(rng, n, accuracy, scale):
    """Logits whose confidence is `scale` high and whose answers are right `accuracy` of the time."""
    targets = rng.integers(0, 5, n)
    logits = rng.normal(0, 0.3, (n, 5))
    right = rng.random(n) < accuracy
    answer = np.where(right, targets, (targets + 1) % 5)
    logits[np.arange(n), answer] += scale
    return {"logits": logits, "targets": targets, "ood_logits": rng.normal(0, 0.3, (30, 5))}


def test_overconfident_held_out_photos_get_a_temperature_above_one():
    rng = np.random.default_rng(0)
    folds = {f"hold-{i}": _fold(rng, 400, 0.5, 6.0) for i in range(3)}
    result = analyse(folds, {name: 0.5 for name in folds})
    assert result["temperature"] > 1.5
    for source in result["per_source"].values():
        assert source["with_pooled_temperature"]["ece"] < source["with_in_domain_temperature"]["ece"]


def test_no_threshold_is_reported_when_confidence_does_not_help():
    rng = np.random.default_rng(1)
    targets = rng.integers(0, 5, 600)
    # Always the same confident wrong answer for half of the photos: confidence says nothing about being right.
    logits = rng.normal(0, 0.2, (600, 5))
    logits[np.arange(600), (targets + 1) % 5] += 4.0
    chosen = choose(softmax(logits), targets, 0.05)
    assert chosen["found"] is False


def test_a_threshold_is_found_when_confidence_separates_right_from_wrong():
    rng = np.random.default_rng(2)
    n = 800
    targets = rng.integers(0, 5, n)
    right = rng.random(n) < 0.6
    logits = rng.normal(0, 0.2, (n, 5))
    logits[np.arange(n), np.where(right, targets, (targets + 2) % 5)] += np.where(right, 5.0, 1.5)
    chosen = choose(softmax(logits), targets, 0.05)
    assert chosen["found"] is True
    assert chosen["risk"] <= 0.05
    assert 0.2 < chosen["coverage"] < 0.7


def test_recalibration_replaces_the_temperature_and_keeps_the_old_one():
    rng = np.random.default_rng(3)
    val = {"logits": _fold(rng, 200, 0.97, 5.0)["logits"], "targets": rng.integers(0, 5, 200)}
    val["targets"] = val["logits"].argmax(axis=1)
    metrics = {"temperature": 0.6, "policy_candidates": [], "test": {"macro_f1": 0.9}}
    updated = recalibrate_metrics(metrics, val, None, None, 1.9, "shift-v1")
    assert updated["temperature"] == 1.9
    assert updated["temperature_in_domain"] == 0.6
    assert updated["temperature_source"] == "shift-v1"
    assert [c["target_risk"] for c in updated["policy_candidates"]] == [0.01, 0.02, 0.05, 0.1]
    assert metrics["temperature"] == 0.6, "the input is not modified"
