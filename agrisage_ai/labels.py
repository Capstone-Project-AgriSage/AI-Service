"""The five production classes.

The codes are the `diseases.code` values the backend seeds (DiseaseSeeder), so the backend maps a prediction to a
disease row without any translation table. The tuple order is the model's output order: changing it after a model is
trained breaks that model, which is why every exported artifact stores its own `class_labels`.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class RiceClass:
    code: str
    name_en: str
    name_vi: str


CLASSES: tuple[RiceClass, ...] = (
    RiceClass("LEAF_BLAST", "Leaf Blast", "Đạo ôn"),
    RiceClass("BACTERIAL_LEAF_BLIGHT", "Bacterial Leaf Blight", "Bạc lá"),
    RiceClass("BROWN_SPOT", "Brown Spot", "Đốm nâu"),
    RiceClass("SHEATH_BLIGHT", "Sheath Blight", "Khô vằn"),
    RiceClass("HEALTHY", "Healthy", "Lá khỏe"),
)

CLASS_CODES: tuple[str, ...] = tuple(c.code for c in CLASSES)

# Marks images of rice problems outside the five classes. They are never trained on; they test whether the
# reject policy refuses what the model was not taught.
OUT_OF_SCOPE = "OUT_OF_SCOPE"
