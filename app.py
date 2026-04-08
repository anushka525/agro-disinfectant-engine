from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS

from module2.expert_system import ExpertSystem


BASE_DIR = Path(__file__).resolve().parent
KB_PATH = BASE_DIR / "data" / "knowledge_base.json"

app = Flask(__name__)
CORS(app)
expert_system = ExpertSystem(str(KB_PATH))


@app.get("/health")
def health():
    return jsonify({"ok": True, "service": "SSKM Module 2 Expert System"})


@app.post("/module2/recommend")
def recommend():
    payload = request.get_json(silent=True) or {}
    result = expert_system.recommend(payload)
    status_code = 200 if result.get("success", False) else 400
    return jsonify(result), status_code


@app.post("/module2/intake-template")
def intake_template():
    return jsonify(
        {
            "module1": {
                "predicted_label": "Tomato_Late_Blight",
                "confidence": 0.88,
            },
            "user_input": {
                "confirmed_label": "Tomato_Late_Blight",
                "crop_stage": "flowering",
                "severity": "moderate",
                "affected_area_percent": 20,
                "last_spray_date": "2026-04-01",
                "irrigation_type": "drip",
                "soil_moisture": "high",
                "location": "District, State",
                "weather_observation": "recent rainfall and high humidity",
                "extra_symptoms": "brown water-soaked lesions",
            },
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
