import random

from agrisage_ai.labels import OUT_OF_SCOPE
from training.pool import PooledPhoto, assign_pool
from training.prepare import group_photos


def make(source: str, label: str, n: int, prefix: str) -> list[PooledPhoto]:
    return [PooledPhoto(f"{source}/{label}/{prefix}{i}.jpg", label, label, sha1=f"{source}-{label}-{prefix}{i}",
                        phash=random.Random(f"{source}{label}{prefix}{i}").getrandbits(64), source=source)
            for i in range(n)]


def pool() -> list[PooledPhoto]:
    photos = []
    for source in ("A", "B", "C"):
        for label in ("LEAF_BLAST", "HEALTHY"):
            photos += make(source, label, 40, "p")
        photos += make(source, OUT_OF_SCOPE, 10, "o")
    return photos


def test_holdout_source_is_only_a_test_set_and_never_leaks_into_training():
    photos = pool()
    # A photo of the held-out source A that is also in source B (an exact copy) and one only a near copy of it.
    copy_in_b = next(p for p in photos if p.source == "B" and p.label == "HEALTHY")
    original = next(p for p in photos if p.source == "A" and p.label == "HEALTHY")
    copy_in_b.sha1, copy_in_b.phash = original.sha1, original.phash
    near_in_c = next(p for p in photos if p.source == "C" and p.label == "HEALTHY")
    near_in_c.phash = original.phash ^ 0b11

    group_photos(photos, max_distance=4)
    assign_pool(photos, holdout="A", val_ratio=0.15, test_ratio=0.0, seed=1)

    held_in_scope = [p for p in photos if p.source == "A" and p.label != OUT_OF_SCOPE]
    assert {p.split for p in held_in_scope} == {"test"}
    assert {p.split for p in photos if p.source == "A" and p.label == OUT_OF_SCOPE} == {"ood"}
    # nothing out of scope is taken from the other sources
    assert {p.split for p in photos if p.source != "A" and p.label == OUT_OF_SCOPE} == {"excluded"}
    # copies of a test photo are not trained on
    assert copy_in_b.split == "excluded" and near_in_c.split == "excluded"
    trained = [p for p in photos if p.split in ("train", "val")]
    assert trained and {p.source for p in trained} == {"B", "C"}
    test_groups = {p.group for p in photos if p.split == "test"}
    assert not test_groups & {p.group for p in trained}


def test_pooled_split_gives_every_source_a_share_of_each_split():
    photos = pool()
    group_photos(photos, max_distance=4)
    assign_pool(photos, holdout=None, val_ratio=0.15, test_ratio=0.15, seed=3)

    for split in ("train", "val", "test"):
        assert {p.source for p in photos if p.split == split} == {"A", "B", "C"}
    assert {p.split for p in photos if p.label == OUT_OF_SCOPE} == {"ood"}
    spans = {}
    for p in photos:
        spans.setdefault(p.group, set()).add(p.split)
    assert all(len(s) == 1 for s in spans.values())


def test_a_group_is_capped_in_train_and_val_but_not_in_test():
    from training.pool import PooledPhoto, cap_group_sizes

    def photo(i, group, split):
        p = PooledPhoto.__new__(PooledPhoto)
        p.sha1, p.group, p.split = f"{i:040d}", group, split
        return p

    photos = [photo(i, 1, "train") for i in range(5)] + [photo(10 + i, 2, "val") for i in range(2)]
    photos += [photo(20 + i, 3, "test") for i in range(4)]
    dropped = cap_group_sizes(photos, 3)
    assert dropped == 2
    assert sum(p.split == "train" for p in photos) == 3
    assert sum(p.split == "val" for p in photos) == 2
    assert sum(p.split == "test" for p in photos) == 4, "the held-out source is never thinned"
    assert cap_group_sizes(photos, 0) == 0
