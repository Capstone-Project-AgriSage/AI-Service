import hashlib, io, math, time
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError

from .config import WEIGHTS_DIR, STUB, TORCH_THREADS, load_config


class BadImage(Exception):
    pass


def _softmax(z):
    z = np.asarray(z, dtype=np.float64); z = z - z.max(); e = np.exp(z); return e / e.sum()


class Classifier:
    """N-class classifier (0.2.0: HEALTHY, DRAGONFRUIT_STEM_CANKER, DRAGONFRUIT_ANTHRACNOSE). Softmax over all logits (mean over the ensemble members when weights_files lists several), order = class_labels_backend. No calibration."""

    def __init__(self):
        self.cfg = load_config()
        self.labels = self.cfg["class_labels_backend"]          # [HEALTHY, DRAGONFRUIT_STEM_CANKER, DRAGONFRUIT_ANTHRACNOSE]
        self.version = self.cfg["version"]
        self.name = self.cfg["name"]
        self.size = int(self.cfg["input_width"])
        self.stub = STUB
        self.nets = []
        if self.stub:
            return
        import torch, timm
        torch.set_num_threads(TORCH_THREADS)
        entries = self.cfg.get("weights_files") or [{"file": self.cfg["weights_file"], "sha256": self.cfg["weights_sha256"]}]
        self.nets = []
        for e in entries:
            path = Path(WEIGHTS_DIR) / e["file"]
            if not path.exists():
                raise RuntimeError(f"Weights not found: {path}. Copy the .pt files into the weights folder, or run with STUB=1 for a fake answer.")
            sha = hashlib.sha256(path.read_bytes()).hexdigest()
            if sha != e["sha256"]:
                raise RuntimeError(f"sha256 mismatch for {path.name}: got {sha}, expected {e['sha256']}")
            net = timm.create_model(self.cfg["timm_model"].split(".")[0], pretrained=False, num_classes=len(self.labels))
            net.load_state_dict(torch.load(path, map_location="cpu", weights_only=True))
            self.nets.append(net.eval())
        self.torch = torch
        self.mean = torch.tensor(self.cfg["mean"]).view(1, 3, 1, 1)
        self.std = torch.tensor(self.cfg["std"]).view(1, 3, 1, 1)

    def preprocess(self, data: bytes) -> np.ndarray:
        try:
            im = Image.open(io.BytesIO(data))
            im = ImageOps.exif_transpose(im).convert("RGB")
        except (UnidentifiedImageError, OSError, ValueError) as e:
            raise BadImage("not an image") from e
        im = im.resize((self.size, self.size), Image.BILINEAR)       # same as training: direct resize, no crop
        return np.asarray(im, dtype=np.uint8)

    def predict(self, data: bytes, top_k: int = 2) -> dict:
        t0 = time.perf_counter()
        arr = self.preprocess(data)
        n = len(self.labels)
        if self.stub:
            p = np.full(n, 1.0 / n)
        else:
            torch = self.torch
            x = torch.from_numpy(arr.copy()).permute(2, 0, 1)[None].float() / 255
            with torch.inference_mode():
                xn = (x - self.mean) / self.std
                p = np.mean([_softmax(net(xn)[0].numpy()) for net in self.nets], axis=0)   # ensemble = mean of softmax probabilities
        order = sorted(range(n), key=lambda i: (-p[i], i))
        top = [{"class_label": self.labels[i], "confidence": round(float(p[i]), 6)} for i in order[: max(1, min(top_k, n))]]
        return {
            "predicted_class_label": top[0]["class_label"],
            "confidence": top[0]["confidence"],
            "raw_confidence": top[0]["confidence"],
            "top_predictions": top,
            "model_name": self.name,
            "model_version": self.version,
            "inference_duration_ms": int((time.perf_counter() - t0) * 1000),
            "stub": self.stub,
        }
