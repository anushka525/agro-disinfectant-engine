import json
from pathlib import Path
from typing import Any, Dict, List


class KnowledgeBaseError(Exception):
    """Raised when knowledge base loading or validation fails."""


class KnowledgeBase:
    REQUIRED_KEYS = {
        "label",
        "crop",
        "status",
        "disease_name",
        "aliases",
        "chemical_treatment",
        "organic_treatment",
        "safety_precautions",
        "integrated_practices",
        "when_to_escalate",
        "preventive_practices",
        "monitoring_advice",
    }

    def __init__(self, kb_path: str) -> None:
        self.kb_path = Path(kb_path)
        self.raw: Dict[str, Any] = {}
        self.entries: List[Dict[str, Any]] = []
        self.label_index: Dict[str, Dict[str, Any]] = {}
        self.alias_index: Dict[str, Dict[str, Any]] = {}
        self._load()

    @staticmethod
    def normalize_label(value: str) -> str:
        return value.strip().lower().replace(" ", "_").replace("-", "_")

    def _load(self) -> None:
        if not self.kb_path.exists():
            raise KnowledgeBaseError(f"Knowledge base file not found: {self.kb_path}")

        with self.kb_path.open("r", encoding="utf-8") as f:
            self.raw = json.load(f)

        self.entries = self.raw.get("diseases", [])
        if not isinstance(self.entries, list) or not self.entries:
            raise KnowledgeBaseError("Knowledge base must contain a non-empty 'diseases' array")

        for entry in self.entries:
            self._validate_entry(entry)
            norm_label = self.normalize_label(entry["label"])
            self.label_index[norm_label] = entry
            for alias in entry.get("aliases", []):
                self.alias_index[self.normalize_label(alias)] = entry

    def _validate_entry(self, entry: Dict[str, Any]) -> None:
        missing = self.REQUIRED_KEYS.difference(entry.keys())
        if missing:
            raise KnowledgeBaseError(
                f"Entry '{entry.get('label', 'unknown')}' missing fields: {sorted(missing)}"
            )

        status = str(entry.get("status", "")).lower()
        if status not in {"healthy", "diseased"}:
            raise KnowledgeBaseError(
                f"Entry '{entry.get('label', 'unknown')}' has invalid status '{status}'"
            )

    def find(self, label_or_alias: str) -> Dict[str, Any] | None:
        normalized = self.normalize_label(label_or_alias)
        if normalized in self.label_index:
            return self.label_index[normalized]
        return self.alias_index.get(normalized)
