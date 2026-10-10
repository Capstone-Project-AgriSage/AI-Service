import pytest
import torch
from fastapi.testclient import TestClient

from agrisage_ai import artifact
from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import build_model
from agrisage_ai.service.config import Settings
from agrisage_ai.service.main import create_app, load_predictor
from agrisage_ai.service.predictor import StubPredictor, TorchPredictor
from tests.conftest import photo_bytes


def client(settings: Settings | None = None, predictor=None) -> TestClient:
    settings = settings or Settings(stub=True)
    return TestClient(create_app(settings, predictor or StubPredictor()))


def post_photo(c: TestClient, data: bytes, content_type: str = "image/jpeg", **form):
    return c.post("/v1/inference", files={"image": ("leaf.jpg", data, content_type)}, data=form)


@pytest.fixture(scope="module")
def tiny_artifact(tmp_path_factory):
    """A real, untrained model exported the way training.export does, to test the loading path end to end."""
    torch.manual_seed(0)
    model = build_model("mobilenet_v3_small", len(CLASS_CODES), pretrained=False)
    manifest = artifact.Manifest(
        name="agrisage-rice-classifier", version="0.0.1-test", architecture="mobilenet_v3_small",
        class_labels=list(CLASS_CODES), input_width=224, input_height=224, resize_short_side=224, temperature=1.7,
    )
    return artifact.save(tmp_path_factory.mktemp("artifacts") / manifest.full_name, model, manifest,
                         {"test": {"macro_f1": 0.5}})


def test_health_reports_a_stub():
    response = client().get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "model_loaded": False, "stub": True}


def test_inference_returns_calibrated_top_k_with_backend_codes(jpeg):
    response = post_photo(client(), jpeg, top_k="3", case_id="case-1")
    assert response.status_code == 200
    body = response.json()
    assert body["stub"] is True
    assert body["model_version"] == "stub"
    assert body["predicted_class_label"] in CLASS_CODES
    scores = [s["confidence"] for s in body["top_predictions"]]
    assert len(scores) == 3
    assert scores == sorted(scores, reverse=True)
    assert body["top_predictions"][0] == {"class_label": body["predicted_class_label"], "confidence": body["confidence"]}
    assert {s["class_label"] for s in body["top_predictions"]} <= set(CLASS_CODES)
    assert body["inference_duration_ms"] >= 0


def test_the_stub_answers_the_same_photo_the_same_way(jpeg):
    c = client()
    first, second = post_photo(c, jpeg).json(), post_photo(c, jpeg).json()
    assert first["top_predictions"] == second["top_predictions"]


def test_top_k_defaults_to_three_and_is_capped_by_settings(jpeg):
    assert len(post_photo(client(), jpeg).json()["top_predictions"]) == 3
    capped = client(Settings(stub=True, max_top_k=2))
    assert len(post_photo(capped, jpeg, top_k="5").json()["top_predictions"]) == 2


def test_top_k_below_one_is_a_validation_error(jpeg):
    assert post_photo(client(), jpeg, top_k="0").status_code == 422


def test_unsupported_content_type_is_415(jpeg):
    assert post_photo(client(), jpeg, content_type="application/pdf").status_code == 415


def test_oversized_upload_is_413():
    small_limit = client(Settings(stub=True, max_upload_bytes=1000))
    assert post_photo(small_limit, photo_bytes(size=(800, 800))).status_code == 413


def test_a_file_that_is_not_a_photo_is_422():
    response = post_photo(client(), b"definitely not a jpeg")
    assert response.status_code == 422
    assert "not a readable image" in response.json()["detail"]


def test_missing_image_is_422():
    assert client().post("/v1/inference", data={"top_k": "3"}).status_code == 422


def test_api_key_protects_v1_but_not_health(jpeg):
    c = client(Settings(stub=True, api_key="s3cret"))
    assert c.get("/health").status_code == 200
    assert c.get("/v1/model-info").status_code == 401
    assert post_photo(c, jpeg).status_code == 401
    assert c.get("/v1/model-info", headers={"X-Api-Key": "wrong"}).status_code == 401
    assert c.get("/v1/model-info", headers={"X-Api-Key": "s3cret"}).status_code == 200


def test_without_a_model_or_stub_the_service_refuses_to_start():
    with pytest.raises(RuntimeError, match="AI_ARTIFACT_DIR"):
        load_predictor(Settings())


def test_a_real_artifact_is_loaded_and_served(tiny_artifact, jpeg):
    c = client(Settings(artifact_dir=tiny_artifact), TorchPredictor(tiny_artifact))
    info = c.get("/v1/model-info").json()
    assert info["stub"] is False
    assert info["version"] == "0.0.1-test"
    assert info["class_labels"] == list(CLASS_CODES)
    assert info["temperature"] == 1.7
    assert info["metrics"] == {"test": {"macro_f1": 0.5}}
    assert c.get("/health").json()["model_loaded"] is True

    body = post_photo(c, jpeg, top_k="5").json()
    assert body["stub"] is False
    assert len(body["top_predictions"]) == 5
    assert sum(s["confidence"] for s in body["top_predictions"]) == pytest.approx(1.0, abs=1e-4)
    # Temperature > 1 flattens: the calibrated winner is less sure than the raw one.
    assert body["confidence"] <= body["raw_confidence"]


def test_a_tampered_artifact_is_refused(tiny_artifact, tmp_path):
    import shutil

    copy = tmp_path / "copy"
    shutil.copytree(tiny_artifact, copy)
    weights = torch.load(copy / "model.pt", weights_only=True)
    first = next(iter(weights))
    weights[first] = weights[first] + 1
    torch.save(weights, copy / "model.pt")
    with pytest.raises(ValueError, match="checksum"):
        TorchPredictor(copy)


def test_an_artifact_version_is_never_overwritten(tiny_artifact):
    model = build_model("mobilenet_v3_small", len(CLASS_CODES), pretrained=False)
    with pytest.raises(FileExistsError):
        artifact.save(tiny_artifact, model, artifact.load_manifest(tiny_artifact))


def test_every_listed_architecture_builds_with_five_logits():
    from agrisage_ai.models import ARCHITECTURES

    for architecture in ARCHITECTURES:
        model = build_model(architecture, len(CLASS_CODES), pretrained=False).eval()
        with torch.inference_mode():
            assert model(torch.zeros(1, 3, 224, 224)).shape == (1, len(CLASS_CODES)), architecture
