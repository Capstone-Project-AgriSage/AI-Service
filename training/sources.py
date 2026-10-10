"""Datasets the pipeline knows how to fetch, and how their folder names map onto the five production classes.

Every source records its licence: a dataset without a clear licence is not used.
"""

import re
from dataclasses import dataclass, field

from agrisage_ai.labels import OUT_OF_SCOPE


@dataclass(frozen=True)
class RemoteFile:
    url: str
    filename: str
    sha256: str
    size: int


@dataclass(frozen=True)
class Source:
    key: str
    title: str
    page: str
    licence: str
    citation: str
    files: tuple[RemoteFile, ...]
    # Normalised class-folder name -> production class code, or OUT_OF_SCOPE.
    class_map: dict[str, str] = field(default_factory=dict)


def normalise(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


MENDELEY_RICE_V2 = Source(
    key="mendeley-hx6f852hw4-v2",
    title="Rice Leaf Bacterial and Fungal Disease Dataset (v2)",
    page="https://data.mendeley.com/datasets/hx6f852hw4/2",
    licence="CC BY 4.0",
    citation=(
        "Hasan, M.; Khatun, S.; Raihan, M. A.; et al. (2023). Rice Leaf Bacterial and Fungal Disease Dataset, "
        "Mendeley Data, V2. doi:10.17632/hx6f852hw4.2"
    ),
    files=(
        # Only the original photos. The dataset's own augmented copies are not used: augmenting after the split is
        # the only way to keep copies of one photo out of different splits.
        RemoteFile(
            url="https://data.mendeley.com/public-files/datasets/hx6f852hw4/files/"
            "bb4d2847-1cab-4e56-aa7a-4aa73f6dcdfc/file_downloaded",
            filename="Original Images.zip",
            sha256="eb1e804ae414250d7a333a1c3820c49a520c2f09e2e6a38f280e90f58a4f62fb",
            size=1_664_385_692,
        ),
    ),
    class_map={
        "leafblast": "LEAF_BLAST",
        "bacterialleafblight": "BACTERIAL_LEAF_BLIGHT",
        "brownspot": "BROWN_SPOT",
        "sheathblight": "SHEATH_BLIGHT",
        "healthyriceleaf": "HEALTHY",
        "leafscald": OUT_OF_SCOPE,
        "narrowbrownleafspot": OUT_OF_SCOPE,
        "ricehispa": OUT_OF_SCOPE,
    },
)

SOURCES = {source.key: source for source in (MENDELEY_RICE_V2,)}
