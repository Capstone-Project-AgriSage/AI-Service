import json, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = Path(os.getenv("MODEL_CONFIG", ROOT / "model_config.json"))
WEIGHTS_DIR = Path(os.getenv("WEIGHTS_DIR", ROOT / "weights"))
API_KEY = os.getenv("API_KEY", "")                       # header X-Api-Key; empty = auth off (local only)
MAX_BYTES = int(os.getenv("MAX_IMAGE_BYTES", 5 * 1024 * 1024))
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
STUB = os.getenv("STUB", "0") == "1"                     # 1 = no weights, returns a fixed fake answer, stub=true
TORCH_THREADS = int(os.getenv("TORCH_THREADS", "2"))
LABELS_BACKEND = None


def load_config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
