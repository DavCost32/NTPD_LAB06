import os

from flask import Flask, jsonify, request

from model import get_accuracy, predict_single

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "NTPD LAB06 - ML API",
        "accuracy": get_accuracy()
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "OK",
        "model_loaded": True,
        "accuracy": get_accuracy()
    })


@app.route("/config", methods=["GET"])
def config():
    return jsonify({
        "app_env": os.getenv("APP_ENV", "local"),
        "model_name": os.getenv("MODEL_NAME", "iris-random-forest"),
        "port": os.getenv("PORT", "5000")
    })


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    if not data or "features" not in data:
        return jsonify({
            "error": "Podaj JSON z polem features",
            "example": {"features": [5.1, 3.5, 1.4, 0.2]}
        }), 400

    try:
        prediction, predicted_class = predict_single(data["features"])
    except ValueError as error:
        return jsonify({
            "error": str(error),
            "example": {"features": [5.1, 3.5, 1.4, 0.2]}
        }), 400

    return jsonify({
        "features": data["features"],
        "prediction": prediction,
        "predicted_class": predicted_class
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)