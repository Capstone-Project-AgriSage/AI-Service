import numpy as np
import pytest

from training.verify_artifact import compare_probabilities, is_faithful


def test_identical_answers_are_faithful():
    p = np.array([[0.7, 0.2, 0.1], [0.1, 0.8, 0.1]])
    result = compare_probabilities(p, p)
    assert result == {"n": 2, "class_agreement": 1.0, "mean_abs_diff": 0.0, "max_abs_diff": 0.0}
    assert is_faithful(result)


def test_a_small_resize_difference_is_accepted():
    expected = np.array([[0.70, 0.20, 0.10]] * 50)
    actual = expected + np.array([0.005, -0.003, -0.002])
    assert is_faithful(compare_probabilities(actual, expected))


def test_a_different_class_order_is_not_faithful():
    expected = np.array([[0.9, 0.05, 0.05]] * 20)
    actual = expected[:, [1, 0, 2]]
    result = compare_probabilities(actual, expected)
    assert result["class_agreement"] == 0.0
    assert not is_faithful(result)


def test_a_wrong_temperature_shifts_probabilities_too_far():
    expected = np.array([[0.6, 0.3, 0.1]] * 20)
    actual = np.array([[0.9, 0.08, 0.02]] * 20)
    result = compare_probabilities(actual, expected)
    assert result["class_agreement"] == 1.0
    assert not is_faithful(result), "same classes, but calibration is off by far more than a resize"


def test_shapes_must_match():
    with pytest.raises(ValueError):
        compare_probabilities(np.zeros((2, 3)), np.zeros((3, 3)))
