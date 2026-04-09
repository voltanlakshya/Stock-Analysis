import re


TICKER_PATTERN = re.compile(r"^[A-Z0-9.\-]{1,15}$")


def normalize_ticker(value: str) -> str:
    """Normalize ticker symbols by trimming spaces and uppercasing."""
    return value.strip().upper()


def is_valid_ticker(value: str) -> bool:
    """Basic ticker validation to avoid invalid API calls."""
    return bool(TICKER_PATTERN.match(value))
