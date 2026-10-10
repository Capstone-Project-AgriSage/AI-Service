import numpy as np
import pytest

from agrisage_ai.calibration import (
    confidence_and_margin,
    expected_calibration_error,
    fit_temperature,
    nll,
    softmax,
    top_k,
)


def test_softmax_rows_sum_to_one_and_temperature_one_is_plain_softmax():
    logits = np.array([[2.0, 1.0, 0.1], [0.0, 0.0, 0.0]])
    probs = softmax(logits)
    assert np.allclose(probs.sum(axis=1), 1.0)
    assert np.allclose(probs[1], 1 / 3)
    expected = np.exp(logits[0]) / np.exp(logits[0]).sum()
    assert np.allclose(probs[0], expected)


def test_a_higher_temperature_flattens_without_changing_the_winner():
    logits = np.array([3.0, 1.0, 0.5])
    sharp, flat = softmax(logits, 0.5), softmax(logits, 3.0)
    assert sharp.argmax() == flat.argmax() == 0
    assert flat.max() < softmax(logits).max() < sharp.max()


def test_softmax_is_stable_for_large_logits_and_rejects_bad_temperatures():
    assert np.allclose(softmax(np.array([1000.0, 0.0])), [1.0, 0.0])
    with pytest.raises(ValueError):
        softmax(np.array([1.0, 2.0]), 0)


def test_top_k_is_sorted_and_clamped():
    probs = np.array([0.1, 0.6, 0.3])
    assert top_k(probs, 2) == [(1, 0.6), (2, 0.3)]
    assert len(top_k(probs, 10)) == 3
    assert len(top_k(probs, 0)) == 1


def test_fit_temperature_recovers_the_temperature_that_generated_the_labels():
    rng = np.random.default_rng(0)
    true_t = 2.5
    logits = rng.normal(0, 3, size=(4000, 5))
    probs = softmax(logits, true_t)
    targets = np.array([rng.choice(5, p=p) for p in probs])
    fitted = fit_temperature(logits, targets)
    assert abs(fitted - true_t) < 0.25
    assert nll(logits, targets, fitted) <= nll(logits, targets, 1.0)


def test_ece_is_zero_for_perfectly_calibrated_certainty_and_large_for_overconfidence():
    targets = np.array([0, 1, 0, 1])
    certain_right = np.eye(2)[targets]
    assert expected_calibration_error(certain_right, targets) == pytest.approx(0.0)
    certain_wrong = np.eye(2)[1 - targets]
    assert expected_calibration_error(certain_wrong, targets) == pytest.approx(1.0)


def test_confidence_and_margin():
    confidence, margin = confidence_and_margin(np.array([[0.7, 0.2, 0.1], [0.4, 0.35, 0.25]]))
    assert np.allclose(confidence, [0.7, 0.4])
    assert np.allclose(margin, [0.5, 0.05])
