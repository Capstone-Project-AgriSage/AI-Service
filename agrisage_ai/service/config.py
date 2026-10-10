"""Service settings, read from environment variables (a `.env` file is not read; set them in the shell or the host)."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    # Folder of an exported artifact (artifacts/<name>-<version>). Required unless `stub` is on.
    artifact_dir: Path | None = None
    # Answers with made-up probabilities so the backend and apps can be built before a model exists.
    # Off unless asked for, so a misconfigured server cannot serve fake diagnoses silently.
    stub: bool = False
    # When set, /v1/* requires the header X-Api-Key with this value (the backend holds it as a secret).
    api_key: str | None = None
    max_upload_bytes: int = 10 * 1024 * 1024
    max_top_k: int = 5
    device: str = "cpu"

    @classmethod
    def from_env(cls) -> "Settings":
        artifact = os.environ.get("AI_ARTIFACT_DIR", "").strip()
        return cls(
            artifact_dir=Path(artifact) if artifact else None,
            stub=os.environ.get("AI_STUB", "").strip().lower() in ("1", "true", "yes"),
            api_key=os.environ.get("AI_API_KEY", "").strip() or None,
            max_upload_bytes=int(os.environ.get("AI_MAX_UPLOAD_BYTES", 10 * 1024 * 1024)),
            max_top_k=int(os.environ.get("AI_MAX_TOP_K", 5)),
            device=os.environ.get("AI_DEVICE", "cpu").strip() or "cpu",
        )
