import base64
import json

import pytest

from training.download import kaggle_auth_header
from training.sources import KAGGLE_PADDY, RemoteFile


def test_a_new_style_token_in_the_environment_is_a_bearer_token(tmp_path):
    assert kaggle_auth_header(tmp_path, {"KAGGLE_API_TOKEN": " abc123 "}) == "Bearer abc123"


def test_a_token_file_is_read_when_the_environment_has_none(tmp_path):
    (tmp_path / ".kaggle").mkdir()
    (tmp_path / ".kaggle" / "access_token").write_text("tok-from-file\n", encoding="utf-8")
    assert kaggle_auth_header(tmp_path, {}) == "Bearer tok-from-file"


def test_legacy_kaggle_json_is_basic_auth(tmp_path):
    (tmp_path / ".kaggle").mkdir()
    (tmp_path / ".kaggle" / "kaggle.json").write_text(json.dumps({"username": "ann", "key": "k3y"}), encoding="utf-8")
    header = kaggle_auth_header(tmp_path, {})
    assert header == "Basic " + base64.b64encode(b"ann:k3y").decode()


def test_username_and_key_in_the_environment_are_basic_auth(tmp_path):
    header = kaggle_auth_header(tmp_path, {"KAGGLE_USERNAME": "ann", "KAGGLE_KEY": "k3y"})
    assert header == "Basic " + base64.b64encode(b"ann:k3y").decode()


def test_without_credentials_the_message_says_what_to_do(tmp_path):
    with pytest.raises(SystemExit) as stop:
        kaggle_auth_header(tmp_path, {})
    assert "kaggle.com/settings" in str(stop.value)


def test_the_paddy_source_needs_kaggle_credentials_and_maps_four_of_our_classes():
    assert KAGGLE_PADDY.files[0].auth == "kaggle"
    assert KAGGLE_PADDY.role == "external"
    mapped = {v for v in KAGGLE_PADDY.class_map.values() if v != "OUT_OF_SCOPE"}
    assert mapped == {"LEAF_BLAST", "BACTERIAL_LEAF_BLIGHT", "BROWN_SPOT", "HEALTHY"}


def test_a_remote_file_without_a_known_digest_is_allowed():
    assert RemoteFile(url="u", filename="f", sha256="", size=0).auth == ""
