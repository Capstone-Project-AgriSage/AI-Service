"""Download a known dataset, check its checksum and unpack it under data/raw/<key>/.

    python -m training.download --source mendeley-hx6f852hw4-v2
"""

import argparse
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

from agrisage_ai.artifact import sha256_of
from training.sources import SOURCES, RemoteFile, Source

DATA_ROOT = Path("data/raw")


def source_dir(source: Source) -> Path:
    return DATA_ROOT / source.key


def extracted_dir(source: Source) -> Path:
    return source_dir(source) / "extracted"


def fetch(file: RemoteFile, folder: Path) -> Path:
    target = folder / file.filename
    if target.exists() and target.stat().st_size == file.size:
        print(f"{file.filename}: already downloaded")
    else:
        partial = target.with_suffix(target.suffix + ".part")
        print(f"{file.filename}: downloading {file.size / 1e9:.2f} GB")
        request = urllib.request.Request(file.url, headers={"User-Agent": "agrisage-ai-training"})
        with urllib.request.urlopen(request) as response, open(partial, "wb") as out:
            done = 0
            while chunk := response.read(1 << 20):
                out.write(chunk)
                done += len(chunk)
                print(f"\r  {done / 1e6:,.0f} / {file.size / 1e6:,.0f} MB", end="", flush=True)
        print()
        partial.replace(target)

    print(f"{file.filename}: checking sha256")
    actual = sha256_of(target)
    if actual != file.sha256:
        raise SystemExit(f"{file.filename}: checksum {actual} does not match {file.sha256}; delete it and retry")
    return target


def unpack(archive: Path, destination: Path) -> None:
    with zipfile.ZipFile(archive) as zipped:
        for member in zipped.infolist():
            # Refuse paths that would land outside the destination ("zip slip").
            resolved = (destination / member.filename).resolve()
            if not resolved.is_relative_to(destination.resolve()):
                raise SystemExit(f"{archive.name}: unsafe path {member.filename!r}")
        zipped.extractall(destination)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", choices=sorted(SOURCES), required=True)
    args = parser.parse_args(argv)

    source = SOURCES[args.source]
    folder = source_dir(source)
    folder.mkdir(parents=True, exist_ok=True)
    print(f"{source.title}\n  {source.page}\n  licence: {source.licence}")

    archives = [fetch(file, folder) for file in source.files]
    destination = extracted_dir(source)
    if destination.exists():
        print(f"{destination} exists; delete it to unpack again")
        return
    staging = destination.with_name(destination.name + ".tmp")
    shutil.rmtree(staging, ignore_errors=True)
    staging.mkdir()
    for archive in archives:
        print(f"{archive.name}: unpacking")
        unpack(archive, staging)
    staging.rename(destination)
    print(f"done: {destination}")


if __name__ == "__main__":
    sys.exit(main())
