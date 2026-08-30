from __future__ import annotations

from core.utils.logger import get_logger

logger = get_logger("MoodClassifier")


class MoodClassifier:
    """Classifies the soundtrack mood based on energy and valence heuristics."""

    def classify(self, bpm: float, energy_curve: list[float] | None = None) -> str:
        energy = sum(energy_curve or [0.5, 0.6, 0.8]) / max(len(energy_curve or [0.5, 0.6, 0.8]), 1)
        if bpm >= 135 and energy > 0.7:
            logger.info("Detected mood: hype")
            return "hype"
        if bpm <= 95 and energy < 0.5:
            logger.info("Detected mood: sad")
            return "sad"
        logger.info("Detected mood: neutral")
        return "neutral"
