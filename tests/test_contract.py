import io, os
os.environ["STUB"] = "1"
os.environ["API_KEY"] = "secret"
from fastapi.testclient import TestClient
from PIL import Image
import json, pathlib
from app.main import app
CFG = json.loads(pathlib.Path(os.getenv("MODEL_CONFIG", pathlib.Path(__file__).resolve().parent.parent / "model_config.json")).read_text(encoding="utf-8"))
LABELS = set(CFG["class_labels_backend"]); N = len(LABELS)

def png(size=(300, 200), fmt="PNG"):
    b = io.BytesIO(); Image.new("RGB", size, (30, 140, 40)).save(b, fmt); return b.getvalue()

H = {"X-Api-Key": "secret"}

def post(data, ctype="image/png", headers=H, **form):
    return client.post("/v1/inference", files={"image": ("a", data, ctype)}, data=form, headers=headers)

with TestClient(app) as client:
    def test_health():
        r = client.get("/health"); assert r.status_code == 200 and r.json()["status"] == "ok"

    def test_ok_shape_matches_backend():
        r = post(png(), top_k="5", case_id="c1"); assert r.status_code == 200
        j = r.json()
        for k in ["predicted_class_label", "confidence", "raw_confidence", "top_predictions", "model_name", "model_version", "inference_duration_ms", "stub"]:
            assert k in j
        assert 0 <= j["confidence"] <= 1 and j["model_version"] == CFG["version"]
        assert len(j["top_predictions"]) == min(5, N)
        assert {t["class_label"] for t in j["top_predictions"]} <= LABELS
        assert [t["confidence"] for t in j["top_predictions"]] == sorted((t["confidence"] for t in j["top_predictions"]), reverse=True)
        assert abs(sum(t["confidence"] for t in j["top_predictions"]) - 1) < 1e-4
        assert j["top_predictions"][0]["class_label"] == j["predicted_class_label"]

    def test_top_k_one():
        j = post(png(), top_k="1").json(); assert len(j["top_predictions"]) == 1

    def test_formats():
        assert post(png(fmt="JPEG"), "image/jpeg").status_code == 200
        assert post(png(fmt="WEBP"), "image/webp").status_code == 200

    def test_auth():
        assert post(png(), headers={}).status_code == 401
        assert post(png(), headers={"X-Api-Key": "bad"}).status_code == 401

    def test_bad_inputs():
        assert post(png(), "image/gif").status_code == 415
        assert post(b"not an image").status_code == 422
        assert post(b"").status_code == 400
        assert post(b"x" * (5 * 1024 * 1024 + 10)).status_code == 413
        assert post(png(), top_k="0").status_code == 422
