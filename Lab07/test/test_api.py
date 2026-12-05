from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)
GOOD = {"model": "Civic", "year": 2016, "km": 60000, "fuel": "Petrol"}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["model_loaded"] is True


def test_options():
    r = client.get("/options")
    assert r.status_code == 200
    assert "Civic" in r.json()["models"] and "CNG" in r.json()["fuel_types"]


def test_predict_matches_lab06():
    # Lab 06 Task 7c printed 20.01 for this car
    r = client.post("/predict", json=GOOD)
    assert r.status_code == 200
    assert abs(r.json()["estimate_lakh"] - 20.01) < 0.05


def test_predict_other_lab06_cars():
    r = client.post("/predict", json={"model": "Mehran VXR", "year": 2012, "km": 90000, "fuel": "CNG"})
    assert abs(r.json()["estimate_lakh"] - 4.93) < 0.05
    r = client.post("/predict", json={"model": "Cultus VXR", "year": 2017, "km": 30000, "fuel": "Petrol"})
    assert abs(r.json()["estimate_lakh"] - 12.37) < 0.05


def test_bad_model_rejected():
    assert client.post("/predict", json={**GOOD, "model": "Ferrari"}).status_code == 422


def test_negative_km_rejected():
    assert client.post("/predict", json={**GOOD, "km": -5}).status_code == 422


def test_missing_field_rejected():
    assert client.post("/predict", json={"model": "Civic"}).status_code == 422


def test_out_of_range_warns():
    r = client.post("/predict", json={**GOOD, "year": 1995})
    assert r.status_code == 200 and r.json()["warning"]


def test_ui_served():
    assert client.get("/").status_code == 200
