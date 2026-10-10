import numpy as np

from agrisage_ai.labels import CLASS_CODES
from training.probe import _normalise, fit_probe, logits_of


def blobs(n_per_class: int, seed: int = 0, classes=(0, 1, 2, 3, 4)):
    # The class centres are the same for every split; only the noise depends on the seed.
    centres = np.random.default_rng(1234).normal(0, 3, (len(CLASS_CODES), 16))
    rng = np.random.default_rng(seed)
    x = np.concatenate([centres[c] + rng.normal(0, 0.5, (n_per_class, 16)) for c in classes])
    y = np.concatenate([np.full(n_per_class, c) for c in classes])
    return _normalise(x), y


def test_the_probe_learns_separable_features_and_scores_every_class():
    train_x, train_y = blobs(40, seed=1)
    val_x, val_y = blobs(15, seed=2)

    model, c, f1 = fit_probe(train_x, train_y, val_x, val_y)
    scores = logits_of(model, val_x)

    assert f1 > 0.95
    assert c in (0.01, 0.1, 1.0, 10.0, 100.0)
    assert scores.shape == (len(val_x), len(CLASS_CODES))
    assert (scores.argmax(axis=1) == val_y).mean() > 0.95


def test_a_class_missing_from_training_gets_a_very_low_score_and_is_never_predicted():
    train_x, train_y = blobs(40, seed=3, classes=(0, 1, 2, 4))  # no class 3
    val_x, val_y = blobs(15, seed=4, classes=(0, 1, 2, 4))

    model, _, _ = fit_probe(train_x, train_y, val_x, val_y)
    scores = logits_of(model, val_x)

    assert scores.shape[1] == len(CLASS_CODES)
    assert (scores[:, 3] == -20.0).all()
    assert 3 not in scores.argmax(axis=1)


def test_normalised_features_have_unit_length():
    x = _normalise(np.array([[3.0, 4.0], [0.0, 0.0]]))

    assert np.allclose(np.linalg.norm(x[0]), 1.0)
    assert np.isfinite(x).all()
