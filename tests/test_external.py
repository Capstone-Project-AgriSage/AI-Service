import numpy as np

from agrisage_ai.labels import CLASS_CODES, OUT_OF_SCOPE
from training.external import frozen_policies, near_duplicates
from training.prepare import Photo, assign_eval_only
from training.sources import SOURCES, normalise


def test_near_duplicates_counts_external_photos_close_to_a_source_photo():
    internal = np.array([0b0, 0xFFFF_FFFF_FFFF_FFFF], dtype=np.uint64)
    external = np.array([
        0b0,                      # identical to a source photo
        0b111,                    # 3 bits away
        0xFFFF_FFFF_0000_0000,    # 32 bits from both
    ], dtype=np.uint64)
    assert near_duplicates(external, internal) == 2
    assert near_duplicates(np.array([], dtype=np.uint64), internal) == 0


def test_external_sources_keep_every_in_scope_photo_and_flag_the_rest():
    photos = [
        Photo("a/1.jpg", "Brown Spot", "BROWN_SPOT", sha1="1", group=0),
        Photo("a/2.jpg", "Tungro", OUT_OF_SCOPE, sha1="2", group=1),
        Photo("a/3.jpg", "Brown Spot", "BROWN_SPOT", sha1="3", group=2),
        Photo("b/3.jpg", "Healthy", "HEALTHY", sha1="3", group=2),  # the same photo filed under two classes
    ]
    conflicts = assign_eval_only(photos)
    assert [p.split for p in photos] == ["external", "ood", "excluded", "excluded"]
    assert conflicts == [2]


def test_every_source_maps_folders_onto_known_codes():
    allowed = set(CLASS_CODES) | {OUT_OF_SCOPE}
    for source in SOURCES.values():
        assert source.licence, f"{source.key} has no licence recorded"
        assert set(source.class_map.values()) <= allowed
        assert source.role in ("internal", "external")
        for file in source.files:
            # A download that needs someone's own credentials (Kaggle) cannot have its digest recorded by a person who
            # never downloaded it; everything else is pinned by digest and size.
            assert file.auth == "kaggle" or (file.sha256 and file.size > 0), f"{file.filename} is not pinned"
    assert SOURCES["mendeley-hx6f852hw4-v2"].role == "internal"
    external = [s for s in SOURCES.values() if s.role == "external"]
    assert len(external) >= 2
    # Between them the external sets cover all five classes, so the five-class head can be judged on each.
    covered = {code for s in external for code in s.class_map.values()} & set(CLASS_CODES)
    assert covered == set(CLASS_CODES)


def test_folder_names_are_matched_without_case_spaces_or_underscores():
    assert normalise("Narrow_Brown_Spot") == normalise("Narrow Brown Spot") == "narrowbrownspot"
    assert normalise("Healthy Rice Leaf") == "healthyriceleaf"


def test_frozen_policies_come_from_the_runs_own_metrics():
    metrics = {"matched_coverage": [
        {"target_coverage": 0.8,
         "b1_confidence": {"min_confidence": 0.7, "min_margin": 0.0, "test": {"coverage": 0.83, "risk": 0.04},
                           "ood_accepted_rate": 0.4},
         "b2_confidence_margin": {"min_confidence": 0.71, "min_margin": 0.45, "test": {"coverage": 0.83, "risk": 0.04}}},
        {"target_coverage": 0.5, "b1_confidence": {"min_confidence": 0.95, "min_margin": 0.0}},
    ]}
    rows = frozen_policies(metrics)
    assert [(r["policy"], r["target_coverage"]) for r in rows] == [("B1", 0.8), ("B2", 0.8), ("B1", 0.5)]
    assert rows[0]["source_ood"] == 0.4 and rows[1]["source_ood"] is None
    assert rows[1]["min_margin"] == 0.45
