import pandas as pd


def add_moving_averages(data: pd.DataFrame) -> pd.DataFrame:
    """Create MA20 and MA50 indicators on top of closing price."""
    enriched = data.copy()
    enriched["MA20"] = enriched["Close"].rolling(window=20).mean()
    enriched["MA50"] = enriched["Close"].rolling(window=50).mean()
    return enriched
