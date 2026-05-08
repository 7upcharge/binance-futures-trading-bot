"""
Logging configuration for the trading bot.

Sets up structured logging with both file and console output.
Supports dynamic log filenames so MARKET and LIMIT orders can
produce separate log files (a deliverable requirement).
"""

import logging
import os
from pathlib import Path

# Resolve log directory relative to the project root (one level up from bot/)
_PROJECT_ROOT = Path(os.path.dirname(os.path.abspath(__file__))).parent
LOG_DIR = _PROJECT_ROOT / "logs"

# Log format: timestamp | level | module | message
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def setup_logging(log_filename: str = "trading_bot.log") -> None:
    """
    Configure logging with file and console handlers.

    Args:
        log_filename: Name of the log file. Defaults to "trading_bot.log".
                      Use "market_order.log" or "limit_order.log" for
                      order-type-specific logging.
    """
    LOG_DIR.mkdir(exist_ok=True)
    log_file = LOG_DIR / log_filename

    # Clear existing handlers to prevent duplicate log lines
    # (important when setup_logging is called multiple times)
    root_logger = logging.getLogger()
    root_logger.handlers.clear()

    logging.basicConfig(
        level=logging.INFO,
        format=LOG_FORMAT,
        datefmt=LOG_DATE_FORMAT,
        handlers=[
            logging.FileHandler(log_file, mode="a", encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )

    logger = logging.getLogger(__name__)
    logger.info(f"{'='*60}")
    logger.info(f"Logging initialized → {log_file}")
    logger.info(f"{'='*60}")
