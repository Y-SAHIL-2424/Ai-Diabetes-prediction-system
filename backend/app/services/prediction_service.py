from sqlalchemy.orm import Session

from app.models.activity import ActivityLog
from app.models.prediction import Prediction
from app.schemas.prediction import PredictionInput
from app.utils.recommendations import build_recommendations
from ml.inference import diabetes_predictor


def risk_category(probability: float) -> str:
    if probability < 0.3:
        return "Low Risk"
    if probability < 0.65:
        return "Moderate Risk"
    return "High Risk"


def create_prediction(db: Session, user_id: int, payload: PredictionInput) -> Prediction:
    inputs = payload.model_dump(exclude={"patient_name"})
    ml_result = diabetes_predictor.predict(inputs)
    probability = float(ml_result["probability"])
    category = risk_category(probability)
    recommendations = build_recommendations(inputs, probability, category)
    prediction = Prediction(
        user_id=user_id,
        patient_name=payload.patient_name,
        inputs=inputs,
        probability=probability,
        confidence=float(max(probability, 1 - probability)),
        is_diabetic=probability >= 0.5,
        risk_category=category,
        explanation=ml_result["explanation"],
        recommendations=recommendations,
    )
    db.add(prediction)
    db.flush()
    db.add(ActivityLog(user_id=user_id, action="prediction_created", detail=f"Prediction recorded for {payload.patient_name}"))
    db.commit()
    db.refresh(prediction)
    return prediction

