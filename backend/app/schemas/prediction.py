from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class PredictionInput(BaseModel):
    patient_name: str = Field(min_length=2, max_length=120)
    pregnancies: int = Field(ge=0, le=20)
    glucose: float = Field(gt=0, le=300)
    blood_pressure: float = Field(gt=0, le=200)
    skin_thickness: float = Field(ge=0, le=100)
    insulin: float = Field(ge=0, le=900)
    bmi: float = Field(gt=0, le=80)
    diabetes_pedigree_function: float = Field(ge=0, le=3)
    age: int = Field(ge=1, le=120)
    physical_activity_level: float = Field(ge=0, le=10)
    cholesterol: float = Field(gt=0, le=400)


class PredictionResponse(BaseModel):
    id: int | None = None
    result: str
    is_diabetic: bool
    probability: float
    confidence: float
    risk_category: str
    explanation: dict[str, Any]
    recommendations: list[str]
    created_at: datetime | None = None


class PredictionHistoryItem(PredictionResponse):
    patient_name: str
    inputs: dict[str, Any]

