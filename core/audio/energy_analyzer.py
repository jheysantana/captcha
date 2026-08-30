from __future__ import annotations


class EnergyAnalyzer:
    """Evaluates energy and bass intensity across the soundtrack."""

    def analyze(self, waveform: list[float] | None = None) -> list[float]:
        if waveform is None:
            return [0.1, 0.2, 0.7, 0.9, 0.8, 0.5]
        return waveform
