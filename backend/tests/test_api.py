import os

os.environ.setdefault("SECRET_KEY", "test-secret")
os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")
os.environ.setdefault("MODEL_DIR", "../ml/artifacts")

from fastapi.testclient import TestClient

from app.main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_register_login_predict_flow():
    email = "case@example.com"
    with TestClient(app) as client:
        register = client.post("/auth/register", json={"email": email, "full_name": "Case User", "password": "StrongPass123"})
        assert register.status_code in (200, 409)
        login = client.post("/auth/login", json={"email": email, "password": "StrongPass123"})
        assert login.status_code == 200
        token = login.json()["token"]["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "patient_name": "Asha Rao",
            "pregnancies": 2,
            "glucose": 148,
            "blood_pressure": 72,
            "skin_thickness": 35,
            "insulin": 120,
            "bmi": 33.6,
            "diabetes_pedigree_function": 0.62,
            "age": 48,
            "physical_activity_level": 3,
            "cholesterol": 214,
        }
        prediction = client.post("/predict", json=payload, headers=headers)
        assert prediction.status_code == 200
        body = prediction.json()
    assert 0 <= body["probability"] <= 1
    assert body["risk_category"] in ["Low Risk", "Moderate Risk", "High Risk"]
