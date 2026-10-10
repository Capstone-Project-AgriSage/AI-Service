import io

import pytest
from PIL import Image

from agrisage_ai.images import InvalidImageError, decode_image, eval_view, resize_short_side
from tests.conftest import photo_bytes


def test_jpeg_png_and_webp_decode_to_rgb():
    for fmt in ("JPEG", "PNG", "WEBP"):
        image = decode_image(photo_bytes(fmt))
        assert image.mode == "RGB"
        assert image.size == (320, 240)


def test_transparent_png_is_put_on_white():
    image = decode_image(photo_bytes("PNG", color=(0, 0, 0, 0), mode="RGBA"))
    assert image.mode == "RGB"
    assert image.getpixel((0, 0)) == (255, 255, 255)


@pytest.mark.parametrize("data", [b"", b"not an image", b"\xff\xd8\xff\xe0broken jpeg"])
def test_garbage_is_refused(data):
    with pytest.raises(InvalidImageError):
        decode_image(data)


def test_other_image_formats_are_refused():
    buffer = io.BytesIO()
    Image.new("RGB", (100, 100)).save(buffer, "BMP")
    with pytest.raises(InvalidImageError, match="JPEG, PNG and WEBP"):
        decode_image(buffer.getvalue())


def test_tiny_images_are_refused():
    with pytest.raises(InvalidImageError, match="at least"):
        decode_image(photo_bytes(size=(40, 300)))


def test_exif_rotation_is_applied():
    image = Image.new("RGB", (300, 200), (10, 10, 10))
    exif = image.getexif()
    exif[0x0112] = 6  # rotate 90° clockwise to display
    buffer = io.BytesIO()
    image.save(buffer, "JPEG", exif=exif)
    assert decode_image(buffer.getvalue()).size == (200, 300)


def test_eval_view_keeps_the_centre_square():
    image = Image.new("RGB", (400, 300))
    assert resize_short_side(image, 150).size == (200, 150)
    assert eval_view(image, 224, 224).size == (224, 224)
