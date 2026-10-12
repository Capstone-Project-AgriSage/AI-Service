from training.prepare import find_photos
from training.sources import MENDELEY_DAFFODIL_V1, MENDELEY_SETHY_V2, Source


def _touch(root, *parts):
    path = root.joinpath(*parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x")


def test_a_dataset_s_own_augmented_copies_are_skipped(tmp_path):
    _touch(tmp_path, "Rice Blast", "orginal", "Rice Blast", "a.jpg")
    _touch(tmp_path, "Rice Blast", "augmented", "Aug Rice Blast", "aug_0_1.jpeg")
    _touch(tmp_path, "Healthy _leaf", "orginal", "leaf", "h.jpg")
    _touch(tmp_path, "Healthy _leaf", "aug", "aug_0_2.jpeg")
    _touch(tmp_path, "Rice", "orginal", "rice", "plants.jpg")
    photos, unmapped = find_photos(MENDELEY_DAFFODIL_V1, tmp_path)
    assert sorted((p.source_class, p.label) for p in photos) == [
        ("Healthy _leaf", "HEALTHY"), ("Rice Blast", "LEAF_BLAST")]
    assert unmapped == ["Rice/orginal/rice/plants.jpg"], "whole-plant photos are neither a class nor out of scope"


def test_a_source_without_skip_prefixes_keeps_everything(tmp_path):
    _touch(tmp_path, "Blast", "a.jpg")
    _touch(tmp_path, "Blast", "aug", "b.jpg")
    source = Source(key="k", title="t", page="p", licence="l", citation="c", files=(), class_map={"blast": "LEAF_BLAST"})
    photos, _ = find_photos(source, tmp_path)
    assert len(photos) == 2


def test_the_indian_dataset_maps_its_four_folders():
    assert MENDELEY_SETHY_V2.class_map["blast"] == "LEAF_BLAST"
    assert MENDELEY_SETHY_V2.class_map["bacterialblight"] == "BACTERIAL_LEAF_BLIGHT"
    assert MENDELEY_SETHY_V2.class_map["tungro"] == "OUT_OF_SCOPE"
