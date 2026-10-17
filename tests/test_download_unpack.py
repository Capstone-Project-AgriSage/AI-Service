import zipfile
from pathlib import Path

import pytest

from training.download import safe_member_path, unpack


def make_zip(path: Path, members: dict[str, bytes | None]) -> Path:
    with zipfile.ZipFile(path, "w") as zipped:
        for name, data in members.items():
            if data is None:
                zipped.writestr(zipfile.ZipInfo(name), b"")  # a name ending with "/" is a folder entry
            else:
                zipped.writestr(name, data)
    return path


def test_trailing_spaces_and_dots_are_removed_from_every_part():
    assert safe_member_path("Dhan-Shomadhan/Field Background  /Leaf Scaled/a.jpg") == \
        "Dhan-Shomadhan/Field Background/Leaf Scaled/a.jpg"
    assert safe_member_path("data/notes./b.jpg") == "data/notes/b.jpg"
    assert safe_member_path("folder\\sub \\c.jpg") == "folder/sub/c.jpg"
    assert safe_member_path("Field Background  /") == "Field Background"


def test_a_folder_name_with_trailing_spaces_unpacks_on_windows(tmp_path):
    # The Dhan-Shomadhan archive: zipfile.extractall failed on Windows with "The system cannot find the path specified".
    archive = make_zip(tmp_path / "d.zip", {
        "Dhan-Shomadhan/Field Background  /": None,
        "Dhan-Shomadhan/Field Background  /Leaf Scaled/": None,
        "Dhan-Shomadhan/Field Background  /Leaf Scaled/a.jpg": b"photo",
        "Dhan-Shomadhan/White Background/Brown Spot/b.jpg": b"other",
    })
    destination = tmp_path / "out"
    destination.mkdir()

    unpack(archive, destination)

    assert (destination / "Dhan-Shomadhan" / "Field Background" / "Leaf Scaled" / "a.jpg").read_bytes() == b"photo"
    assert (destination / "Dhan-Shomadhan" / "White Background" / "Brown Spot" / "b.jpg").read_bytes() == b"other"


def test_a_path_outside_the_destination_is_refused_and_nothing_is_written(tmp_path):
    archive = make_zip(tmp_path / "evil.zip", {"ok/a.jpg": b"1", "../outside.jpg": b"2"})
    destination = tmp_path / "out"
    destination.mkdir()

    with pytest.raises(SystemExit):
        unpack(archive, destination)

    assert not list(destination.rglob("*.jpg"))
    assert not (tmp_path / "outside.jpg").exists()


def test_two_names_that_become_the_same_path_are_refused(tmp_path):
    archive = make_zip(tmp_path / "twins.zip", {"a /x.jpg": b"1", "a/x.jpg": b"2"})
    destination = tmp_path / "out"
    destination.mkdir()

    with pytest.raises(SystemExit):
        unpack(archive, destination)
