"""HTTP endpoints.

    GET  /health          is the process up and is a model loaded
    GET  /v1/model-info   which model answers (maps onto the backend `ai_models` row)
    POST /v1/inference    calibrated top-k probabilities for one photo

The service never decides ACCEPTED / INCONCLUSIVE: the backend applies the thresholds of its active
`ai_policy_configs` row, so a policy change needs no new model and every inference records the policy it used.

Run: uvicorn agrisage_ai.service.main:app --port 8001
"""

import functools
import logging
import secrets
import time

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, UploadFile

from ..images import ALLOWED_CONTENT_TYPES, InvalidImageError, decode_image
from .config import Settings
from .predictor import Predictor, StubPredictor, TorchPredictor
from .schemas import ClassScore, Health, InferenceResponse, ModelInfo

log = logging.getLogger("agrisage_ai.inference")


def load_predictor(settings: Settings) -> Predictor:
    if settings.artifact_dir is not None:
        return TorchPredictor(settings.artifact_dir, settings.device)
    if settings.stub:
        log.warning("AI_STUB is on: answers are made up, not a diagnosis")
        return StubPredictor()
    raise RuntimeError("Set AI_ARTIFACT_DIR to an exported model, or AI_STUB=1 to run without one")


def create_app(settings: Settings | None = None, predictor: Predictor | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    predictor = predictor or load_predictor(settings)

    app = FastAPI(title="AgriSage AI Service", version="0.1.0", description=__doc__)

    def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
        if settings.api_key is None:
            return
        if x_api_key is None or not secrets.compare_digest(x_api_key, settings.api_key):
            raise HTTPException(401, "Missing or wrong X-Api-Key.")

    @app.get("/health", response_model=Health)
    def health() -> Health:
        return Health(status="ok", model_loaded=not predictor.info.stub, stub=predictor.info.stub)

    @app.get("/v1/model-info", response_model=ModelInfo, dependencies=[Depends(require_api_key)])
    def model_info() -> ModelInfo:
        return predictor.info

    @app.post("/v1/inference", response_model=InferenceResponse, dependencies=[Depends(require_api_key)])
    def inference(
        image: UploadFile = File(description="Rice leaf photo (JPEG, PNG or WEBP)"),
        top_k: int = Form(default=3, ge=1, description="How many classes to return, most probable first"),
        case_id: str | None = Form(default=None, max_length=64, description="Diagnosis case id, for logs only"),
    ) -> InferenceResponse:
        started = time.perf_counter()

        content_type = (image.content_type or "").split(";")[0].strip().lower()
        if content_type not in ALLOWED_CONTENT_TYPES:
            raise HTTPException(415, "Only JPEG, PNG and WEBP photos are accepted.")
        data = image.file.read(settings.max_upload_bytes + 1)
        if len(data) > settings.max_upload_bytes:
            raise HTTPException(413, f"The photo is larger than {settings.max_upload_bytes // (1024 * 1024)} MB.")
        try:
            photo = decode_image(data)
        except InvalidImageError as error:
            raise HTTPException(422, str(error)) from error

        prediction = predictor.predict(photo)
        labels = predictor.info.class_labels
        order = prediction.probabilities.argsort()[::-1]
        k = min(top_k, settings.max_top_k, len(labels))
        top = [ClassScore(class_label=labels[i], confidence=_round(prediction.probabilities[i])) for i in order[:k]]
        best = order[0]
        duration_ms = round((time.perf_counter() - started) * 1000)

        log.info(
            "inference case=%s model=%s-%s predicted=%s confidence=%.4f duration_ms=%d",
            case_id or "-", predictor.info.name, predictor.info.version, labels[best],
            prediction.probabilities[best], duration_ms,
        )
        return InferenceResponse(
            predicted_class_label=labels[best],
            confidence=_round(prediction.probabilities[best]),
            raw_confidence=_round(prediction.raw_probabilities[best]),
            top_predictions=top,
            model_name=predictor.info.name,
            model_version=predictor.info.version,
            inference_duration_ms=duration_ms,
            stub=predictor.info.stub,
        )

    return app


def _round(value: float) -> float:
    # ai_inferences.confidence is numeric(7,6).
    return round(float(value), 6)


@functools.cache
def _app_from_env() -> FastAPI:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    return create_app()


def __getattr__(name: str):
    # `uvicorn agrisage_ai.service.main:app` builds the app on first access, so importing this module (tests) does not
    # need an artifact or AI_STUB.
    if name == "app":
        return _app_from_env()
    raise AttributeError(name)
