import csv
import random
from collections import defaultdict

import numpy as np
import pytest
from PIL import Image, ImageDraw

from training import backgrounds
from training.backgrounds import (NEUTRAL, PaperMasks, composite, crop_around_leaf, paper_leaf_mask,
                                  random_background, write_masks)
from training.data import CachedPhotos, Record, source_balanced_weights


def leaf_on_paper(size=(320, 240), paper=(235, 235, 230), lesion=(200, 200, 190)) -> Image.Image:
    """A green leaf on white paper with a grey-white blast-like lesion inside it."""
    image = Image.new("RGB", size, paper)
    draw = ImageDraw.Draw(image)
    draw.polygon([(60, 200), (90, 190), (260, 40), (240, 35)], fill=(60, 130, 50))
    draw.ellipse((152, 118, 160, 126), fill=lesion)  # on the leaf axis, so the leaf surrounds it
    return image


def field_photo(size=(320, 240), seed=0) -> Image.Image:
    rng = np.random.default_rng(seed)
    array = np.clip(rng.normal((70, 120, 50), 35, size=(size[1], size[0], 3)), 0, 255).astype(np.uint8)
    return Image.fromarray(array)


def test_a_leaf_on_paper_gets_a_mask_that_keeps_its_lesion():
    mask = paper_leaf_mask(leaf_on_paper())
    assert mask is not None
    assert mask[172, 100] and mask[56, 230]  # near the two ends of the leaf
    assert mask[122, 156]  # the grey-white lesion inside the leaf is filled in, not taken for paper
    assert not mask[10, 10] and not mask[230, 310]  # paper corners
    assert 0.02 < mask.mean() < 0.3


def test_a_field_photo_has_no_paper():
    assert paper_leaf_mask(field_photo()) is None


def test_dry_grey_grass_is_not_paper():
    # Bright and colourless like paper, but rough: the field photos mask-v1 mistook for paper.
    rng = np.random.default_rng(1)
    grass = np.clip(rng.normal(180, 30, size=(240, 320, 1)).repeat(3, axis=2), 0, 255).astype(np.uint8)
    image = Image.fromarray(grass)
    ImageDraw.Draw(image).polygon([(60, 200), (90, 190), (260, 40), (240, 35)], fill=(60, 130, 50))
    assert paper_leaf_mask(image) is None


def test_blank_paper_with_no_leaf_has_no_mask():
    assert paper_leaf_mask(Image.new("RGB", (320, 240), (240, 240, 240))) is None


def test_the_crop_is_a_square_around_the_leaf_inside_the_photo():
    image = Image.new("RGB", (400, 300), (240, 240, 240))
    mask = np.zeros((300, 400), dtype=bool)
    mask[100:140, 180:220] = True  # a 40 x 40 leaf
    cropped, cropped_mask = crop_around_leaf(image, mask)
    assert cropped.size == (cropped_mask.shape[1], cropped_mask.shape[0])
    assert cropped.size[0] == cropped.size[1] and 40 < cropped.size[0] < 60
    assert cropped_mask.sum() == mask.sum()  # the whole leaf is kept


def test_a_long_leaf_keeps_its_whole_length():
    image = Image.new("RGB", (240, 320), (240, 240, 240))
    mask = np.zeros((320, 240), dtype=bool)
    mask[5:315, 110:125] = True
    _, cropped_mask = crop_around_leaf(image, mask)
    assert cropped_mask.sum() == mask.sum()


def test_composite_keeps_the_leaf_and_replaces_the_paper():
    image = leaf_on_paper()
    mask = paper_leaf_mask(image)
    out = np.asarray(composite(image, mask, Image.new("RGB", image.size, NEUTRAL)))
    assert tuple(out[10, 10]) == NEUTRAL
    assert tuple(out[172, 100]) == (60, 130, 50)


def test_random_backgrounds_have_the_requested_size(tmp_path):
    photo = tmp_path / "healthy.jpg"
    field_photo((200, 150)).save(photo)
    rng = random.Random(1)
    for _ in range(20):
        assert random_background((320, 240), [photo], rng).size == (320, 240)
        assert random_background((120, 300), [], rng).size == (120, 300)


def test_masks_are_written_once_and_read_back(tmp_path, monkeypatch):
    cache = tmp_path / "cache"
    monkeypatch.setattr(backgrounds, "cache_dir", lambda source, side: cache / source / f"s{side}")
    folder = cache / "src" / "s320"
    folder.mkdir(parents=True)
    leaf_on_paper().save(folder / "a.jpg", quality=95)
    field_photo().save(folder / "b.jpg", quality=95)
    split = tmp_path / "split.csv"
    with open(split, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["sha1", "source", "relative_path", "source_class", "label", "split", "group", "width", "height"])
        writer.writerow(["a", "src", "a.jpg", "x", "LEAF_BLAST", "train", 1, 320, 240])
        writer.writerow(["b", "src", "b.jpg", "x", "HEALTHY", "train", 2, 320, 240])

    summary = write_masks([split], 320)

    assert summary["src"]["paper"] == 1 and summary["src"]["field"] == 1
    masks = PaperMasks(320)
    assert masks.get("src", "a") is not None and masks.get("src", "b") is None


def test_masks_must_exist_before_training_with_paper_replaced(tmp_path, monkeypatch):
    monkeypatch.setattr(backgrounds, "cache_dir", lambda source, side: tmp_path / source / f"s{side}")
    with pytest.raises(SystemExit):
        PaperMasks(320).get("missing-source", "a")


def test_the_dataset_removes_paper_only_where_a_mask_exists(tmp_path, monkeypatch):
    cache = tmp_path / "cache"
    for module in (backgrounds,):
        monkeypatch.setattr(module, "cache_dir", lambda source, side: cache / source / f"s{side}")
    import training.data as data

    monkeypatch.setattr(data, "cache_dir", lambda source, side: cache / source / f"s{side}")
    folder = cache / "src" / "s320"
    folder.mkdir(parents=True)
    leaf_on_paper().save(folder / "a.jpg", quality=95)
    split = tmp_path / "split.csv"
    with open(split, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["sha1", "source", "relative_path", "source_class", "label", "split", "group", "width", "height"])
        writer.writerow(["a", "src", "a.jpg", "x", "LEAF_BLAST", "test", 1, 320, 240])
    write_masks([split], 320)
    record = Record("a", "src", "a.jpg", "LEAF_BLAST", "test")

    evaluation = CachedPhotos([record], 320, 224, 224, train=False, paper="replace", masks=PaperMasks(320))
    kept = CachedPhotos([record], 320, 224, 224, train=False)
    with Image.open(folder / "a.jpg") as image:
        removed = np.asarray(evaluation.remove_paper(record, image.convert("RGB")))
    assert tuple(removed[0, 0]) == NEUTRAL
    assert evaluation[0][0].shape == kept[0][0].shape == (3, 224, 224)
    training = CachedPhotos([record], 320, 224, 224, train=True, augment="strong", paper="replace", masks=PaperMasks(320))
    assert training[0][0].shape == (3, 224, 224)


def test_paper_replace_without_masks_is_refused():
    with pytest.raises(ValueError):
        CachedPhotos([], 320, 224, 224, train=True, paper="replace")
    with pytest.raises(ValueError):
        CachedPhotos([], 320, 224, 224, train=True, paper="crop")


def test_balanced_weights_give_every_class_the_same_share_and_damp_big_sources():
    records = ([Record(f"a{i}", "big", "", "BACTERIAL_LEAF_BLIGHT", "train") for i in range(400)]
               + [Record(f"b{i}", "small", "", "BACTERIAL_LEAF_BLIGHT", "train") for i in range(100)]
               + [Record(f"c{i}", "small", "", "HEALTHY", "train") for i in range(50)])
    weights = source_balanced_weights(records)

    per_class, per_source = defaultdict(float), defaultdict(float)
    for record, weight in zip(records, weights):
        per_class[record.label] += weight
        if record.label == "BACTERIAL_LEAF_BLIGHT":
            per_source[record.source] += weight
    assert per_class["BACTERIAL_LEAF_BLIGHT"] == pytest.approx(per_class["HEALTHY"])
    # 400 vs 100 photos: shares 2:1 (square roots), not 4:1
    assert per_source["big"] / per_source["small"] == pytest.approx(2.0)
    assert all(w > 0 for w in weights)
