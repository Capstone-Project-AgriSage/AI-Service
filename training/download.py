"""Download a known dataset, check its checksum and unpack it under data/raw/<key>/.

    python -m training.download --source mendeley-hx6f852hw4-v2
"""

import argparse
import base64
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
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


KAGGLE_HELP = (
    "Kaggle credentials not found. Create an API token at https://www.kaggle.com/settings (API section) and either\n"
    "  - save the downloaded kaggle.json as ~/.kaggle/kaggle.json (legacy token), or\n"
    "  - save a new-style token in ~/.kaggle/access_token or in the KAGGLE_API_TOKEN environment variable.\n"
    "A competition also needs its rules accepted once, in the browser, with the same account."
)


def kaggle_auth_header(home: Path | None = None, environ: dict | None = None) -> str:
    """The Authorization header value for the Kaggle API from the usual places, or SystemExit with instructions.

    The token itself is never printed or logged."""
    environ = os.environ if environ is None else environ
    home = Path.home() if home is None else home
    token = environ.get("KAGGLE_API_TOKEN", "").strip()
    token_file = home / ".kaggle" / "access_token"
    if not token and token_file.is_file():
        token = token_file.read_text(encoding="utf-8").strip()
    if token:
        return f"Bearer {token}"

    username, key = environ.get("KAGGLE_USERNAME", "").strip(), environ.get("KAGGLE_KEY", "").strip()
    legacy = home / ".kaggle" / "kaggle.json"
    if not (username and key) and legacy.is_file():
        data = json.loads(legacy.read_text(encoding="utf-8"))
        username, key = str(data.get("username", "")).strip(), str(data.get("key", "")).strip()
    if username and key:
        return "Basic " + base64.b64encode(f"{username}:{key}".encode()).decode()
    raise SystemExit(KAGGLE_HELP)


class DropAuthorizationOnRedirect(urllib.request.HTTPRedirectHandler):
    """The API answers with a redirect to pre-signed storage, which rejects an Authorization header."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None and urllib.parse.urlparse(newurl).netloc != urllib.parse.urlparse(req.full_url).netloc:
            redirected.remove_header("Authorization")
        return redirected


def fetch(file: RemoteFile, folder: Path) -> Path:
    target = folder / file.filename
    known_size = file.size > 0
    if target.exists() and target.stat().st_size > 0 and (not known_size or target.stat().st_size == file.size):
        print(f"{file.filename}: already downloaded")
    else:
        partial = target.with_suffix(target.suffix + ".part")
        print(f"{file.filename}: downloading" + (f" {file.size / 1e9:.2f} GB" if known_size else ""))
        headers = {"User-Agent": "agrisage-ai-training"}
        if file.auth == "kaggle":
            headers["Authorization"] = kaggle_auth_header()
        opener = urllib.request.build_opener(DropAuthorizationOnRedirect)
        try:
            with opener.open(urllib.request.Request(file.url, headers=headers)) as response, open(partial, "wb") as out:
                done = 0
                while chunk := response.read(1 << 20):
                    out.write(chunk)
                    done += len(chunk)
                    total = f" / {file.size / 1e6:,.0f}" if known_size else ""
                    print(f"\r  {done / 1e6:,.0f}{total} MB", end="", flush=True)
        except urllib.error.HTTPError as error:
            partial.unlink(missing_ok=True)
            if file.auth == "kaggle" and error.code in (401, 403):
                raise SystemExit(f"Kaggle answered {error.code}. {KAGGLE_HELP}") from None
            raise
        print()
        partial.replace(target)

    print(f"{file.filename}: checking sha256")
    actual = sha256_of(target)
    if not file.sha256:
        print(f"  sha256 not recorded yet; this download is {actual}\n  put it in training/sources.py "
              "(RemoteFile.sha256) so the next download is checked")
    elif actual != file.sha256:
        raise SystemExit(f"{file.filename}: checksum {actual} does not match {file.sha256}; delete it and retry")
    return target


def safe_member_path(name: str) -> str:
    """Windows cannot create a file or folder whose name ends with a space or a dot, and some archives have such names
    (Dhan-Shomadhan ships "Field Background  /"): strip them from every part of the path. Empty parts are dropped."""
    parts = [part.rstrip(" .") for part in name.replace("\\", "/").split("/")]
    return "/".join(part for part in parts if part)


def unpack(archive: Path, destination: Path) -> None:
    if archive.suffix.lower() in (".rar", ".7z"):
        unpack_with_tool(archive, destination)
        return
    with zipfile.ZipFile(archive) as zipped:
        members = [(member, safe_member_path(member.filename)) for member in zipped.infolist()]
        sources: dict[str, str] = {}
        root = destination.resolve()
        for member, relative in members:
            # Refuse paths that would land outside the destination ("zip slip"), before anything is written. The raw
            # name is checked too: cleaning turns ".." into nothing, which must not make an escaping path acceptable.
            raw_escapes = not (destination / member.filename).resolve().is_relative_to(root)
            if raw_escapes or ".." in member.filename.replace("\\", "/").split("/") or \
                    (relative and not (destination / relative).resolve().is_relative_to(root)):
                raise SystemExit(f"{archive.name}: unsafe path {member.filename!r}")
            if relative and not member.is_dir():
                if relative in sources:
                    raise SystemExit(f"{archive.name}: {member.filename!r} and {sources[relative]!r} would both be "
                                     f"written to {relative!r}")
                sources[relative] = member.filename
        for member, relative in members:
            if not relative:
                continue
            target = destination / relative
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with zipped.open(member) as stream, open(target, "wb") as out:
                shutil.copyfileobj(stream, out)


def unpack_with_tool(archive: Path, destination: Path) -> None:
    """RAR and 7z archives need an external tool. bsdtar (Windows 10+ `tar.exe`, `bsdtar` on Linux/macOS) and 7-Zip
    read them; GNU tar does not, which is why each candidate is tried and its exit code and output checked."""
    candidates = []
    for name in ("bsdtar", "tar", "7z", "7za"):
        tool = shutil.which(name)
        if tool:
            candidates.append(tool)
    system_tar = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "tar.exe"
    if system_tar.exists():
        candidates.insert(0, str(system_tar))

    for tool in dict.fromkeys(candidates):
        if Path(tool).stem.lower().startswith("7z"):
            command = [tool, "x", str(archive), f"-o{destination}", "-y"]
        else:
            command = [tool, "-xf", str(archive), "-C", str(destination)]
        if subprocess.run(command, capture_output=True).returncode != 0:
            continue
        # A tool can exit 0 and unpack nothing; make sure files appeared, and none escaped the destination.
        files = [p for p in destination.rglob("*") if p.is_file()]
        if files:
            return
    raise SystemExit(f"{archive.name}: no tool could unpack this archive; install 7-Zip or bsdtar and retry")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", choices=sorted(SOURCES), required=True)
    args = parser.parse_args(argv)

    source = SOURCES[args.source]
    folder = source_dir(source)
    folder.mkdir(parents=True, exist_ok=True)
    print(f"{source.title}\n  {source.page}\n  licence: {source.licence}")

    if not source.files:
        print(f"{source.key} is collected by hand: put the photos in {extracted_dir(source)}/<CLASS_CODE>/ "
              f"(see {source.page}), then run training.prepare.")
        extracted_dir(source).mkdir(parents=True, exist_ok=True)
        return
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
