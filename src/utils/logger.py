import logging
from pathlib import Path


_LOGGING_READY = False


def setup_logging() -> None:
    """Configure app logging to both console and logs/app.log."""
    global _LOGGING_READY
    if _LOGGING_READY:
        return

    logs_dir = Path("logs")
    logs_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(logs_dir / "app.log", encoding="utf-8"),
        ],
    )
    _LOGGING_READY = True


def get_logger(name: str) -> logging.Logger:
    """Get a named logger after ensuring logging is configured."""
    setup_logging()
    return logging.getLogger(name)
