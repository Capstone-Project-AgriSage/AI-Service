"""Reading a split file and serving its cached photos to PyTorch."""

import csv
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import torch
from PIL import Image
from torch.utils.data import Dataset
from torchvision import transforms

from agrisage_ai.images import eval_view
from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import to_tensor
from training.backgrounds import NEUTRAL, PaperMasks, composite, crop_around_leaf, random_background
from training.prepare import cache_dir

NOT_A_CLASS = -1  # target of OUT_OF_SCOPE photos
PAPER_MODES = ("keep", "replace")


@dataclass(frozen=True)
class Record:
    sha1: str
    source: str
    relative_path: str
    label: str
    split: str


def read_split(path: Path) -> list[Record]:
    with open(path, newline="", encoding="utf-8") as stream:
        return [
            Record(row["sha1"], row["source"], row["relative_path"], row["label"], row["split"])
            for row in csv.DictReader(stream)
        ]


AUGMENT_LEVELS = ("mild", "strong")


def train_augmentation(input_size: int, level: str = "mild") -> transforms.Compose:
    """Photo-level changes applied to a PIL image before it becomes a tensor.

    `mild` is the document's baseline (§16). `strong` adds what differs between datasets: wider crops and rotations,
    vertical flips (a leaf has no fixed "up"), larger brightness / contrast / saturation swings, occasional blur and
    greyscale. Hue stays almost fixed: lesion colour is part of the symptom.
    """
    if level == "mild":
        return transforms.Compose([
            transforms.RandomResizedCrop(input_size, scale=(0.5, 1.0), ratio=(3 / 4, 4 / 3)),
            transforms.RandomHorizontalFlip(),
            transforms.RandomRotation(15),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.1, hue=0.0),
        ])
    if level == "strong":
        return transforms.Compose([
            transforms.RandomResizedCrop(input_size, scale=(0.25, 1.0), ratio=(2 / 3, 3 / 2)),
            transforms.RandomHorizontalFlip(),
            transforms.RandomVerticalFlip(),
            transforms.RandomRotation(30),
            transforms.ColorJitter(brightness=0.4, contrast=0.4, saturation=0.3, hue=0.03),
            transforms.RandomApply([transforms.GaussianBlur(kernel_size=5, sigma=(0.1, 1.5))], p=0.2),
            transforms.RandomGrayscale(p=0.05),
        ])
    raise ValueError(f"unknown augmentation level {level!r}; choose one of {', '.join(AUGMENT_LEVELS)}")


def source_balanced_weights(records: list[Record], power: float = 0.5) -> list[float]:
    """Sampling weight per photo: every class gets the same share of an epoch, and within a class a source's share
    grows with the square root of its photo count instead of linearly, so the largest source of a class no longer
    decides what that class "looks like" (BanglaRiceLeaf has 750 Bacterial Leaf Blight photos, Daffodil 76).
    Square root rather than equal shares, so 76 photos are not repeated ten times an epoch."""
    counts = Counter((r.source, r.label) for r in records)
    per_class: dict[str, dict[str, int]] = defaultdict(dict)
    for (source, label), n in counts.items():
        per_class[label][source] = n
    weights = []
    for r in records:
        sources = per_class[r.label]
        source_share = sources[r.source] ** power / sum(n ** power for n in sources.values())
        weights.append(source_share / sources[r.source] / len(per_class))
    return weights


class CachedPhotos(Dataset):
    def __init__(self, records: list[Record], cache_short_side: int, input_size: int, resize_short_side: int,
                 train: bool, augment: str = "mild", paper: str = "keep", masks: PaperMasks | None = None,
                 background_pool: list[Path] | None = None):
        if paper not in PAPER_MODES:
            raise ValueError(f"unknown paper mode {paper!r}; choose one of {', '.join(PAPER_MODES)}")
        self.records = records
        self.cache_short_side = cache_short_side
        self.input_size = input_size
        self.resize_short_side = resize_short_side
        self.train = train
        self.augment = train_augmentation(input_size, augment) if train else None
        # Cut-out on the normalised tensor makes the model look at more of the leaf than one lesion.
        self.erase = transforms.RandomErasing(p=0.25, scale=(0.02, 0.12)) if train and augment == "strong" else None
        self.index = {code: i for i, code in enumerate(CLASS_CODES)}
        self.paper = paper
        self.masks = masks if paper == "replace" else None
        if paper == "replace" and masks is None:
            raise ValueError("paper='replace' needs the stored masks")
        self.background_pool = background_pool or []

    def __len__(self) -> int:
        return len(self.records)

    def remove_paper(self, record: Record, image: Image.Image) -> Image.Image:
        """See training.backgrounds: crop around the leaf, then a random background in training and the neutral
        colour in evaluation. Photos without paper come back unchanged."""
        mask = self.masks.get(record.source, record.sha1)
        if mask is None:
            return image
        image, mask = crop_around_leaf(image, mask)
        background = (random_background(image.size, self.background_pool, random) if self.train
                      else Image.new("RGB", image.size, NEUTRAL))
        return composite(image, mask, background)

    def __getitem__(self, i: int) -> tuple[torch.Tensor, int]:
        record = self.records[i]
        path = cache_dir(record.source, self.cache_short_side) / f"{record.sha1}.jpg"
        with Image.open(path) as image:
            image = image.convert("RGB")
        if self.masks is not None:
            image = self.remove_paper(record, image)
        view = self.augment(image) if self.augment else eval_view(image, self.input_size, self.resize_short_side)
        tensor = to_tensor(view)
        if self.erase is not None:
            tensor = self.erase(tensor)
        return tensor, self.index.get(record.label, NOT_A_CLASS)

    def targets(self) -> list[int]:
        return [self.index.get(r.label, NOT_A_CLASS) for r in self.records]
