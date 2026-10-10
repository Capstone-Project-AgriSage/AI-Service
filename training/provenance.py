"""Where a result came from: the code version and the data split, recorded with every run and exported model."""

import hashlib
import subprocess
import sys
from pathlib import Path


def git_commit() -> str:
    """HEAD commit, with a `-dirty` suffix when the working tree has uncommitted changes. Empty outside git."""
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
        status = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], capture_output=True,
                                text=True, check=True).stdout
        return commit + ("-dirty" if status.strip() else "")
    except (OSError, subprocess.CalledProcessError):
        return ""


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""


def utf8_console() -> None:
    """Reports contain characters (<=, +/-) that a legacy Windows console code page cannot print."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8", errors="replace")
