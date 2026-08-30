from __future__ import annotations

from typing import Iterable

from core.models import BeatInfo, HighlightClip, Moment
from core.utils.logger import get_logger

logger = get_logger("SyncEngine")


class SyncEngine:
    """Coordinates sync between moment timings and beat positions."""

    def __init__(self, offset_ms: int = 200) -> None:
        self.offset_ms = offset_ms

    def build_highlight_clips(self, moments: Iterable[Moment], beats: list[BeatInfo]) -> list[HighlightClip]:
        clips: list[HighlightClip] = []
        for moment in moments:
            matched = [beat for beat in beats if abs(beat.timestamp - (moment.duration / 2.0)) < 0.3]
            clip = HighlightClip(moment=moment, matched_beats=matched or beats[:1], effects_config={"mood": "hype"})
            clips.append(clip)
        logger.info("Generated %s highlight clips", len(clips))
        return clips
