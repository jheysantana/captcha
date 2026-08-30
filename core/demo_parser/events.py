from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass(slots=True)
class KillEvent:
    tick: int
    timestamp_seconds: float
    attacker: str
    victim: str
    weapon: str = "unknown"
    is_headshot: bool = False
    is_wallbang: bool = False
    is_smoke: bool = False
    is_flashed: bool = False
    is_noscope: bool = False
    round_number: int = 0
    is_pistol_round: bool = False
    is_overtime: bool = False
    is_ace: bool = False
    is_clutch: bool = False
    team: Optional[str] = None
    side: Optional[str] = None


@dataclass(slots=True)
class Moment:
    events: list[KillEvent] = field(default_factory=list)
    score: float = 0.0
    start_tick: int = 0
    end_tick: int = 0
    duration: float = 0.0
    moment_type: str = "generic"


@dataclass(slots=True)
class HighlightClip:
    moment: Moment
    matched_beats: list[Any] = field(default_factory=list)
    effects_config: dict[str, Any] = field(default_factory=dict)
    path_video: Optional[str] = None
