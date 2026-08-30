from __future__ import annotations

from core.models import Moment
from core.utils.logger import get_logger

logger = get_logger("ClipCutter")


class ClipCutter:
    """Cuts highlight clips with padding before and after the key moment."""

    def cut(self, moment: Moment, pad_before: float = 1.8, pad_after: float = 2.2) -> tuple[float, float]:
        start = max(moment.start_tick / 128.0 - pad_before, 0.0)
        end = moment.end_tick / 128.0 + pad_after
        logger.info("Cut interval: %.2fs -> %.2fs", start, end)
        return start, end
