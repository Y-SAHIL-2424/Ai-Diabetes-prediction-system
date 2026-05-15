from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from ml.features import ALL_FEATURES, BASE_FEATURES, add_engineered_features


class DiabetesPredictor:
    def __init__(self):
        self.artifact_dir = Path(__file__).resolve().parent / "artifacts"
        self.pipeline_path = self.artifact_dir / "diabetes_pipeline.joblib"
        self.metrics_path = self.artifact_dir / "metrics.json"
        self.importance_path = self.artifact_dir / "feature_importance.json"
        self._pipeline = None
        self._metrics = None
        self._importance = None

    @property
    def pipeline(self):
        if self._pipeline is None:
            if not self.pipeline_path.exists():
                from ml.train import train_pipeline

                train_pipeline()
            self._pipeline = joblib.load(self.pipeline_path)
        return self._pipeline

    @property
    def metrics(self) -> dict:
        if self._metrics is None:
            if self.metrics_path.exists():
                self._metrics = json.loads(self.metrics_path.read_text(encoding="utf-8"))
            else:
                self._metrics = {"best_model": "untrained", "models": {}, "features": ALL_FEATURES}
        return self._metrics

    @property
    def importance(self) -> list[dict]:
        if self._importance is None:
            if self.importance_path.exists():
                self._importance = json.loads(self.importance_path.read_text(encoding="utf-8"))
            else:
                self._importance = [{"feature": feature, "importance": 0.0} for feature in ALL_FEATURES]
        return self._importance

    def predict(self, inputs: dict) -> dict:
        frame = pd.DataFrame([{feature: inputs[feature] for feature in BASE_FEATURES}])
        frame = add_engineered_features(frame)
        probability = float(self.pipeline.predict_proba(frame[ALL_FEATURES])[:, 1][0])
        explanation = self.explain(frame, probability)
        return {"probability": probability, "explanation": explanation}

    def explain(self, frame: pd.DataFrame, probability: float) -> dict:
        baseline = {row["feature"]: row["importance"] for row in self.importance}
        clinical_rules = {
            "glucose": max((float(frame["glucose"].iloc[0]) - 110) / 90, 0),
            "bmi": max((float(frame["bmi"].iloc[0]) - 25) / 20, 0),
            "age": max((float(frame["age"].iloc[0]) - 40) / 40, 0),
            "cholesterol": max((float(frame["cholesterol"].iloc[0]) - 180) / 120, 0),
            "physical_activity_level": max((5 - float(frame["physical_activity_level"].iloc[0])) / 5, 0),
        }
        contributions = []
        for feature in ALL_FEATURES:
            score = float(baseline.get(feature, 0)) + float(clinical_rules.get(feature, 0))
            value = float(frame[feature].iloc[0])
            if score > 0:
                contributions.append({"feature": feature, "value": round(value, 3), "impact": round(score, 4)})
        contributions.sort(key=lambda item: item["impact"], reverse=True)
        top = contributions[:5]
        readable = [item["feature"].replace("_", " ") for item in top[:2]]
        if readable:
            summary = f"High {', '.join(readable)} contributed strongly to the diabetes risk estimate."
        else:
            summary = "No single feature dominated this risk estimate."
        return {
            "summary": summary,
            "top_contributors": top,
            "global_feature_importance": self.importance[:10],
            "model_probability": round(probability, 4),
        }


diabetes_predictor = DiabetesPredictor()

