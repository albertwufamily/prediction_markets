"""Logging setup helpers for pmquant."""

import logging


def setup_logging(level: int = logging.INFO, fmt: str | None = None) -> logging.Logger:
    """Create a logger for the pmquant package."""

    fmt = fmt or "%(asctime)s %(levelname)s [%(name)s] %(message)s"
    logging.basicConfig(level=level, format=fmt)

    return logging.getLogger("pmquant")
