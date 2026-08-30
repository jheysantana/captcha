from __future__ import annotations

from pathlib import Path

from core.utils.logger import get_logger


def main() -> None:
    logger = get_logger("CSAutoFrag")
    logger.info("CS-AutoFrag initialised.")
    logger.info("Project scaffold ready for demo parsing, audio analysis, and highlight rendering.")


if __name__ == "__main__":
    main()
