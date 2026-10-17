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
    # "" = not known yet: training.download prints the digest of the first download so it can be written here.
    sha256: str
    size: int
    # "kaggle" = the URL needs the Kaggle credentials of the person running the download.
    auth: str = ""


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
    # "internal": split into train / val / test and trained on. "external": never trained on; every photo is a test
    # photo of a different camera, place and season, used to see how far the model and its policy generalise.
    role: str = "internal"
    # Folders whose normalised name starts with one of these hold the dataset's own augmented copies and are skipped:
    # augmenting after the split is the only way to keep copies of one photo out of different splits.
    skip_folder_prefixes: tuple[str, ...] = ()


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

# Smartphone photos taken in paddy fields, labels checked by agricultural experts. No Leaf Blast, no Sheath Blight.
MENDELEY_RICELEAFBD_SYLHET = Source(
    key="mendeley-kx9rx8p2mz-v1",
    title="RiceLeafBD: A Real-Field Image Dataset for Rice Leaf Disease Detection and Classification in Bangladesh",
    page="https://data.mendeley.com/datasets/kx9rx8p2mz/1",
    licence="CC BY 4.0",
    citation="Daffodil International University and Leading University (2025). RiceLeafBD (Sylhet, Dhaka), "
             "Mendeley Data, V1. doi:10.17632/kx9rx8p2mz.1",
    files=(
        RemoteFile(
            url="https://data.mendeley.com/public-files/datasets/kx9rx8p2mz/files/"
            "fdab2bd9-ed8b-4156-8d96-0b5d8f18f4ed/file_downloaded",
            filename="Original Images.zip",
            sha256="3280cc176c2ee9f6ee4386e5728623fc7e8f9204b31c50f4ebb303edc52d9c83",
            size=497_906_237,
        ),
    ),
    class_map={
        "bacterialleafblight": "BACTERIAL_LEAF_BLIGHT",
        "brownspot": "BROWN_SPOT",
        "healthyleaf": "HEALTHY",
        "tungrovirus": OUT_OF_SCOPE,
    },
    role="external",
)

# Smartphone photos from Dhaka district, October-November 2024. No Bacterial Leaf Blight, no Brown Spot.
MENDELEY_RICELEAFBD_DHAKA = Source(
    key="mendeley-sjkptpgv79-v1",
    title="RiceLeafBD: A Field-Collected Rice Leaf Disease Dataset from Bangladesh (Dhaka)",
    page="https://data.mendeley.com/datasets/sjkptpgv79/1",
    licence="CC BY 4.0",
    citation="Daffodil International University (2025). RiceLeafBD (Savar, Dhaka), Mendeley Data, V1. "
             "doi:10.17632/sjkptpgv79.1",
    files=(
        RemoteFile(
            url="https://data.mendeley.com/public-files/datasets/sjkptpgv79/files/"
            "4f00535b-3d8e-47a0-b9ec-ad5ed263e6ab/file_downloaded",
            filename="RiceLeafBD.rar",
            sha256="ea5da4b300af32998d4d2c396f5033b3d82843f5e9629a15bfc1131f744c9d2b",
            size=21_642_468,
        ),
    ),
    class_map={
        "blast": "LEAF_BLAST",
        "sheathblight": "SHEATH_BLIGHT",
        "normalleaf": "HEALTHY",
        "narrowbrownspot": OUT_OF_SCOPE,
        "tungro": OUT_OF_SCOPE,
    },
    role="external",
)

# Odisha, India (Sambalpur University). Bacterial blight, Blast, Brown spot, Tungro: no Healthy and no Sheath Blight.
MENDELEY_SETHY_V2 = Source(
    key="mendeley-fwcj7stb8r-v2",
    title="Rice Leaf Disease Image Samples (Sambalpur University, India)",
    page="https://data.mendeley.com/datasets/fwcj7stb8r/2",
    licence="CC BY 4.0",
    citation="Sethy, P. K. (2024). Rice Leaf Disease Image Samples, Mendeley Data, V2. doi:10.17632/fwcj7stb8r.2",
    files=(
        RemoteFile(
            url="https://data.mendeley.com/public-files/datasets/fwcj7stb8r/files/"
            "fd8717c4-0d65-4c80-a76c-3b61cb68e80d/file_downloaded",
            filename="Rice Leaf Disease Images.7z",
            sha256="b2d5fbef5a8ef6adefa04a83be7ee5150091f412d40162ecdf9fd2b1b5e24aaf",
            size=179_355_409,
        ),
    ),
    class_map={
        "bacterialblight": "BACTERIAL_LEAF_BLIGHT",
        "blast": "LEAF_BLAST",
        "brownspot": "BROWN_SPOT",
        "tungro": OUT_OF_SCOPE,
    },
    role="external",
)

# Daffodil International University, Bangladesh. Only the raw photos are used (the dataset also ships augmented copies).
MENDELEY_DAFFODIL_V1 = Source(
    key="mendeley-g7tcwvshff-v1",
    title="Rice Leaf and Crop Disease Detection Dataset (Daffodil International University)",
    page="https://data.mendeley.com/datasets/g7tcwvshff/1",
    licence="CC BY 4.0",
    citation="Labib, R.; Mim, S.; Mojumdar, M. U. (2024). Rice Leaf and Crop Disease Detection Dataset, Mendeley "
             "Data, V1. doi:10.17632/g7tcwvshff.1",
    files=(
        RemoteFile(
            url="https://data.mendeley.com/public-files/datasets/g7tcwvshff/files/"
            "dd1289cd-339b-4f81-9dcd-f82d3a4fe0e5/file_downloaded",
            filename="Rice Leaf and Crop Disease Detection Dataset.zip",
            sha256="e4cc1f4bd98609167a1929d05bd4cc69ad5e80ea5b70dbcc47e97e77883678c5",
            size=976_965_280,
        ),
    ),
    class_map={
        "bacterialleafblight": "BACTERIAL_LEAF_BLIGHT",
        "riceblast": "LEAF_BLAST",
        "healthyleaf": "HEALTHY",
        "tungro": OUT_OF_SCOPE,
        # The folder "Rice" (whole plants, no leaf label) is left unmapped on purpose and so excluded.
    },
    role="external",
    skip_folder_prefixes=("aug",),
)

# One day in one field (March 2023), phone photos, labelled Rice Blast, no other class. These are WHOLE-PLANT views
# (tufts standing in water, no lesion legible at 224 px), not leaf close-ups: the five-class head was never shown that
# kind of photo, so what it says about them is a statement about the camera distance a farmer might use, not a Leaf
# Blast recall. The archive holds every photo twice (the dataset's root folder and "New folder"); near-copy grouping
# collapses them.
MENDELEY_BLAST_V2 = Source(
    key="mendeley-z4hx2v3ywc-v2",
    title="Rice Leaf Disease Dataset (Rice Blast, phone photos in a field)",
    page="https://data.mendeley.com/datasets/z4hx2v3ywc/2",
    licence="CC BY 4.0",
    citation="Chaudhari, D. (2024). Rice Leaf Disease Dataset, Mendeley Data, V2. doi:10.17632/z4hx2v3ywc.2",
    files=(
        RemoteFile(
            url="https://data.mendeley.com/public-api/zip/z4hx2v3ywc/download/2",
            filename="Rice Leaf Disease Dataset.zip",
            sha256="6e4d96d0d7d1aa052473753163cd3904584c5716cb909700044d9c8a20921978",
            size=1_967_473_636,
        ),
    ),
    class_map={"riceleafdiseasedataset": "LEAF_BLAST"},
    role="external",
)

# Not registered: Mendeley dwtn3c6w6p (Bacterial Blight / Brown Spot / Leaf Smut, 300x300) is the same photographs as
# fwcj7stb8r above (4,680 of its 4,684 photos have a near-copy there), so it is not a second source.

# Mekong Delta, Vietnam (FPT University Can Tho; labels checked by the Cuu Long Delta Rice Research Institute). Ten PEST
# classes, no disease and no healthy leaf: every photo is out of scope for the five-class head. It is the only
# Vietnamese field material available without asking anyone, so it answers one question: what does the model say, and
# how often does the policy accept it, when a Vietnamese farmer photographs a pest instead of a diseased leaf.
ZENODO_VN_PEST = Source(
    key="zenodo-8418217-v1",
    title="Rice Pest Dataset (FPT University Can Tho, Vietnam)",
    page="https://zenodo.org/records/8418217",
    licence="CC BY 4.0",
    citation="Quach, L.-D.; Nguyen Quoc, K.; Nguyen Quynh, A.; Le Thi Thu, L. (2023). Rice Pest Dataset Supports The "
             "Construction of Smart Farming Systems. Zenodo. doi:10.5281/zenodo.8418217 (Data in Brief 2024, "
             "doi:10.1016/j.dib.2024.110046)",
    files=(
        RemoteFile(
            url="https://zenodo.org/api/records/8418217/files/Rice%20Pest%20Dataset.zip/content",
            filename="Rice Pest Dataset.zip",
            sha256="5d65822ab5f4e34f8021696eab99daaeb18f53223dae812546736403c8d55008",
            size=69_604_269,
        ),
    ),
    class_map={
        "asiaticriceborer": OUT_OF_SCOPE,
        "brownplanthopper": OUT_OF_SCOPE,
        "paddystemmaggot": OUT_OF_SCOPE,
        "ricegallmidge": OUT_OF_SCOPE,
        "riceleafcaterpillar": OUT_OF_SCOPE,
        "riceleafroller": OUT_OF_SCOPE,
        "riceleafhopper": OUT_OF_SCOPE,
        "ricewaterweevil": OUT_OF_SCOPE,
        "smallbrownplanthopper": OUT_OF_SCOPE,
        "yellowriceborer": OUT_OF_SCOPE,
    },
    role="external",
)

# Bangladesh Rice Research Institute (BRRI) experimental fields, Gazipur: phone photos (iPhone 11 / 11 Pro Max, rear
# camera, 30-60 cm from the leaf, natural light), published as 640x480. Public domain (CC0). One RAR per class; no Brown
# Spot. Bacterial Leaf Streak is a disease outside the five classes.
DATAVERSE_BANGLARICELEAF_V2 = Source(
    key="dataverse-banglariceleaf-v2",
    title="BanglaRiceLeaf: A Benchmark Dataset for Automated Rice Leaf Disease Detection and Health Classification",
    page="https://doi.org/10.7910/DVN/XAOBYW",
    licence="CC0 1.0",
    citation="Mahi, A. B. S.; Datta, A.; Chowdhury, S. U.; Mowla, T. J.; Helaly, T.; Ansari, T. H.; Begum, N. (2026). "
             "BanglaRiceLeaf, Harvard Dataverse, V2. doi:10.7910/DVN/XAOBYW",
    files=(
        RemoteFile(url="https://dataverse.harvard.edu/api/access/datafile/13461685",
                   filename="Bacterial Leaf Blight (BLB).rar",
                   sha256="89990e0c832cbbe1c3e8418e0d116c196d85b0cc69560699240208537ff054f7", size=97_259_195),
        RemoteFile(url="https://dataverse.harvard.edu/api/access/datafile/13461686",
                   filename="Bacterial Leaf Streak (BLS).rar",
                   sha256="b657131cfdb9721c4e176e41d33fc3cbbf4e3389e5f44ae80115d536811eae04", size=126_681_600),
        RemoteFile(url="https://dataverse.harvard.edu/api/access/datafile/13461687",
                   filename="Healthy Leaf.rar",
                   sha256="67d80e473c4a1832c86c2572e3771be479220365c0ef61383c8e4bb9836a2062", size=51_808_843),
        RemoteFile(url="https://dataverse.harvard.edu/api/access/datafile/13461688",
                   filename="Leaf Blast.rar",
                   sha256="695c50bbeec36d0e721b9f96f6541aefb0aba9a6e3cc25299243361e541e5f26", size=166_104_920),
        RemoteFile(url="https://dataverse.harvard.edu/api/access/datafile/13461689",
                   filename="Sheath Blight.rar",
                   sha256="fc4add96fd0017b0a817925fc4422297cc1c46944b6192478d42fdb4ce3f1669", size=52_508_129),
    ),
    class_map={
        "bacterialleafblightblb": "BACTERIAL_LEAF_BLIGHT",
        "leafblast": "LEAF_BLAST",
        "sheathblight": "SHEATH_BLIGHT",
        "healthyleaf": "HEALTHY",
        "bacterialleafstreakbls": OUT_OF_SCOPE,
    },
    role="external",
)

# Dhaka, Bangladesh (Daffodil International University, 2021): phone photos (Vivo Y15) of local rice, in the field and on
# a white background, at different times and weather. Brown Spot and Sheath Blight are the classes most sources lack.
MENDELEY_DHAN_SHOMADHAN_V1 = Source(
    key="mendeley-znsxdctwtt-v1",
    title="Dhan-Shomadhan: A Dataset of Rice Leaf Disease Classification for Bangladeshi Local Rice",
    page="https://data.mendeley.com/datasets/znsxdctwtt/1",
    licence="CC BY 4.0",
    citation="Hossain, M. F.; Abujar, S.; Noori, S. R. H.; Hossain, S. A. (2021). Dhan-Shomadhan, Mendeley Data, V1. "
             "doi:10.17632/znsxdctwtt.1 (arXiv:2309.07515)",
    files=(
        RemoteFile(url="https://data.mendeley.com/public-api/zip/znsxdctwtt/download/1",
                   filename="Dhan-Shomadhan.zip",
                   sha256="f8e43ba726d07d131c71ede227f41808add1ecdfe191b16ea1b0de733b4c47c7", size=1_960_579_997),
    ),
    # The archive spells some folders wrongly ("Browon Spot", "Shath Blight", "Rice Turgro"): both spellings are mapped.
    # A field-background and a white-background folder hold the same five classes.
    class_map={
        "brownspot": "BROWN_SPOT",
        "browonspot": "BROWN_SPOT",
        "riceblast": "LEAF_BLAST",
        "sheathblight": "SHEATH_BLIGHT",
        "shathblight": "SHEATH_BLIGHT",
        "leafscaled": OUT_OF_SCOPE,
        "ricetungro": OUT_OF_SCOPE,
        "riceturgro": OUT_OF_SCOPE,
    },
    role="external",
)

# Tamil Nadu, India. 10 classes in the competition's training images (no Sheath Blight). Needs the Kaggle credentials of
# the person downloading and the competition rules accepted once in the browser; see training.download.
KAGGLE_PADDY = Source(
    key="kaggle-paddy-doctor",
    title="Paddy Doctor: Paddy Disease Classification (Kaggle competition training images, India)",
    page="https://www.kaggle.com/competitions/paddy-disease-classification",
    licence="NOT CONFIRMED: governed by the Kaggle competition rules; used for research here, never redistributed",
    citation="Petchiammal, A.; Briskline Kiruba, S.; Murugan, D.; Arjunan, P. (2023). Paddy Doctor: A Visual Image "
             "Dataset for Automated Paddy Disease Classification and Benchmarking. CODS-COMAD 2023. arXiv:2205.11108",
    files=(
        RemoteFile(
            url="https://www.kaggle.com/api/v1/competitions/data/download-all/paddy-disease-classification",
            filename="paddy-disease-classification.zip",
            sha256="",
            size=0,
            auth="kaggle",
        ),
    ),
    class_map={
        "bacterialleafblight": "BACTERIAL_LEAF_BLIGHT",
        "blast": "LEAF_BLAST",
        "brownspot": "BROWN_SPOT",
        "normal": "HEALTHY",
        "bacterialleafstreak": OUT_OF_SCOPE,
        "bacterialpanicleblight": OUT_OF_SCOPE,
        "deadheart": OUT_OF_SCOPE,
        "downymildew": OUT_OF_SCOPE,
        "hispa": OUT_OF_SCOPE,
        "tungro": OUT_OF_SCOPE,
    },
    role="external",
)

# Photos the team collects in Vietnamese paddies. Not downloadable and not redistributed: they are placed by hand in
# data/raw/vn-field-v1/extracted/<CLASS_CODE>/ (see docs/VN_TEST_SET.md). Test only: never trained on, never tuned on.
VN_FIELD_V1 = Source(
    key="vn-field-v1",
    title="AgriSage Vietnamese field photos, version 1",
    page="docs/VN_TEST_SET.md",
    licence="Collected by the team with the farmers' permission; kept private, not redistributed",
    citation="AgriSage team (2026). Rice leaf photos from Vietnamese paddy fields, labelled by agricultural staff.",
    files=(),
    class_map={
        "leafblast": "LEAF_BLAST",
        "bacterialleafblight": "BACTERIAL_LEAF_BLIGHT",
        "brownspot": "BROWN_SPOT",
        "sheathblight": "SHEATH_BLIGHT",
        "healthy": "HEALTHY",
        "outofscope": OUT_OF_SCOPE,
    },
    role="external",
)

SOURCES = {
    source.key: source
    for source in (MENDELEY_RICE_V2, MENDELEY_RICELEAFBD_SYLHET, MENDELEY_RICELEAFBD_DHAKA, MENDELEY_SETHY_V2,
                   MENDELEY_DAFFODIL_V1, MENDELEY_BLAST_V2, DATAVERSE_BANGLARICELEAF_V2, MENDELEY_DHAN_SHOMADHAN_V1,
                   KAGGLE_PADDY, ZENODO_VN_PEST, VN_FIELD_V1)
}
