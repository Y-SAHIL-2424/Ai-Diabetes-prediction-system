from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dependencies import get_current_user
from app.models.prediction import Prediction
from app.models.user import User
from app.schemas.prediction import PredictionHistoryItem

router = APIRouter(prefix="/history", tags=["History"])


@router.get("", response_model=list[PredictionHistoryItem])
def history(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    rows = db.query(Prediction).filter(Prediction.user_id == current_user.id).order_by(Prediction.created_at.desc()).all()
    return [
        PredictionHistoryItem(
            id=row.id,
            patient_name=row.patient_name,
            inputs=row.inputs,
            result="Diabetic" if row.is_diabetic else "Non-Diabetic",
            is_diabetic=row.is_diabetic,
            probability=row.probability,
            confidence=row.confidence,
            risk_category=row.risk_category,
            explanation=row.explanation,
            recommendations=row.recommendations,
            created_at=row.created_at,
        )
        for row in rows
    ]

