import io
import sys
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def photo_bytes(fmt: str = "JPEG", size: tuple[int, int] = (320, 240), color=(60, 140, 60), mode: str = "RGB") -> bytes:
    image = Image.new(mode, size, color)
    # A little structure so different photos differ.
    for x in range(0, size[0], 16):
        image.putpixel((x, size[1] // 2), (200, 120, 40) if mode == "RGB" else (200, 120, 40, 255))
    buffer = io.BytesIO()
    image.save(buffer, fmt)
    return buffer.getvalue()


@pytest.fixture
def jpeg() -> bytes:
    return photo_bytes()
