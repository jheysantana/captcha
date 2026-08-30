from __future__ import annotations

from core.models import Moment
from core.utils.logger import get_logger

logger = get_logger("MomentScorer")


class MomentScorer:
    """Calculates a configurable score for a highlight moment."""

    def __init__(self, weights: dict[str, float] | None = None) -> None:
        default_weights = {
            "ace": 8.0,
            "four_kill": 5.5,
            "three_kill": 3.5,
            "clutch_base": 2.0,
            "clutch_per_enemy": 1.2,
            "headshot": 1.8,
            "awp_noscope": 2.5,
            "knife_zeus": 3.0,
            "wallbang_smoke_flashed": 1.2,
            "pistol_multiplier": 1.4,
            "decisive_multiplier": 1.3,
        }
        self.weights = default_weights | (weights or {})

    def score_moment(self, moment: Moment) -> float:
        total = 0.0
        for event in moment.events:
            total += self._score_event(event)
        moment.score = round(total, 2)
        logger.debug("Moment score computed: %.2f", moment.score)
        return moment.score

    def _score_event(self, event) -> float:
        score = 0.0
        if event.is_headshot:
            score += self.weights["headshot"]
        if event.is_noscope:
            score += self.weights["awp_noscope"]
        if event.weapon.lower() in {"knife", "zeus"}:
            score += self.weights["knife_zeus"]
        if event.is_wallbang or event.is_smoke or event.is_flashed:
            score += self.weights["wallbang_smoke_flashed"]
        if event.is_ace:
            score += self.weights["ace"]
        if event.is_clutch:
            score += self.weights["clutch_base"]
        return score
