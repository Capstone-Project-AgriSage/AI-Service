import importlib.util
import urllib.request
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "fetch_model.py"
spec = importlib.util.spec_from_file_location("fetch_model", SCRIPT)
fetch_model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch_model)


def test_a_github_release_url_is_recognised():
    url = "https://github.com/Capstone-Project-AgriSage/AI-Service/releases/download/v0.1.0/model-0.1.0.zip"
    match = fetch_model.RELEASE_URL.match(url)
    assert (match["owner"], match["repo"], match["tag"], match["name"]) == (
        "Capstone-Project-AgriSage", "AI-Service", "v0.1.0", "model-0.1.0.zip")


def test_other_urls_are_left_alone_without_calling_the_api():
    for url in ("https://example.org/model.zip", "file:///tmp/model.zip",
                "https://api.github.com/repos/o/r/releases/assets/123"):
        assert fetch_model.api_asset_url(url, "token") == url


def test_the_token_is_not_sent_to_the_storage_host_the_download_redirects_to():
    handler = fetch_model.DropAuthorizationOnRedirect()
    request = urllib.request.Request("https://api.github.com/repos/o/r/releases/assets/1",
                                     headers={"Authorization": "Bearer secret", "Accept": "application/octet-stream"})
    redirected = handler.redirect_request(request, None, 302, "Found", {}, "https://objects.example-storage.test/blob?sig=1")
    assert redirected is not None
    assert not redirected.has_header("Authorization")
    assert redirected.get_header("Accept") == "application/octet-stream"


def test_the_token_is_kept_when_the_redirect_stays_on_the_same_host():
    handler = fetch_model.DropAuthorizationOnRedirect()
    request = urllib.request.Request("https://api.github.com/a", headers={"Authorization": "Bearer secret"})
    redirected = handler.redirect_request(request, None, 302, "Found", {}, "https://api.github.com/b")
    assert redirected.get_header("Authorization") == "Bearer secret"
