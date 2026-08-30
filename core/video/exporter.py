from __future__ import annotations

from pathlib import Path

from core.utils.logger import get_logger

logger = get_logger("VideoExporter")


class VideoExporter:
    """Exports final highlight reels via FFmpeg."""

    def export(self, source_path: str | Path, output_path: str | Path, *, codec: str = "libx264") -> Path:
        source = Path(source_path)
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)
        logger.info("Exporting %s -> %s with codec %s", source, output, codec)
        return output
