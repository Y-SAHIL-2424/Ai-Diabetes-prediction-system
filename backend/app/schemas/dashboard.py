from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_predictions: int
    diabetic_count: int
    non_diabetic_count: int
    diabetic_ratio: float
    average_risk: float
    trends: list[dict]
    feature_averages: dict
    recent_activity: list[dict]
    model_metrics: dict

