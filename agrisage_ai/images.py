"""Reading an uploaded photo safely, and the one preprocessing used both in training evaluation and in the service."""

import io

from PIL import Image, ImageOps, UnidentifiedImageError

# What a phone camera or gallery produces. The format is read from the bytes, never trusted from the file name.
ALLOWED_FORMATS = {"JPEG": "image/jpeg", "PNG": "image/png", "WEBP": "image/webp"}
ALLOWED_CONTENT_TYPES = frozenset(ALLOWED_FORMATS.values())

MIN_SIDE = 64
# A 108 MP phone photo is about 1.1e8 pixels; anything larger is not a photo and could exhaust memory.
MAX_PIXELS = 120_000_000

IMAGENET_MEAN = (0.485, 0.456, 0.406)
IMAGENET_STD = (0.229, 0.224, 0.225)


class InvalidImageError(ValueError):
    """The bytes are not a usable photo. The message is safe to return to the caller."""


def decode_image(data: bytes) -> Image.Image:
    """Decode an uploaded photo into an upright RGB image, or raise InvalidImageError."""
    if not data:
        raise InvalidImageError("The file is empty.")
    try:
        with Image.open(io.BytesIO(data)) as probe:
            image_format = probe.format
            width, height = probe.size
            probe.verify()
    except (UnidentifiedImageError, OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
        raise InvalidImageError("The file is not a readable image.") from error

    if image_format not in ALLOWED_FORMATS:
        raise InvalidImageError("Only JPEG, PNG and WEBP photos are accepted.")
    if width * height > MAX_PIXELS:
        raise InvalidImageError("The image is too large.")
    if min(width, height) < MIN_SIDE:
        raise InvalidImageError(f"The image must be at least {MIN_SIDE} pixels on each side.")

    try:
        # verify() leaves the image unusable, so it is opened again to decode the pixels.
        image = Image.open(io.BytesIO(data))
        image.load()
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        raise InvalidImageError("The file is not a readable image.") from error

    # Phones store portrait photos sideways plus an EXIF rotation flag.
    image = ImageOps.exif_transpose(image)
    if image.mode != "RGB":
        image = _to_rgb(image)
    return image


def _to_rgb(image: Image.Image) -> Image.Image:
    if image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info):
        rgba = image.convert("RGBA")
        background = Image.new("RGB", rgba.size, (255, 255, 255))
        background.paste(rgba, mask=rgba.getchannel("A"))
        return background
    return image.convert("RGB")


def resize_short_side(image: Image.Image, short_side: int) -> Image.Image:
    """Scale so the shorter side is `short_side`, keeping the aspect ratio."""
    width, height = image.size
    scale = short_side / min(width, height)
    size = (max(1, round(width * scale)), max(1, round(height * scale)))
    return image.resize(size, Image.Resampling.BILINEAR, reducing_gap=3.0)


def center_crop(image: Image.Image, size: int) -> Image.Image:
    width, height = image.size
    left = max(0, (width - size) // 2)
    top = max(0, (height - size) // 2)
    return image.crop((left, top, left + size, top + size))


def eval_view(image: Image.Image, input_size: int, short_side: int) -> Image.Image:
    """What the model sees at evaluation and inference time: shorter side scaled, then the centre square."""
    return center_crop(resize_short_side(image, short_side), input_size)
