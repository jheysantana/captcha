from __future__ import annotations

from core.utils.logger import get_logger

logger = get_logger("VideoEffects")


class VideoEffects:
    """Applies stylized overlays, shake and speed ramping to highlight clips."""

    def build_effects(self, mood: str) -> dict[str, float | str]:
        preset = {
            "hype": {"brightness": 1.15, "contrast": 1.25, "saturation": 1.3, "zoom": 1.07},
            "sad": {"brightness": 0.9, "contrast": 1.35, "saturation": 0.9, "zoom": 1.04},
            "dark": {"brightness": 0.8, "contrast": 1.55, "saturation": 1.1, "zoom": 1.08},
            "neutral": {"brightness": 1.0, "contrast": 1.1, "saturation": 1.0, "zoom": 1.02},
        }
        selected = preset.get(mood, preset["neutral"])
        logger.info("Applying %s visual profile", mood)
        return {"mood": mood, **selected}
