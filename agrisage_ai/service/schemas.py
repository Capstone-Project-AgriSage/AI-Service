"""Response bodies. Field names are snake_case; the backend adapter maps them onto AiPredictionResult."""

from pydantic import BaseModel, Field


class ClassScore(BaseModel):
    class_label: str = Field(description="Disease code, as in the backend `diseases.code`")
    confidence: float = Field(ge=0, le=1, description="Calibrated probability")


class InferenceResponse(BaseModel):
    predicted_class_label: str
    confidence: float = Field(ge=0, le=1, description="Calibrated probability of the predicted class")
    raw_confidence: float = Field(ge=0, le=1, description="Probability before calibration (temperature 1)")
    top_predictions: list[ClassScore] = Field(description="Most probable first")
    model_name: str
    model_version: str
    inference_duration_ms: int = Field(ge=0)
    stub: bool = Field(description="True when the answer is made up because no model is loaded")


class ModelInfo(BaseModel):
    name: str
    version: str
    architecture: str
    framework: str
    framework_version: str
    class_labels: list[str]
    input_width: int
    input_height: int
    temperature: float
    stub: bool
    created_at: str = ""
    model_sha256: str = ""
    metrics: dict | None = None


class Health(BaseModel):
    status: str
    model_loaded: bool
    stub: bool
