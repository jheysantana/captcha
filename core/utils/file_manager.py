from __future__ import annotations

from pathlib import Path


def ensure_directory(path: str | Path) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def list_demo_files(folder: str | Path) -> list[Path]:
    target = Path(folder)
    if not target.exists():
        return []
    return sorted(p for p in target.iterdir() if p.suffix.lower() == ".dem")
