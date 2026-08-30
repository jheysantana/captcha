from __future__ import annotations


def ticks_to_seconds(ticks: int, tickrate: float = 128.0) -> float:
    return ticks / tickrate


def seconds_to_ticks(seconds: float, tickrate: float = 128.0) -> int:
    return int(seconds * tickrate)


def ms_to_seconds(milliseconds: int) -> float:
    return milliseconds / 1000.0
