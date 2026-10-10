"""Download a released model archive, check its checksum and unpack it under artifacts/.

    python scripts/fetch_model.py --url https://github.com/<org>/AI-Service/releases/download/<tag>/<file>.zip \
        --sha256 <hex> [--dest artifacts]

Standard library only, so it also runs on a machine that has nothing but the service installed. A private
repository's release asset needs a token: set GITHUB_TOKEN (never printed). With a token, a github.com release URL
is turned into the API asset URL, which is the only one a private repository answers.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

RELEASE_URL = re.compile(r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/]+)/releases/download/(?P<tag>[^/]+)/(?P<name>[^/?#]+)$")


class DropAuthorizationOnRedirect(urllib.request.HTTPRedirectHandler):
    """GitHub redirects an API asset download to a pre-signed storage URL that rejects an Authorization header."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None and urllib.parse.urlparse(newurl).netloc != urllib.parse.urlparse(req.full_url).netloc:
            redirected.remove_header("Authorization")
        return redirected


def api_asset_url(url: str, token: str) -> str:
    """The API URL of the release asset a github.com download URL names; `url` itself if it is some other URL."""
    match = RELEASE_URL.match(url)
    if match is None:
        return url
    owner, repo, tag, name = (urllib.parse.unquote(match[g]) for g in ("owner", "repo", "tag", "name"))
    request = urllib.request.Request(
        f"https://api.github.com/repos/{owner}/{repo}/releases/tags/{urllib.parse.quote(tag)}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": "agrisage-ai-fetch"},
    )
    with urllib.request.urlopen(request) as response:
        release = json.load(response)
    for asset in release.get("assets", []):
        if asset.get("name") == name:
            return asset["url"]
    raise SystemExit(f"release {tag} has no asset named {name!r}")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--url", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--dest", type=Path, default=Path("artifacts"))
    args = parser.parse_args(argv)

    headers = {"User-Agent": "agrisage-ai-fetch", "Accept": "application/octet-stream"}
    url = args.url
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
        url = api_asset_url(url, token)
    opener = urllib.request.build_opener(DropAuthorizationOnRedirect)

    digest = hashlib.sha256()
    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as out:
        temp = Path(out.name)
        with opener.open(urllib.request.Request(url, headers=headers)) as response:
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
