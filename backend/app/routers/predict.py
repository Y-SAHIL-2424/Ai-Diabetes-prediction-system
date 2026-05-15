from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.prediction import PredictionInput, PredictionResponse
from app.services.prediction_service import create_prediction

router = APIRouter(tags=["Predictions"])


@router.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionInput, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    prediction = create_prediction(db, current_user.id, payload)
    return PredictionResponse(
        id=prediction.id,
        result="Diabetic" if prediction.is_diabetic else "Non-Diabetic",
        is_diabetic=prediction.is_diabetic,
        probability=prediction.probability,
        confidence=prediction.confidence,
        risk_category=prediction.risk_category,
        explanation=prediction.explanation,
        recommendations=prediction.recommendations,
        created_at=prediction.created_at,
    )

