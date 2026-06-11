from app import app


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")
    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "OK"
    assert data["model_loaded"] is True


def test_predict_endpoint():
    client = app.test_client()

    response = client.post("/predict", json={
        "features": [5.1, 3.5, 1.4, 0.2]
    })

    data = response.get_json()

    assert response.status_code == 200
    assert "prediction" in data
    assert "predicted_class" in data