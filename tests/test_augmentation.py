import pytest
import torch
from PIL import Image

from training.data import AUGMENT_LEVELS, CachedPhotos, train_augmentation


@pytest.mark.parametrize("level", AUGMENT_LEVELS)
def test_augmentation_returns_an_image_of_the_input_size(level):
    image = Image.new("RGB", (400, 300), (50, 120, 40))
    out = train_augmentation(224, level)(image)
    assert out.size == (224, 224)


def test_unknown_level_is_refused():
    with pytest.raises(ValueError):
        train_augmentation(224, "extreme")


def test_strong_level_also_erases_patches_of_the_tensor():
    strong = CachedPhotos([], 320, 224, 224, train=True, augment="strong")
    mild = CachedPhotos([], 320, 224, 224, train=True, augment="mild")
    evaluation = CachedPhotos([], 320, 224, 224, train=False, augment="strong")
    assert strong.erase is not None and mild.erase is None and evaluation.erase is None
    tensor = torch.ones(3, 224, 224)
    erased = [strong.erase(tensor.clone()) for _ in range(40)]
    assert any((e != 1).any() for e in erased)
