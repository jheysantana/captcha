from __future__ import annotations

from pathlib import Path
from typing import Iterable

from core.models import KillEvent, Moment
from core.utils.logger import get_logger

logger = get_logger("DemoParser")


class DemoParser:
    """Parses .dem files and extracts kill events and moments."""

    def __init__(self, tickrate: float = 128.0) -> None:
        self.tickrate = tickrate

    def parse_demo(self, demo_path: str | Path) -> list[KillEvent]:
        """Return all kill events found in a demo. This is a scaffold for future integration with awpy or demoparser2."""
        path = Path(demo_path)
        if not path.exists():
            raise FileNotFoundError(f"Demo not found: {path}")

        logger.info("Parsing demo file: %s", path)
        return []

    def build_moments(self, events: Iterable[KillEvent], merge_seconds: float = 4.0) -> list[Moment]:
        """Group kill events into contiguous highlight moments."""
        grouped: list[Moment] = []
        current_events: list[KillEvent] = []
        previous_time: float | None = None

        for event in sorted(events, key=lambda item: item.timestamp_seconds):
            if previous_time is None or event.timestamp_seconds - previous_time <= merge_seconds:
                current_events.append(event)
            else:
                grouped.append(Moment(events=current_events, start_tick=current_events[0].tick, end_tick=current_events[-1].tick, duration=current_events[-1].timestamp_seconds - current_events[0].timestamp_seconds))
                current_events = [event]
            previous_time = event.timestamp_seconds

        if current_events:
            grouped.append(Moment(events=current_events, start_tick=current_events[0].tick, end_tick=current_events[-1].tick, duration=current_events[-1].timestamp_seconds - current_events[0].timestamp_seconds))

        for item in grouped:
            item.moment_type = "multikill" if len(item.events) > 2 else "kill_reel"
        return grouped
