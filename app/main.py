import hmac
import logging

from fastapi import FastAPI, File, Form, Header, HTTPException, UploadFile

from . import config
from .model import BadImage, Classifier

log = logging.getLogger("dragonfruit-stem")
app = FastAPI(title="AgriSage dragon-fruit stem classifier", version=config.load_config()["version"])
clf: Classifier | None = None


@app.on_event("startup")
def _load():
    global clf
    clf = Classifier()
    log.warning("model loaded: %s %s stub=%s", clf.name, clf.version, clf.stub)


@app.get("/health")
def health():
    return {"status": "ok" if clf else "loading", "model_name": clf.name if clf else None,
            "model_version": clf.version if clf else None, "stub": clf.stub if clf else None}


@app.post("/v1/inference")
async def inference(image: UploadFile = File(...), top_k: int = Form(2), case_id: str | None = Form(None),
                    x_api_key: str | None = Header(None)):
    if config.API_KEY and not hmac.compare_digest(x_api_key or "", config.API_KEY):
        raise HTTPException(401, "invalid api key")
    if clf is None:
        raise HTTPException(503, "model not loaded")
    if image.content_type not in config.ALLOWED_TYPES:
        raise HTTPException(415, "only JPEG, PNG or WebP")
    data = await image.read(config.MAX_BYTES + 1)
    if len(data) > config.MAX_BYTES:
        raise HTTPException(413, "image larger than 5 MB")
    if not data:
        raise HTTPException(400, "empty image")
    if top_k < 1:
        raise HTTPException(422, "top_k must be >= 1")
    try:
        out = clf.predict(data, top_k)
    except BadImage:
        raise HTTPException(422, "the file is not a readable image")
    log.info("case=%s label=%s conf=%.3f ms=%s", case_id, out["predicted_class_label"], out["confidence"], out["inference_duration_ms"])
    return out
