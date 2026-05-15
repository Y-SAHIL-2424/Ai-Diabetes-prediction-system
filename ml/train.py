from __future__ import annotations

import json
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import shap
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay, accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from xgboost import XGBClassifier

from ml.features import ALL_FEATURES, BASE_FEATURES, add_engineered_features

DATA_URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
RAW_COLUMNS = ["pregnancies", "glucose", "blood_pressure", "skin_thickness", "insulin", "bmi", "diabetes_pedigree_function", "age", "outcome"]
ZERO_AS_MISSING = ["glucose", "blood_pressure", "skin_thickness", "insulin", "bmi"]
ARTIFACT_DIR = Path(__file__).resolve().parent / "artifacts"


def load_dataset() -> pd.DataFrame:
    data_path = Path(__file__).resolve().parent / "data" / "pima.csv"
    if data_path.exists():
        df = pd.read_csv(data_path)
    else:
        df = pd.read_csv(DATA_URL, names=RAW_COLUMNS)
    for column in ZERO_AS_MISSING:
        df[column] = df[column].replace(0, np.nan)
    activity = 7 - ((df["bmi"].fillna(df["bmi"].median()) - 25).clip(lower=0) / 5) - ((df["age"] - 40).clip(lower=0) / 20)
    df["physical_activity_level"] = activity.clip(lower=1, upper=9).round(1)
    cholesterol = 155 + (df["bmi"].fillna(df["bmi"].median()) * 1.4) + (df["age"] * 0.45) + (df["glucose"].fillna(df["glucose"].median()) * 0.15)
    df["cholesterol"] = cholesterol.clip(lower=120, upper=320).round(1)
    return df


def model_candidates() -> dict[str, object]:
    return {
        "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "Random Forest": RandomForestClassifier(n_estimators=350, max_depth=8, random_state=42, class_weight="balanced_subsample"),
        "Support Vector Machine": SVC(kernel="rbf", probability=True, class_weight="balanced", random_state=42),
        "XGBoost": XGBClassifier(
            n_estimators=300,
            max_depth=3,
            learning_rate=0.04,
            subsample=0.9,
            colsample_bytree=0.9,
            eval_metric="logloss",
            random_state=42,
        ),
    }


def build_pipeline(model) -> Pipeline:
    preprocessing = ColumnTransformer(
        transformers=[("numeric", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())]), ALL_FEATURES)],
        remainder="drop",
    )
    return Pipeline([("preprocessor", preprocessing), ("model", model)])


def evaluate(pipe: Pipeline, x_test: pd.DataFrame, y_test: pd.Series) -> dict[str, float]:
    pred = pipe.predict(x_test)
    prob = pipe.predict_proba(x_test)[:, 1]
    return {
        "accuracy": round(accuracy_score(y_test, pred), 4),
        "precision": round(precision_score(y_test, pred), 4),
        "recall": round(recall_score(y_test, pred), 4),
        "f1": round(f1_score(y_test, pred), 4),
        "roc_auc": round(roc_auc_score(y_test, prob), 4),
    }


def train_pipeline() -> dict:
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    df = load_dataset()
    df = add_engineered_features(df)
    x = df[ALL_FEATURES]
    y = df["outcome"]
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, stratify=y, random_state=42)
    results: dict[str, dict[str, float]] = {}
    fitted: dict[str, Pipeline] = {}
    for name, model in model_candidates().items():
        pipe = build_pipeline(model)
        pipe.fit(x_train, y_train)
        results[name] = evaluate(pipe, x_test, y_test)
        fitted[name] = pipe
    best_name = max(results, key=lambda key: (results[key]["roc_auc"], results[key]["f1"]))
    best_pipe = fitted[best_name]
    best_prob = best_pipe.predict_proba(x_test)[:, 1]
    best_pred = best_pipe.predict(x_test)

    metrics = {"best_model": best_name, "models": results, "features": ALL_FEATURES}
    with open(ARTIFACT_DIR / "metrics.json", "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=2)

    joblib.dump(best_pipe, ARTIFACT_DIR / "diabetes_pipeline.joblib")

    corr = df[ALL_FEATURES + ["outcome"]].corr(numeric_only=True)
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, cmap="vlag", center=0)
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "correlation_matrix.png", dpi=160)
    plt.close()

    ConfusionMatrixDisplay.from_predictions(y_test, best_pred, cmap="Blues")
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "confusion_matrix.png", dpi=160)
    plt.close()

    RocCurveDisplay.from_predictions(y_test, best_prob)
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "roc_curve.png", dpi=160)
    plt.close()

    sample = x_train.sample(min(120, len(x_train)), random_state=42)
    transformed_sample = best_pipe.named_steps["preprocessor"].transform(sample)
    model = best_pipe.named_steps["model"]
    try:
        explainer = shap.TreeExplainer(model)
        values = explainer.shap_values(transformed_sample)
        if isinstance(values, list):
            values = values[1]
    except Exception:
        explainer = shap.Explainer(best_pipe.predict_proba, sample)
        values = explainer(sample).values[:, :, 1]
    shap.summary_plot(values, transformed_sample, feature_names=ALL_FEATURES, show=False)
    plt.tight_layout()
    plt.savefig(ARTIFACT_DIR / "shap_summary.png", dpi=160, bbox_inches="tight")
    plt.close()

    importance = np.abs(values).mean(axis=0)
    global_importance = sorted(
        [{"feature": feature, "importance": float(score)} for feature, score in zip(ALL_FEATURES, importance)],
        key=lambda item: item["importance"],
        reverse=True,
    )
    with open(ARTIFACT_DIR / "feature_importance.json", "w", encoding="utf-8") as file:
        json.dump(global_importance, file, indent=2)
    return metrics


if __name__ == "__main__":
    print(json.dumps(train_pipeline(), indent=2))

