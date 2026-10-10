"""Backbones for transfer learning, with a new classification head that outputs logits.

Logits, not softmax, so the temperature learned after training can be applied: p = softmax(logits / T).
"""

import time

import numpy as np
import torch
import torchvision
from PIL import Image
from torch import nn

from .images import IMAGENET_MEAN, IMAGENET_STD

# Candidates from the experiment plan (AI master document §18-20); EfficientNet-B0 as an extra comparison.
ARCHITECTURES = ("mobilenet_v2", "mobilenet_v3_small", "mobilenet_v3_large", "efficientnet_b0", "resnet50",
                 "convnext_tiny")

# The name of the module that holds the classification head in each torchvision model.
_HEAD = {
    "mobilenet_v2": "classifier",
    "mobilenet_v3_small": "classifier",
    "mobilenet_v3_large": "classifier",
    "efficientnet_b0": "classifier",
    "resnet50": "fc",
    "convnext_tiny": "classifier",
}


def _load_backbone(architecture: str, pretrained: bool, attempts: int = 4) -> nn.Module:
    """The torchvision model, with ImageNet weights downloaded once and cached.

    The download endpoint resets connections now and then; retrying avoids losing a whole batch of experiments to it.
    """
    if not pretrained:
        return torchvision.models.get_model(architecture, weights=None)
    for attempt in range(1, attempts + 1):
        try:
            return torchvision.models.get_model(architecture, weights="DEFAULT")
        except OSError:  # ConnectionResetError, URLError and friends are OSErrors
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)
    raise AssertionError("unreachable")


def build_model(architecture: str, num_classes: int, pretrained: bool, dropout: float = 0.2) -> nn.Module:
    """A torchvision backbone (ImageNet weights when `pretrained`) whose last layer predicts `num_classes` logits."""
    if architecture not in ARCHITECTURES:
        raise ValueError(f"unknown architecture {architecture!r}; choose one of {', '.join(ARCHITECTURES)}")
    model = _load_backbone(architecture, pretrained)

    if architecture == "resnet50":
        model.fc = nn.Sequential(nn.Dropout(dropout), nn.Linear(model.fc.in_features, num_classes))
    else:
        classifier: nn.Sequential = model.classifier
        last = classifier[-1]
        classifier[-1] = nn.Linear(last.in_features, num_classes)
        for layer in classifier:
            if isinstance(layer, nn.Dropout):
                layer.p = dropout
    return model


def head_parameters(model: nn.Module, architecture: str) -> list[nn.Parameter]:
    return list(getattr(model, _HEAD[architecture]).parameters())


def set_backbone_trainable(model: nn.Module, architecture: str, trainable: bool) -> None:
    """Freeze or unfreeze everything except the head."""
    head = {id(p) for p in head_parameters(model, architecture)}
    for parameter in model.parameters():
        if id(parameter) not in head:
            parameter.requires_grad = trainable


def to_tensor(image: Image.Image) -> torch.Tensor:
    """An RGB image as a normalised CHW float tensor."""
    array = np.asarray(image, dtype=np.float32) / 255.0
    array = (array - np.asarray(IMAGENET_MEAN, dtype=np.float32)) / np.asarray(IMAGENET_STD, dtype=np.float32)
    return torch.from_numpy(np.ascontiguousarray(array.transpose(2, 0, 1)))


def pick_device(preference: str = "auto") -> torch.device:
    if preference == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(preference)
