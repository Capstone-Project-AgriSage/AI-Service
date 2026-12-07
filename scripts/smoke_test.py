"""Smoke test of a running service: /health, 401 without a key, one inference with the key.

Usage: API_KEY=... python -m scripts.smoke_test http://agrisage-dragonfruit-ai:8000
The key is read from the API_KEY environment variable and never printed. Exit code 0 = every check passed.
"""
import io, json, os, sys, urllib.error, urllib.request, uuid

from PIL import Image

url = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000").rstrip("/")
key = os.environ.get("API_KEY", "")
expected = json.load(open(os.path.join(os.path.dirname(__file__), "..", "model_config.json"), encoding="utf-8"))["version"]


def infer(headers):
    b = io.BytesIO(); Image.new("RGB", (640, 480), (60, 120, 50)).save(b, "JPEG")
    k = uuid.uuid4().hex
    body = (f'--{k}\r\nContent-Disposition: form-data; name="image"; filename="smoke.jpg"\r\n'
            f'Content-Type: image/jpeg\r\n\r\n').encode() + b.getvalue()
    body += f'\r\n--{k}\r\nContent-Disposition: form-data; name="top_k"\r\n\r\n5\r\n--{k}--\r\n'.encode()
    req = urllib.request.Request(url + "/v1/inference", body, {"Content-Type": f"multipart/form-data; boundary={k}", **headers})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, None


ok = True
health = json.load(urllib.request.urlopen(url + "/health", timeout=10))
print("health:", health)
ok &= health.get("status") == "ok" and health.get("stub") is False and health.get("model_version") == expected

status, _ = infer({})
print("without key:", status, "(expected 401)")
ok &= status == 401

status, j = infer({"X-Api-Key": key})
if j:
    print("with key:", status, "| model_version", j["model_version"], "|", len(j["top_predictions"]), "classes |",
          j["inference_duration_ms"], "ms | stub", j["stub"])
else:
    print("with key:", status)
ok &= status == 200 and j is not None and j["model_version"] == expected and j["stub"] is False

print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
