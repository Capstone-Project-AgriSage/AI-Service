import random
from collections import defaultdict

from agrisage_ai.labels import OUT_OF_SCOPE
from training.prepare import Photo, assign_splits, group_photos


def photos(label: str, count: int, start: int = 0) -> list[Photo]:
    # Random 64-bit hashes are ~32 bits apart, so no near copies unless a test makes one.
    return [Photo(f"{label}/{i}.jpg", label, label, sha1=f"{label}-{i}",
                  phash=random.Random(f"{label}-{i}").getrandbits(64))
            for i in range(start, start + count)]


def split_by_group(items: list[Photo]) -> dict[int, set[str]]:
    seen = defaultdict(set)
    for p in items:
        seen[p.group].add(p.split)
    return seen


def test_exact_and_near_copies_share_a_group_and_a_split():
    items = photos("LEAF_BLAST", 40) + photos("HEALTHY", 40)
    items[1].sha1 = items[0].sha1  # exact copy
    items[3].phash = items[2].phash ^ 0b101  # 2 bits apart: near copy
    group_photos(items, max_distance=4)
    assert items[0].group == items[1].group
    assert items[2].group == items[3].group
    assign_splits(items, 0.15, 0.15, seed=1)
    assert all(len(splits) == 1 for splits in split_by_group(items).values())


def test_copies_with_different_labels_are_excluded():
    items = photos("LEAF_BLAST", 20) + photos("BACTERIAL_LEAF_BLIGHT", 20)
    items[20].sha1 = items[0].sha1
    group_photos(items, max_distance=2)
    conflicts = assign_splits(items, 0.15, 0.15, seed=1)
    assert len(conflicts) == 1
    assert items[0].split == items[20].split == "excluded"


def test_out_of_scope_photos_are_never_trained_on():
    items = photos("LEAF_BLAST", 30) + photos(OUT_OF_SCOPE, 10)
    group_photos(items, max_distance=2)
    assign_splits(items, 0.15, 0.15, seed=1)
    assert {p.split for p in items if p.label == OUT_OF_SCOPE} == {"ood"}


def test_split_is_stratified_and_repeatable():
    def run():
        items = photos("LEAF_BLAST", 100) + photos("HEALTHY", 40)
        group_photos(items, max_distance=2)
        assign_splits(items, 0.15, 0.15, seed=7)
        return items

    first, second = run(), run()
    assert [p.split for p in first] == [p.split for p in second]
    for label, n in (("LEAF_BLAST", 100), ("HEALTHY", 40)):
        test = sum(1 for p in first if p.label == label and p.split == "test")
        val = sum(1 for p in first if p.label == label and p.split == "val")
        assert test == round(n * 0.15)
        assert val == round(n * 0.15)
