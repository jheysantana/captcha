from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Optional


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
class BeatInfo:
    timestamp: float
    strength: float = 0.0
    is_drop: bool = False
    is_downbeat: bool = False
    energy_bass: float = 0.0


@dataclass(slots=True)
class MusicAnalysis:
    bpm: float = 0.0
    beats: list[BeatInfo] = field(default_factory=list)
    drops: list[BeatInfo] = field(default_factory=list)
    mood: str = "neutral"
    energy_curve: list[float] = field(default_factory=list)
    key: str = "C"


@dataclass(slots=True)
class HighlightClip:
    moment: Moment
    matched_beats: list[BeatInfo] = field(default_factory=list)
    effects_config: dict[str, Any] = field(default_factory=dict)
    path_video: Optional[Path] = None


@dataclass(slots=True)
class ProjectConfig:
    input_demo_path: Optional[Path] = None
    soundtrack_path: Optional[Path] = None
    mode: Literal["full_auto", "semi_auto", "video_only", "batch"] = "full_auto"
    export_resolution: str = "1080p"
    aspect_ratio: str = "16:9"
    enable_game_audio: bool = False
    style_preset: str = "phonk"
    scoring_weights: dict[str, float] = field(default_factory=dict)
    offset_ms: int = 200
    quality: str = "medium"
