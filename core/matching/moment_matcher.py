from __future__ import annotations

from core.models import BeatInfo, Moment
from core.utils.logger import get_logger

logger = get_logger("MomentMatcher")


class MomentMatcher:
    """Matches gameplay highlights to musical beats."""

    def match(self, moments: list[Moment], beats: list[BeatInfo], offset_ms: int = 200) -> list[tuple[Moment, BeatInfo]]:
        matches: list[tuple[Moment, BeatInfo]] = []
        for moment in moments:
            if not beats:
                continue
            best_beat = max(beats, key=lambda beat: beat.strength)
            matches.append((moment, best_beat))
        logger.info("Matched %s moments against %s beats", len(matches), len(beats))
        return matches
