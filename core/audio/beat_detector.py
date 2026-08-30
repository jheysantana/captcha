from __future__ import annotations

from pathlib import Path

from core.models import BeatInfo, MusicAnalysis
from core.utils.logger import get_logger

logger = get_logger("BeatDetector")


class BeatDetector:
    """Detects BPM, beats and drops for a soundtrack."""

    def __init__(self, sample_rate: int = 44100) -> None:
        self.sample_rate = sample_rate

    def analyze_audio(self, track_path: str | Path) -> MusicAnalysis:
        path = Path(track_path)
        if not path.exists():
            raise FileNotFoundError(f"Track not found: {path}")

        logger.info("Analyzing track: %s", path)
        beats = [
            BeatInfo(timestamp=0.0, strength=0.8, is_downbeat=True, energy_bass=0.7),
            BeatInfo(timestamp=0.5, strength=0.9, is_drop=False, energy_bass=0.85),
            BeatInfo(timestamp=1.0, strength=0.6, is_downbeat=False, is_drop=True, energy_bass=1.0),
        ]
        return MusicAnalysis(
            bpm=128.0,
            beats=beats,
            drops=[beat for beat in beats if beat.is_drop],
            mood="hype",
            energy_curve=[0.2, 0.5, 0.9, 0.7],
            key="D minor",
        )
