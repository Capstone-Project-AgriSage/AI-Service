"""Pool several sources into one split file, optionally holding one source out entirely.

    # leave-one-source-out: train and tune on the other sources, test on the held-out one
    python -m training.pool --name pool-hold-hx6 --holdout mendeley-hx6f852hw4-v2 \
        --sources mendeley-hx6f852hw4-v2 mendeley-kx9rx8p2mz-v1 mendeley-sjkptpgv79-v1

    # pooled in-domain split: every source contributes to train, val and test
    python -m training.pool --name pool-all --sources mendeley-hx6f852hw4-v2 mendeley-kx9rx8p2mz-v1 ...

Why: a model trained on one dataset scored 0.92 on its own test photos and 0.49-0.58 on other datasets. Holding a
whole source out measures what a new place, camera and season do to the model, which a random split cannot.

Rules (same as training.prepare, applied across sources):
  - exact and near copies are grouped across sources too, and a group never spans two splits;
  - held-out mode: every photo of a group that touches the held-out source is dropped from the others, so no copy of a
    test photo is trained on; photos of diseases outside the five classes are used only from the held-out source;
  - the split is written to splits/<name>.csv and committed, so the whole team trains on the same photos.
Needs the cache of every source (python -m training.prepare --source <key>).
"""

import argparse
import csv
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import imagehash
from PIL import Image

from agrisage_ai.labels import OUT_OF_SCOPE
from training.prepare import SPLIT_COLUMNS, SPLITS_DIR, Photo, assign_splits, cache_dir, group_photos
from training.provenance import utf8_console
from training.sources import SOURCES

IN_SCOPE_SPLITS = ("train", "val", "test", "external")


@dataclass
class PooledPhoto(Photo):
    source: str = ""


def split_file_for(key: str) -> Path:
    version = "eval" if SOURCES[key].role == "external" else "v1"
    return SPLITS_DIR / f"{key}-{version}.csv"


def load_source(key: str) -> list[PooledPhoto]:
    """Photos of one source from its committed split file; its own train/val/test assignment is ignored."""
    path = split_file_for(key)
    if not path.exists():
        raise SystemExit(f"{path} not found; run: python -m training.prepare --source {key}")
    photos = []
    with open(path, newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["split"] == "excluded":
                continue
            photos.append(PooledPhoto(
                relative_path=row["relative_path"], source_class=row["source_class"], label=row["label"],
                sha1=row["sha1"], width=int(row["width"] or 0), height=int(row["height"] or 0),
                split="ood" if row["split"] == "ood" else "", source=key))
    return photos


def add_phashes(photos: list[PooledPhoto], cache_short_side: int) -> None:
    for photo in photos:
        with Image.open(cache_dir(photo.source, cache_short_side) / f"{photo.sha1}.jpg") as image:
            photo.phash = int(str(imagehash.phash(image)), 16)


def assign_pool(photos: list[PooledPhoto], holdout: str | None, val_ratio: float, test_ratio: float,
                seed: int) -> None:
    """Set `split` on every photo. Groups must already be computed (training.prepare.group_photos)."""
    if holdout is None:
        trainable = [p for p in photos if p.label != OUT_OF_SCOPE]
        assign_splits(trainable, val_ratio, test_ratio, seed)
        for photo in photos:
            if photo.label == OUT_OF_SCOPE:
                photo.split = "ood"
        return

    held_groups = {p.group for p in photos if p.source == holdout}
    for photo in photos:
        if photo.source == holdout:
            photo.split = "ood" if photo.label == OUT_OF_SCOPE else "test"
        elif photo.group in held_groups or photo.label == OUT_OF_SCOPE:
            photo.split = "excluded"
    remaining = [p for p in photos if not p.split]
    assign_splits(remaining, val_ratio, 0.0, seed)


def cap_group_sizes(photos: list[PooledPhoto], max_per_group: int, splits: tuple[str, ...] = ("train", "val")) -> int:
    """Keep at most `max_per_group` photos of every near-copy group in `splits`; the rest are excluded.

    Some sources are a few hundred photographs cropped, flipped and re-saved into thousands of files. Left alone they
    dominate training and validation with copies of the same few leaves. Returns how many photos were dropped.
    """
    if max_per_group <= 0:
        return 0
    kept: Counter = Counter()
    dropped = 0
    for photo in sorted(photos, key=lambda p: (p.group, p.sha1)):
        if photo.split in splits:
            kept[photo.group] += 1
            if kept[photo.group] > max_per_group:
                photo.split = "excluded"
                dropped += 1
    return dropped


def write_pool(path: Path, photos: list[PooledPhoto]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=SPLIT_COLUMNS)
        writer.writeheader()
        for p in sorted(photos, key=lambda p: (p.split, p.label, p.source, p.relative_path)):
            if p.split == "excluded":
                continue
            writer.writerow({
                "sha1": p.sha1, "source": p.source, "relative_path": p.relative_path, "source_class": p.source_class,
                "label": p.label, "split": p.split, "group": p.group, "width": p.width, "height": p.height,
            })


def summary(photos: list[PooledPhoto]) -> str:
    counts = Counter((p.source, p.split, p.label) for p in photos if p.split != "excluded")
    lines = []
    for split in ("train", "val", "test", "ood"):
        per_source = Counter()
        for (source, s, _), n in counts.items():
            if s == split:
                per_source[source] += n
        if per_source:
            lines.append(f"  {split}: {sum(per_source.values())} (" +
                         ", ".join(f"{k.split('-')[1]} {v}" for k, v in sorted(per_source.items())) + ")")
    dropped = sum(1 for p in photos if p.split == "excluded")
    return "\n".join(lines + [f"  dropped: {dropped}"])


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", required=True, help="output file splits/<name>.csv")
    parser.add_argument("--sources", nargs="+", required=True, choices=sorted(SOURCES))
    parser.add_argument("--holdout", choices=sorted(SOURCES), help="source used only as the test set")
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--test-ratio", type=float, default=0.15, help="only without --holdout")
    parser.add_argument("--seed", type=int, default=20261010)
    parser.add_argument("--max-distance", type=int, default=6)
    parser.add_argument("--cache-short-side", type=int, default=320)
    parser.add_argument("--max-per-group", type=int, default=0,
                        help="keep at most this many photos of a near-copy group in train and val (0 = all)")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)
    utf8_console()

    if args.holdout and args.holdout not in args.sources:
        raise SystemExit("--holdout must be one of --sources")
    path = SPLITS_DIR / f"{args.name}.csv"
    if path.exists() and not args.force:
        raise SystemExit(f"{path} exists; the team trains on it. Use a new --name, or --force on purpose.")

    photos = [p for key in args.sources for p in load_source(key)]
    print(f"{len(photos)} photos from {len(args.sources)} sources; hashing")
    add_phashes(photos, args.cache_short_side)
    group_photos(photos, args.max_distance)

    # Copies of one photo filed under different classes are label noise whichever source they come from.
    labels_by_group: dict[int, set[str]] = {}
    for p in photos:
        labels_by_group.setdefault(p.group, set()).add(p.label)
    noisy = {g for g, labels in labels_by_group.items() if len(labels) > 1}
    for p in photos:
        if p.group in noisy:
            p.split = "excluded"
    usable = [p for p in photos if p.split != "excluded"]
    assign_pool(usable, args.holdout, args.val_ratio, args.test_ratio, args.seed)
    capped = cap_group_sizes(usable, args.max_per_group)
    if capped:
        print(f"  capped at {args.max_per_group} per near-copy group: {capped} photos left out of train/val")

    write_pool(path, photos)
    print(f"wrote {path}" + (f" (held out: {args.holdout})" if args.holdout else ""))
    print(summary(photos))


if __name__ == "__main__":
    sys.exit(main())
