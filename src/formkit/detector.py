"""Form field detection from PDF documents."""
from dataclasses import dataclass


@dataclass
class FormField:
    label: str
    value: str
    field_type: str
    confidence: float
    bbox: tuple[float, float, float, float]


class FormDetector:
    def __init__(self, path: str):
        self.path = path

    def detect_fields(self) -> list[FormField]:
        raise NotImplementedError("PDF form detection not yet implemented")

    def to_dict(self) -> dict[str, str]:
        return {f.label: f.value for f in self.detect_fields()}
