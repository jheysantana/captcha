from __future__ import annotations


class ColorGrader:
    """Encapsulates grading profile generation by mood."""

    def generate_profile(self, mood: str) -> dict[str, float | str]:
        profiles = {
            "hype": {"gamma": 1.12, "contrast": 1.25, "warmth": 1.1, "saturation": 1.3},
            "sad": {"gamma": 0.9, "contrast": 1.4, "warmth": 0.85, "saturation": 0.9},
            "dark": {"gamma": 0.82, "contrast": 1.6, "warmth": 0.95, "saturation": 1.15},
            "neutral": {"gamma": 1.0, "contrast": 1.1, "warmth": 1.0, "saturation": 1.0},
        }
        return profiles.get(mood, profiles["neutral"])
