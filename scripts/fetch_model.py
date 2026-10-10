"""Download a released model archive, check its checksum and unpack it under artifacts/.

    python scripts/fetch_model.py --url https://github.com/<org>/AI-Service/releases/download/<tag>/<file>.zip \
        --sha256 <hex> [--dest artifacts]

Standard library only, so it also runs on a machine that has nothing but the service installed. A private
repository's release asset needs a token: set GITHUB_TOKEN and the script sends it (never prints it).
"""

import argparse
import hashlib
import os
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--url", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--dest", type=Path, default=Path("artifacts"))
    args = parser.parse_args(argv)

    headers = {"User-Agent": "agrisage-ai-fetch", "Accept": "application/octet-stream"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    digest = hashlib.sha256()
    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as out:
        temp = Path(out.name)
        with urllib.request.urlopen(urllib.request.Request(args.url, headers=headers)) as response:
            while chunk := response.read(1 << 20):
                digest.update(chunk)
                out.write(chunk)
    try:
        if digest.hexdigest() != args.sha256.lower():
            raise SystemExit(f"checksum mismatch: got {digest.hexdigest()}, expected {args.sha256.lower()}")
        args.dest.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(temp) as archive:
            for member in archive.infolist():
                target = (args.dest / member.filename).resolve()
                if not target.is_relative_to(args.dest.resolve()):
                    raise SystemExit(f"unsafe path in archive: {member.filename!r}")
            archive.extractall(args.dest)
        print(f"unpacked into {args.dest}")
    finally:
        temp.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
