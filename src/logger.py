from __future__ import annotations

import logging
import sys
from pathlib import Path

try:
    from loguru import logger as _loguru_logger
except ImportError:
    _loguru_logger = None


class _StdLoggerAdapter:
    def __init__(self) -> None:
        self._logger = logging.getLogger("quant_research")

    def info(self, msg: str, *args) -> None:
        self._logger.info(msg.format(*args) if args else msg)

    def warning(self, msg: str, *args) -> None:
        self._logger.warning(msg.format(*args) if args else msg)

    def error(self, msg: str, *args) -> None:
        self._logger.error(msg.format(*args) if args else msg)

    def exception(self, msg: str, *args) -> None:
        self._logger.exception(msg.format(*args) if args else msg)


logger = _loguru_logger if _loguru_logger is not None else _StdLoggerAdapter()


def configure_logger(log_dir: Path) -> None:
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "quant_research.log"

    if _loguru_logger is not None:
        _loguru_logger.remove()
        _loguru_logger.add(sys.stdout, level="INFO", enqueue=True)
        _loguru_logger.add(
            log_file,
            level="DEBUG",
            rotation="10 MB",
            retention="14 days",
            enqueue=True,
            backtrace=True,
            diagnose=False,
        )
        return

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(log_file),
        ],
    )
