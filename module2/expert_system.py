from typing import Any, Dict

from module2.knowledge_base import KnowledgeBase


class ExpertSystem:
    def __init__(self, kb_path: str) -> None:
        self.kb = KnowledgeBase(kb_path)

    def recommend(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        module1 = payload.get("module1", {})
        user_input = payload.get("user_input", {})

        predicted_label = str(module1.get("predicted_label", "")).strip()
        confidence = float(module1.get("confidence", 0.0) or 0.0)
        confirmed_label = str(user_input.get("confirmed_label", "")).strip()

        selected_label = confirmed_label or predicted_label
        if not selected_label:
            return {
                "success": False,
                "error": "No label provided. Send module1.predicted_label or user_input.confirmed_label",
            }

        entry = self.kb.find(selected_label)
        if not entry:
            return self._unknown_label_response(selected_label, confidence)

        if entry["status"] == "healthy":
            return self._healthy_response(entry, predicted_label, confirmed_label, confidence, user_input)

        return self._diseased_response(entry, predicted_label, confirmed_label, confidence, user_input)

    def _unknown_label_response(self, label: str, confidence: float) -> Dict[str, Any]:
        return {
            "success": True,
            "matched": False,
            "selected_label": label,
            "confidence": confidence,
            "urgency": "medium" if confidence >= 0.7 else "low",
            "message": "Label not found in knowledge base. Please verify label and consult local agronomist.",
            "recommendation": {
                "immediate_actions": [
                    "Re-upload a clear close-up image with good lighting",
                    "Inspect nearby plants for spread",
                    "Avoid unnecessary chemical spray until confirmed",
                ],
                "safety_precautions": [
                    "Use PPE for any spray activity",
                    "Keep children and animals away during spraying",
                ],
            },
        }

    def _base_context(
        self,
        entry: Dict[str, Any],
        predicted_label: str,
        confirmed_label: str,
        confidence: float,
        user_input: Dict[str, Any],
    ) -> Dict[str, Any]:
        return {
            "success": True,
            "matched": True,
            "crop": entry["crop"],
            "disease_name": entry["disease_name"],
            "label_used": entry["label"],
            "module1": {
                "predicted_label": predicted_label,
                "confidence": confidence,
            },
            "user_confirmation": {
                "confirmed_label": confirmed_label or None,
                "crop_stage": user_input.get("crop_stage"),
                "severity": user_input.get("severity"),
                "affected_area_percent": user_input.get("affected_area_percent"),
                "location": user_input.get("location"),
                "weather_observation": user_input.get("weather_observation"),
            },
            "advisory": "This is a decision-support recommendation. Confirm with local expert for severe outbreaks.",
        }

    def _diseased_response(
        self,
        entry: Dict[str, Any],
        predicted_label: str,
        confirmed_label: str,
        confidence: float,
        user_input: Dict[str, Any],
    ) -> Dict[str, Any]:
        response = self._base_context(entry, predicted_label, confirmed_label, confidence, user_input)

        severity = str(user_input.get("severity", "moderate")).lower()
        urgency = "high" if severity == "severe" else "medium"
        if confidence < 0.6:
            urgency = "low"

        response.update(
            {
                "status": "diseased",
                "urgency": urgency,
                "recommendation": {
                    "chemical_treatment": entry["chemical_treatment"],
                    "organic_treatment": entry["organic_treatment"],
                    "integrated_practices": entry["integrated_practices"],
                    "safety_precautions": entry["safety_precautions"],
                    "when_to_escalate": entry["when_to_escalate"],
                },
            }
        )
        return response

    def _healthy_response(
        self,
        entry: Dict[str, Any],
        predicted_label: str,
        confirmed_label: str,
        confidence: float,
        user_input: Dict[str, Any],
    ) -> Dict[str, Any]:
        response = self._base_context(entry, predicted_label, confirmed_label, confidence, user_input)
        response.update(
            {
                "status": "healthy",
                "urgency": "low",
                "recommendation": {
                    "preventive_practices": entry["preventive_practices"],
                    "monitoring_advice": entry["monitoring_advice"],
                    "safety_precautions": entry["safety_precautions"],
                },
            }
        )
        return response
