"""What produces the probabilities: the trained model, or a clearly flagged stub."""

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

import numpy as np
from PIL import Image

from .. import artifact
from ..calibration import softmax
from ..images import eval_view
from ..labels import CLASS_CODES
from .schemas import ModelInfo


@dataclass(frozen=True)
class Prediction:
    probabilities: np.ndarray  # calibrated, in `info.class_labels` order
    raw_probabilities: np.ndarray  # temperature 1


class Predictor(Protocol):
    info: ModelInfo

    def predict(self, image: Image.Image) -> Prediction: ...


class TorchPredictor:
    """Runs an exported artifact."""

    def __init__(self, folder: Path, device: str = "cpu"):
        import torch

        from ..models import pick_device, to_tensor

        self._torch = torch
        self._to_tensor = to_tensor
        self._device = pick_device(device)
        self._model, self._manifest = artifact.load(folder, self._device)
        m = self._manifest
        self.info = ModelInfo(
            name=m.name,
            version=m.version,
            architecture=m.architecture,
            framework=m.framework,
            framework_version=m.framework_version,
            class_labels=list(m.class_labels),
            input_width=m.input_width,
            input_height=m.input_height,
            temperature=m.temperature,
            stub=False,
            created_at=m.created_at,
            model_sha256=m.model_sha256,
            metrics=artifact.load_metrics(folder),
        )

    def predict(self, image: Image.Image) -> Prediction:
        m = self._manifest
        view = eval_view(image, m.input_width, m.resize_short_side)
        batch = self._to_tensor(view).unsqueeze(0).to(self._device)
        with self._torch.inference_mode():
            logits = self._model(batch).float().cpu().numpy()[0]
        return Prediction(softmax(logits, m.temperature), softmax(logits))


class StubPredictor:
    """Made-up but repeatable probabilities: the same photo always gets the same answer.

    Only for building the backend and the apps before a model exists; every response says `stub: true`.
    """

    def __init__(self):
        self.info = ModelInfo(
            name="agrisage-rice-classifier",
            version="stub",
            architecture="stub",
            framework="none",
            framework_version="",
            class_labels=list(CLASS_CODES),
            input_width=224,
            input_height=224,
            temperature=1.0,
            stub=True,
        )

    def predict(self, image: Image.Image) -> Prediction:
        thumbnail = image.resize((32, 32))
        seed = int.from_bytes(hashlib.sha256(thumbnail.tobytes()).digest()[:8], "big")
        logits = np.random.default_rng(seed).normal(0.0, 2.0, len(CLASS_CODES))
        probabilities = softmax(logits)
        return Prediction(probabilities, probabilities)
