"""Audit a downloaded dataset and write a fixed, reproducible split.

    python -m training.prepare --source mendeley-hx6f852hw4-v2

What it does (AI master document §12-14):
  1. reads every photo, maps its class folder onto a production class (or OUT_OF_SCOPE);
  2. groups exact copies (same bytes) and near copies (perceptual hash), so one photo never lands in two splits;
  3. drops groups whose copies carry different labels, and reports them;
  4. splits groups per class into train / val / test; OUT_OF_SCOPE photos only go to "ood" (never trained on);
  5. writes splits/<source>-<version>.csv (committed: the whole team trains on the same split) and an audit report;
  6. stores a downsized copy of every photo under data/cache/ so training does not decode 1 MB JPEGs every epoch.
When the split file already exists (a fresh clone), it is kept: only step 6 runs, after checking every photo of the
split is present with the same bytes.
"""

import argparse
import csv
import hashlib
import io
import random
import statistics
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import imagehash
from PIL import Image, ImageOps

from agrisage_ai.images import resize_short_side
from agrisage_ai.labels import CLASS_CODES, OUT_OF_SCOPE
from training.download import extracted_dir
from training.sources import SOURCES, Source, normalise

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".webp"}
SPLITS_DIR = Path("splits")
CACHE_ROOT = Path("data/cache")
SPLIT_COLUMNS = [
    "sha1", "source", "relative_path", "source_class", "label", "split", "group", "width", "height",
]


@dataclass
class Photo:
    relative_path: str
    source_class: str
    label: str
    sha1: str = ""
    phash: int = 0
    width: int = 0
    height: int = 0
    error: str = ""
    group: int = -1
    split: str = ""


def cache_dir(source_key: str, short_side: int) -> Path:
    return CACHE_ROOT / source_key / f"s{short_side}"


def find_photos(source: Source, root: Path) -> tuple[list[Photo], list[str]]:
    photos, unmapped = [], []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        label, source_class = None, None
        parents = list(path.relative_to(root).parents)
        if any(normalise(p.name).startswith(prefix) for p in parents for prefix in source.skip_folder_prefixes):
            continue
        for parent in parents:
            if parent.name and normalise(parent.name) in source.class_map:
                source_class = parent.name
                label = source.class_map[normalise(parent.name)]
                break
        relative = path.relative_to(root).as_posix()
        if label is None:
            unmapped.append(relative)
        else:
            photos.append(Photo(relative, source_class, label))
    return photos, unmapped


def _read(args: tuple[str, str, str, int]) -> tuple[str, str, int, int, int, str]:
    """Worker: hash one photo and write its cached copy. Returns (path, sha1, phash, width, height, error)."""
    root, relative, cache, short_side = args
    try:
        data = (Path(root) / relative).read_bytes()
        sha1 = hashlib.sha1(data).hexdigest()
        with Image.open(io.BytesIO(data)) as image:
            width, height = image.size
            if image.getexif().get(0x0112, 1) in (5, 6, 7, 8):  # stored sideways
                width, height = height, width
            image.draft("RGB", (short_side * 2, short_side * 2))  # JPEG: decode at a reduced scale, much faster
            small = resize_short_side(ImageOps.exif_transpose(image).convert("RGB"), short_side)
        phash = int(str(imagehash.phash(small)), 16)
        target = Path(cache) / f"{sha1}.jpg"
        if not target.exists():
            small.save(target, "JPEG", quality=95)
        return relative, sha1, phash, width, height, ""
    except Exception as error:  # a broken file is reported, not fatal
        return relative, "", 0, 0, 0, f"{type(error).__name__}: {error}"


def group_photos(photos: list[Photo], max_distance: int) -> list[tuple[str, str, int]]:
    """Union-find over exact and near copies. Returns the near-copy pairs (path a, path b, distance) for the report."""
    parent = list(range(len(photos)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(a: int, b: int) -> None:
        parent[find(a)] = find(b)

    first_by_sha: dict[str, int] = {}
    for i, photo in enumerate(photos):
        if photo.sha1 in first_by_sha:
            union(i, first_by_sha[photo.sha1])
        else:
            first_by_sha[photo.sha1] = i

    pairs = []
    for i in range(len(photos)):
        for j in range(i + 1, len(photos)):
            if photos[i].sha1 == photos[j].sha1:
                continue
            distance = (photos[i].phash ^ photos[j].phash).bit_count()
            if distance <= max_distance:
                union(i, j)
                pairs.append((photos[i].relative_path, photos[j].relative_path, distance))

    roots: dict[int, int] = {}
    for i, photo in enumerate(photos):
        photo.group = roots.setdefault(find(i), len(roots))
    return pairs


def assign_splits(photos: list[Photo], val_ratio: float, test_ratio: float, seed: int) -> list[int]:
    """Assign whole groups to splits, per class. Returns the groups dropped for mixing labels."""
    groups: dict[int, list[Photo]] = defaultdict(list)
    for photo in photos:
        groups[photo.group].append(photo)

    conflicts = []
    by_label: dict[str, list[int]] = defaultdict(list)
    for group_id, members in sorted(groups.items()):
        labels = {photo.label for photo in members}
        if len(labels) > 1:
            conflicts.append(group_id)
            for photo in members:
                photo.split = "excluded"
        elif OUT_OF_SCOPE in labels:
            for photo in members:
                photo.split = "ood"
        else:
            by_label[labels.pop()].append(group_id)

    rng = random.Random(seed)
    for label in sorted(by_label):
        group_ids = by_label[label]
        rng.shuffle(group_ids)
        total = sum(len(groups[g]) for g in group_ids)
        quota = {"test": round(total * test_ratio), "val": round(total * val_ratio)}
        filled = {"test": 0, "val": 0}
        for group_id in group_ids:
            size = len(groups[group_id])
            split = next((s for s in ("test", "val") if filled[s] < quota[s]), "train")
            if split != "train":
                filled[split] += size
            for photo in groups[group_id]:
                photo.split = split
    return conflicts


def assign_eval_only(photos: list[Photo]) -> list[int]:
    """External sources: no split. In-scope photos are all test photos ("external"), out-of-scope ones "ood".

    Copies of one photo filed under different classes are dropped, as for an internal source.
    """
    groups: dict[int, list[Photo]] = defaultdict(list)
    for photo in photos:
        groups[photo.group].append(photo)
    conflicts = []
    for group_id, members in sorted(groups.items()):
        if len({p.label for p in members}) > 1:
            conflicts.append(group_id)
            for photo in members:
                photo.split = "excluded"
        else:
            for photo in members:
                photo.split = "ood" if photo.label == OUT_OF_SCOPE else "external"
    return conflicts


def write_split(path: Path, source: Source, photos: list[Photo]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=SPLIT_COLUMNS)
        writer.writeheader()
        for p in sorted(photos, key=lambda p: (p.split, p.label, p.relative_path)):
            writer.writerow({
                "sha1": p.sha1, "source": source.key, "relative_path": p.relative_path, "source_class": p.source_class,
                "label": p.label, "split": p.split, "group": p.group, "width": p.width, "height": p.height,
            })


def write_report(path: Path, source: Source, photos: list[Photo], broken: list[Photo], unmapped: list[str],
                 pairs: list[tuple[str, str, int]], conflicts: list[int], args: argparse.Namespace) -> None:
    exact = sum(n - 1 for n in Counter(p.sha1 for p in photos).values() if n > 1)
    lines = [
        f"# Audit — {source.title}",
        "",
        f"- Source: {source.page} ({source.licence})",
        f"- Citation: {source.citation}",
        (f"- Role: external evaluation set, never trained on or tuned on; near-copy distance ≤ {args.max_distance} "
         "(64-bit pHash)" if source.role == "external" else
         f"- Split: seed {args.seed}, val {args.val_ratio:.0%}, test {args.test_ratio:.0%}, "
         f"near-copy distance ≤ {args.max_distance} (64-bit pHash)"),
        f"- Photos read: {len(photos)}; unreadable: {len(broken)}; outside known class folders: {len(unmapped)}",
        f"- Exact copies (same bytes, beyond the first): {exact}; near-copy pairs: {len(pairs)}; "
        f"groups dropped for mixed labels: {len(conflicts)}",
        f"- Groups after merging copies: {len({p.group for p in photos})} (a group never spans two splits)",
        "",
        "## Photos per source class",
        "",
        "| Source folder | Maps to | Photos |",
        "|---|---|---|",
    ]
    for (folder, label), n in sorted(Counter((p.source_class, p.label) for p in photos).items()):
        lines.append(f"| {folder} | {label} | {n} |")

    splits = ["external" if source.role == "external" else "train"]
    splits += [] if source.role == "external" else ["val", "test"]
    splits += ["ood", "excluded"]
    counts = Counter((p.label, p.split) for p in photos)
    lines += ["", "## Photos per class and split", "", "| Class | " + " | ".join(splits) + " |",
              "|---|" + "---|" * len(splits)]
    for label in [*CLASS_CODES, OUT_OF_SCOPE]:
        lines.append(f"| {label} | " + " | ".join(str(counts[(label, s)]) for s in splits) + " |")

    widths, heights = [p.width for p in photos], [p.height for p in photos]
    if photos:
        lines += ["", "## Image sizes", "",
                  f"- width: min {min(widths)}, median {statistics.median(widths):.0f}, max {max(widths)}",
                  f"- height: min {min(heights)}, median {statistics.median(heights):.0f}, max {max(heights)}"]
    excluded = sorted((p for p in photos if p.split == "excluded"), key=lambda p: (p.group, p.relative_path))
    if excluded:
        lines += ["", "## Dropped: copies of one photo filed under different classes", "", "| Group | Photo | Folder |",
                  "|---|---|---|"]
        lines += [f"| {p.group} | {p.relative_path} | {p.source_class} |" for p in excluded]
    if pairs:
        lines += ["", "## Near-copy pairs (look at a few by eye)", "", "| Photo A | Photo B | Distance |", "|---|---|---|"]
        lines += [f"| {a} | {b} | {d} |" for a, b, d in sorted(pairs, key=lambda x: x[2])[:200]]
        if len(pairs) > 200:
            lines.append(f"| … {len(pairs) - 200} more | | |")
    if broken:
        lines += ["", "## Unreadable files", ""] + [f"- {p.relative_path}: {p.error}" for p in broken]
    if unmapped:
        lines += ["", "## Files outside known class folders", ""] + [f"- {u}" for u in unmapped[:50]]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_all(photos: list[Photo], root: Path, cache: Path, args: argparse.Namespace) -> None:
    by_path = {p.relative_path: p for p in photos}
    jobs = [(str(root), p.relative_path, str(cache), args.cache_short_side) for p in photos]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for n, (relative, sha1, phash, width, height, error) in enumerate(pool.map(_read, jobs, chunksize=8), 1):
            photo = by_path[relative]
            photo.sha1, photo.phash, photo.width, photo.height, photo.error = sha1, phash, width, height, error
            if n % 100 == 0 or n == len(jobs):
                print(f"\r  read {n}/{len(jobs)}", end="", flush=True)
    print()

    # A worker that ran out of memory (a training run on the same machine, or large photos) reports its photo as
    # unreadable although the file is fine. Read the failures once more, one at a time, before calling them broken.
    failed = [p for p in photos if p.error]
    if failed:
        print(f"  {len(failed)} photos failed in the workers; reading them again one by one")
        for photo in failed:
            relative, sha1, phash, width, height, error = _read((str(root), photo.relative_path, str(cache),
                                                                 args.cache_short_side))
            photo.sha1, photo.phash, photo.width, photo.height, photo.error = sha1, phash, width, height, error
        print(f"  still unreadable: {sum(1 for p in failed if p.error)}")


def rebuild_cache(split_path: Path, root: Path, cache: Path, args: argparse.Namespace) -> None:
    with open(split_path, newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    print(f"{split_path} exists (the shared split): building the cache for its {len(rows)} photos")
    photos = [Photo(r["relative_path"], r["source_class"], r["label"]) for r in rows]
    missing = [p.relative_path for p in photos if not (root / p.relative_path).exists()]
    if missing:
        raise SystemExit(f"{len(missing)} photos of the split are missing, e.g. {missing[0]}; download again")
    read_all(photos, root, cache, args)
    expected = {r["relative_path"]: r["sha1"] for r in rows}
    different = [p.relative_path for p in photos if p.error or p.sha1 != expected[p.relative_path]]
    if different:
        raise SystemExit(f"{len(different)} photos differ from the split, e.g. {different[0]}; "
                         "the download is not the dataset version this split was made from")
    print(f"cache ready: {cache}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", choices=sorted(SOURCES), required=True)
    parser.add_argument("--version", default=None,
                        help="split version (default v1; eval for an external source); a new version "
                             "never overwrites an old one")
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--test-ratio", type=float, default=0.15)
    parser.add_argument("--seed", type=int, default=20261010)
    parser.add_argument("--max-distance", type=int, default=6, help="pHash bits that may differ for a near copy")
    parser.add_argument("--cache-short-side", type=int, default=320)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--force", action="store_true",
                        help="make the split again even though it exists (otherwise an existing split is kept and "
                             "only the cache is built)")
    args = parser.parse_args(argv)

    source = SOURCES[args.source]
    root = extracted_dir(source)
    if not root.exists():
        raise SystemExit(f"{root} not found; run: python -m training.download --source {source.key}")
    version = args.version or ("eval" if source.role == "external" else "v1")
    split_path = SPLITS_DIR / f"{source.key}-{version}.csv"
    cache = cache_dir(source.key, args.cache_short_side)
    cache.mkdir(parents=True, exist_ok=True)

    if split_path.exists() and not args.force:
        # A teammate with a fresh clone: keep the committed split, only build the cache and check the photos match.
        rebuild_cache(split_path, root, cache, args)
        return

    photos, unmapped = find_photos(source, root)
    print(f"{len(photos)} photos in known class folders, {len(unmapped)} elsewhere")
    read_all(photos, root, cache, args)

    broken = [p for p in photos if p.error]
    photos = [p for p in photos if not p.error]
    pairs = group_photos(photos, args.max_distance)
    conflicts = (assign_eval_only(photos) if source.role == "external"
                 else assign_splits(photos, args.val_ratio, args.test_ratio, args.seed))

    write_split(split_path, source, photos)
    report_path = split_path.with_suffix(".md")
    write_report(report_path, source, photos, broken, unmapped, pairs, conflicts, args)
    print(f"wrote {split_path} and {report_path}")
    for split, n in sorted(Counter(p.split for p in photos).items()):
        print(f"  {split}: {n}")


if __name__ == "__main__":
    sys.exit(main())
