from collections import defaultdict

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.activity import ActivityLog
from app.models.prediction import Prediction
from ml.inference import diabetes_predictor


def dashboard_for_user(db: Session, user_id: int) -> dict:
    predictions = db.query(Prediction).filter(Prediction.user_id == user_id).order_by(Prediction.created_at.asc()).all()
    total = len(predictions)
    diabetic = sum(1 for item in predictions if item.is_diabetic)
    feature_totals: dict[str, float] = defaultdict(float)
    for item in predictions:
        for key, value in item.inputs.items():
            feature_totals[key] += float(value)
    feature_averages = {key: round(value / total, 2) for key, value in feature_totals.items()} if total else {}
    trends = [
        {"date": item.created_at.date().isoformat(), "probability": round(item.probability, 4), "risk": item.risk_category}
        for item in predictions[-30:]
    ]
    activity = (
        db.query(ActivityLog)
        .filter(ActivityLog.user_id == user_id)
        .order_by(ActivityLog.created_at.desc())
        .limit(10)
        .all()
    )
    return {
        "total_predictions": total,
        "diabetic_count": diabetic,
        "non_diabetic_count": total - diabetic,
        "diabetic_ratio": round(diabetic / total, 4) if total else 0,
        "average_risk": round(sum(item.probability for item in predictions) / total, 4) if total else 0,
        "trends": trends,
        "feature_averages": feature_averages,
        "recent_activity": [{"action": log.action, "detail": log.detail, "created_at": log.created_at.isoformat()} for log in activity],
        "model_metrics": diabetes_predictor.metrics,
    }

