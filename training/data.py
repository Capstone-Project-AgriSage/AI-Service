"""Reading a split file and serving its cached photos to PyTorch."""

import csv
from dataclasses import dataclass
from pathlib import Path

import torch
from PIL import Image
from torch.utils.data import Dataset
from torchvision import transforms

from agrisage_ai.images import eval_view
from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import to_tensor
from training.prepare import cache_dir

NOT_A_CLASS = -1  # target of OUT_OF_SCOPE photos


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


def train_augmentation(input_size: int) -> transforms.Compose:
    """Mild changes only (AI master document §16): strong colour shifts would change the symptoms themselves."""
    return transforms.Compose([
        transforms.RandomResizedCrop(input_size, scale=(0.5, 1.0), ratio=(3 / 4, 4 / 3)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.1, hue=0.0),
    ])


class CachedPhotos(Dataset):
    def __init__(self, records: list[Record], cache_short_side: int, input_size: int, resize_short_side: int,
                 train: bool):
        self.records = records
        self.cache_short_side = cache_short_side
        self.input_size = input_size
        self.resize_short_side = resize_short_side
        self.augment = train_augmentation(input_size) if train else None
        self.index = {code: i for i, code in enumerate(CLASS_CODES)}

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, i: int) -> tuple[torch.Tensor, int]:
        record = self.records[i]
        path = cache_dir(record.source, self.cache_short_side) / f"{record.sha1}.jpg"
        with Image.open(path) as image:
            image = image.convert("RGB")
        view = self.augment(image) if self.augment else eval_view(image, self.input_size, self.resize_short_side)
        return to_tensor(view), self.index.get(record.label, NOT_A_CLASS)

    def targets(self) -> list[int]:
        return [self.index.get(r.label, NOT_A_CLASS) for r in self.records]
