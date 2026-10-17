"""Leaves photographed on paper: find the leaf, and take the paper away from the model.

    python -m training.backgrounds --split splits/pool7-*.csv

Three sources photograph leaves on white, grey or bluish paper (Daffodil, RiceLeafBD Dhaka, Dhan-Shomadhan), and on
paper they show almost only Leaf Blast, Sheath Blight and Healthy, while Brown Spot and Bacterial Leaf Blight come
from field photos. A model learns "paper + lesion = Leaf Blast" (loso-v5: Dhan-Shomadhan's white-background Brown
Spot and Sheath Blight photos were all called Leaf Blast). With `--paper-background replace` in training.train:
  - training: the photo is cropped around the leaf and the paper is replaced by a random background (a blurred
    healthy field photo, or a plain natural colour);
  - evaluation: the same crop, and the paper becomes the ImageNet mean colour (zero after normalisation).
Field photos have no paper and are left as they are.

The mask is found once per cached photo (this command) and stored as data/cache/<source>/s<side>-mask-v2/: an index
of every photo and a PNG mask for each photo that has a paper background. It never looks at labels.
"""

import argparse
import csv
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

from agrisage_ai.images import IMAGENET_MEAN
from training.prepare import cache_dir

MASK_VERSION = "mask-v2"
NEUTRAL = tuple(round(c * 255) for c in IMAGENET_MEAN)

# Paper is bright, nearly colourless and smooth; a leaf (green, yellow, straw, brown lesions) is coloured or dark.
PAPER_MAX_SATURATION = 0.22
PAPER_MIN_VALUE = 0.45
# Median brightness step between neighbouring border pixels of the paper-coloured part. Measured on the photos mask-v1
# took for paper: real paper (Daffodil, Dhaka, Dhan-Shomadhan) 0-2/255, dry grey grass and soil in field photos
# (BanglaRiceLeaf, Sylhet) mostly 5-21/255.
PAPER_MAX_ROUGHNESS = 3 / 255 + 1e-6
LEAF_MIN_SATURATION = 0.18
LEAF_MAX_DARK_VALUE = 0.35
MIN_PLAIN_BORDER = 0.6
MIN_LEAF_FRACTION, MAX_LEAF_FRACTION = 0.01, 0.92


def mask_dir(source: str, short_side: int) -> Path:
    return cache_dir(source, short_side).with_name(f"s{short_side}-{MASK_VERSION}")


def paper_leaf_mask(image: Image.Image) -> np.ndarray | None:
    """Boolean leaf mask (True = leaf) when the photo is a leaf on plain paper, else None.

    The border decides: when most of it is bright, colourless and smooth, the photo is on paper. Leaf pixels are the
    coloured or dark ones; holes inside the leaf (grey-white blast lesions) are filled, specks removed."""
    rgb = np.asarray(image.convert("RGB"), dtype=np.float32) / 255.0
    height, width = rgb.shape[:2]
    value = rgb.max(axis=2)
    saturation = (value - rgb.min(axis=2)) / np.maximum(value, 1e-6)
    paper = (saturation < PAPER_MAX_SATURATION) & (value > PAPER_MIN_VALUE)

    band = max(2, round(0.04 * min(height, width)))
    border = np.ones((height, width), dtype=bool)
    border[band:-band, band:-band] = False
    if paper[border].mean() < MIN_PLAIN_BORDER:
        return None
    step = np.zeros((height, width), dtype=np.float32)
    step[:, 1:] += np.abs(np.diff(value, axis=1))
    step[1:, :] += np.abs(np.diff(value, axis=0))
    if np.median(step[border & paper]) > PAPER_MAX_ROUGHNESS:
        return None

    leaf = (saturation >= LEAF_MIN_SATURATION) | (value <= LEAF_MAX_DARK_VALUE)
    leaf = ndimage.binary_opening(leaf, iterations=1)
    leaf = ndimage.binary_closing(leaf, iterations=3, border_value=0)
    leaf = ndimage.binary_fill_holes(leaf)
    labels, count = ndimage.label(leaf)
    if count == 0:
        return None
    sizes = np.bincount(labels.ravel())
    sizes[0] = 0
    keep = sizes >= max(30, 0.003 * height * width)
    leaf = keep[labels]
    fraction = leaf.mean()
    if not MIN_LEAF_FRACTION <= fraction <= MAX_LEAF_FRACTION:
        return None
    return leaf


def crop_around_leaf(image: Image.Image, mask: np.ndarray, margin: float = 0.08) -> tuple[Image.Image, np.ndarray]:
    """A square around the leaf's bounding box (clipped to the photo), so a small leaf on a large sheet fills the view
    while a long thin leaf keeps its whole length."""
    rows, cols = np.flatnonzero(mask.any(axis=1)), np.flatnonzero(mask.any(axis=0))
    top, bottom, left, right = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
    side = round(max(bottom - top, right - left) * (1 + 2 * margin))
    centre_y, centre_x = (top + bottom) / 2, (left + right) / 2
    height, width = mask.shape
    top = int(np.clip(round(centre_y - side / 2), 0, max(0, height - side)))
    left = int(np.clip(round(centre_x - side / 2), 0, max(0, width - side)))
    bottom, right = min(height, top + side), min(width, left + side)
    return image.crop((left, top, right, bottom)), mask[top:bottom, left:right]


def composite(leaf_image: Image.Image, mask: np.ndarray, background: Image.Image) -> Image.Image:
    """The leaf over `background` (resized to fit), with a slightly soft edge so the cut is not a sharp outline."""
    alpha = Image.fromarray(mask.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(1.2))
    return Image.composite(leaf_image.convert("RGB"), background.convert("RGB").resize(leaf_image.size), alpha)


NATURAL_COLOURS = [  # soil, mud, straw, green, water, shade, grey, white
    (96, 72, 48), (121, 92, 61), (150, 120, 80), (190, 170, 120), (70, 100, 50), (110, 140, 70),
    (90, 110, 120), (40, 45, 40), (128, 128, 128), (200, 200, 195), (235, 235, 230),
]


def random_background(size: tuple[int, int], pool: list[Path], rng: random.Random) -> Image.Image:
    """Half the time a blurred healthy field photo (so no lesion of another class can leak in), otherwise a natural
    colour with a gentle brightness gradient."""
    width, height = size
    if pool and rng.random() < 0.5:
        with Image.open(rng.choice(pool)) as photo:
            photo = photo.convert("RGB")
        scale = max(width / photo.width, height / photo.height)
        if scale > 1:
            photo = photo.resize((round(photo.width * scale) + 1, round(photo.height * scale) + 1))
        left, top = rng.randint(0, photo.width - width), rng.randint(0, photo.height - height)
        return photo.crop((left, top, left + width, top + height)).filter(ImageFilter.GaussianBlur(rng.uniform(1.5, 5)))
    base = np.array(rng.choice(NATURAL_COLOURS), dtype=np.float32) + np.array([rng.uniform(-15, 15) for _ in range(3)])
    ramp = np.linspace(1 - rng.uniform(0, 0.25), 1 + rng.uniform(0, 0.25), height if rng.random() < 0.5 else width)
    shade = ramp[:, None] if len(ramp) == height else ramp[None, :]
    array = np.clip(base[None, None, :] * np.broadcast_to(shade, (height, width))[..., None], 0, 255)
    return Image.fromarray(array.astype(np.uint8))


class PaperMasks:
    """The stored masks of the photos that have a paper background, looked up by (source, sha1)."""

    def __init__(self, short_side: int):
        self.short_side = short_side
        self.has_mask: dict[str, set[str]] = {}

    def _load(self, source: str) -> set[str]:
        if source not in self.has_mask:
            index = mask_dir(source, self.short_side) / "index.csv"
            if not index.exists():
                raise SystemExit(f"{index} is missing: run python -m training.backgrounds --split <split> first")
            with open(index, newline="", encoding="utf-8") as stream:
                self.has_mask[source] = {row["sha1"] for row in csv.DictReader(stream) if row["paper"] == "1"}
        return self.has_mask[source]

    def get(self, source: str, sha1: str) -> np.ndarray | None:
        if sha1 not in self._load(source):
            return None
        with Image.open(mask_dir(source, self.short_side) / f"{sha1}.png") as image:
            return np.asarray(image.convert("L")) > 127


def write_masks(splits: list[Path], short_side: int) -> dict[str, Counter]:
    """Masks for every cached photo of every source named in the splits (all of a source's photos, so any split or
    external evaluation of that source finds its masks)."""
    sources = set()
    for split in splits:
        with open(split, newline="", encoding="utf-8") as stream:
            sources |= {row["source"] for row in csv.DictReader(stream)}
    summary: dict[str, Counter] = {}
    for source in sorted(sources):
        folder = mask_dir(source, short_side)
        folder.mkdir(parents=True, exist_ok=True)
        photos = sorted(path.stem for path in cache_dir(source, short_side).glob("*.jpg"))
        if not photos:
            raise SystemExit(f"{cache_dir(source, short_side)} has no cached photos: run training.prepare first")
        counts = Counter()
        with open(folder / "index.csv", "w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["sha1", "paper", "leaf_fraction"])
            for n, sha1 in enumerate(photos, 1):
                with Image.open(cache_dir(source, short_side) / f"{sha1}.jpg") as image:
                    mask = paper_leaf_mask(image)
                if mask is None:
                    writer.writerow([sha1, 0, ""])
                    counts["field"] += 1
                else:
                    Image.fromarray(mask.astype(np.uint8) * 255).save(folder / f"{sha1}.png", optimize=True)
                    writer.writerow([sha1, 1, f"{mask.mean():.4f}"])
                    counts["paper"] += 1
                if n % 500 == 0:
                    print(f"\r  {source}: {n}/{len(photos)}", end="", flush=True)
        summary[source] = counts
        print(f"\r{source}: {counts['paper']} on paper, {counts['field']} not ({len(photos)} photos)")
    return summary


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--split", type=Path, nargs="+", required=True, help="every source of these splits gets masks")
    parser.add_argument("--cache-short-side", type=int, default=320)
    args = parser.parse_args(argv)
    write_masks(args.split, args.cache_short_side)


if __name__ == "__main__":
    sys.exit(main())
