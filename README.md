# Sarv Sampoorna Kisan Mitra (SSKM) - Module 2 Backend

This is a backend-first implementation of Module 2 (Rule-Based Expert System).

## What this module does
- Accepts Module 1 output (`predicted_label`, `confidence`)
- Accepts manual user details (`user_input`)
- Maps the confirmed label to a knowledge-base entry
- Returns personalized recommendations

## Setup
```bash
pip install -r requirements.txt
python app.py
```

## Endpoints
- `GET /health`
- `POST /module2/intake-template`
- `POST /module2/recommend`

## Recommend request example
```json
{
  "module1": {
    "predicted_label": "Tomato_Late_Blight",
    "confidence": 0.88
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
    "extra_symptoms": "brown lesions"
  }
}
```

## Knowledge base file
Update entries in `data/knowledge_base.json`.

- 34 labels are already scaffolded.
- Fill treatment and safety content for production use.
