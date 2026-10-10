"""A versioned model artifact: one folder, never overwritten.

    artifacts/<name>-<version>/
        model.pt        weights only (state_dict), loaded with weights_only=True
        manifest.json   everything needed to rebuild and describe the model (maps onto the backend `ai_models` row)
        metrics.json    the evaluation report of the training run
        report.md       the same report for people
"""

import hashlib
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

import torch
from torch import nn

from .models import build_model

FORMAT_VERSION = 1
MODEL_FILE = "model.pt"
MANIFEST_FILE = "manifest.json"
METRICS_FILE = "metrics.json"


@dataclass
class Manifest:
    name: str
    version: str
    architecture: str
    class_labels: list[str]
    input_width: int
    input_height: int
    resize_short_side: int
    temperature: float
    dropout: float = 0.2
    framework: str = "pytorch"
    framework_version: str = field(default_factory=lambda: torch.__version__.split("+")[0])
    created_at: str = ""
    model_sha256: str = ""
    training: dict = field(default_factory=dict)
    format_version: int = FORMAT_VERSION

    @property
    def full_name(self) -> str:
        return f"{self.name}-{self.version}"


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def save(folder: Path, model: nn.Module, manifest: Manifest, metrics: dict | None = None) -> Path:
    if folder.exists() and any(folder.iterdir()):
        raise FileExistsError(f"{folder} already exists; give the model a new version instead of overwriting it")
    folder.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), folder / MODEL_FILE)
    manifest.model_sha256 = sha256_of(folder / MODEL_FILE)
    _write_json(folder / MANIFEST_FILE, asdict(manifest))
    if metrics is not None:
        _write_json(folder / METRICS_FILE, metrics)
    return folder


def load_manifest(folder: Path) -> Manifest:
    data = json.loads((folder / MANIFEST_FILE).read_text(encoding="utf-8"))
    if data.get("format_version") != FORMAT_VERSION:
        raise ValueError(f"{folder}: unsupported artifact format {data.get('format_version')}")
    return Manifest(**data)


def load(folder: Path, device: torch.device) -> tuple[nn.Module, Manifest]:
    """Rebuild the model of an artifact, after checking its weights are the ones the manifest describes."""
    manifest = load_manifest(folder)
    weights = folder / MODEL_FILE
    if manifest.model_sha256 and sha256_of(weights) != manifest.model_sha256:
        raise ValueError(f"{weights} does not match the checksum in its manifest")
    model = build_model(manifest.architecture, len(manifest.class_labels), pretrained=False, dropout=manifest.dropout)
    model.load_state_dict(torch.load(weights, map_location=device, weights_only=True))
    return model.to(device).eval(), manifest


def load_metrics(folder: Path) -> dict | None:
    path = folder / METRICS_FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
