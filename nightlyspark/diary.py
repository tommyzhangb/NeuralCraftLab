"""Simple diary domain for NightlySpark."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List

@dataclass
class Mood:
    label: str
    intensity: int

@dataclass
class Entry:
    timestamp: datetime
    mood: Mood
    highlights: List[str] = field(default_factory=list)
    lowlights: List[str] = field(default_factory=list)
    spark_line: str = ""

    def summarize(self) -> str:
        parts = [f"Mood: {self.mood.label} ({self.mood.intensity}/10)"]
        if self.highlights:
            parts.append("Highlights: " + ", ".join(self.highlights))
        if self.lowlights:
            parts.append("Lowlights: " + ", ".join(self.lowlights))
        if self.spark_line:
            parts.append(f"Spark: {self.spark_line}")
        return " | ".join(parts)
