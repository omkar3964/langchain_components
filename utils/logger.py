import logging
import os
from pathlib import Path
from logging.handlers import RotatingFileHandler


# Project configuration
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)


# Environment-based logging level
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


# Common log format
LOG_FORMAT = ("%(asctime)s | %(levelname)-8s | %(name)s | %(filename)s:%(lineno)d | %(message)s")

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def get_logger(name: str = __name__) -> logging.Logger:
    """
    Centralized logger for GenAI applications.

    Features:
    - Console logging
    - Application log
    - Separate error log
    - Log rotation
    - Environment-based log level
    - Prevents duplicate handlers
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(getattr(logging, LOG_LEVEL, logging.INFO))
    logger.propagate = False

    formatter = logging.Formatter(  LOG_FORMAT, datefmt=DATE_FORMAT    )

    # 1. Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # 2. Application Log Handler
    app_handler = RotatingFileHandler(LOG_DIR / "app.log",maxBytes=5 * 1024 * 1024,backupCount=5,encoding="utf-8")

    app_handler.setLevel(logging.DEBUG)
    app_handler.setFormatter(formatter)

    # 3. Error Log Handler
    error_handler = RotatingFileHandler(LOG_DIR / "error.log",maxBytes=2 * 1024 * 1024,backupCount=3,encoding="utf-8")

    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # Register handlers
    logger.addHandler(console_handler)
    logger.addHandler(app_handler)
    logger.addHandler(error_handler)

    return logger
