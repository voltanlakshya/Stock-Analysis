import pandas as pd
import yfinance as yf

from src.config import HISTORICAL_PERIOD
from src.utils.logger import get_logger


logger = get_logger(__name__)


def fetch_stock_data(ticker: str) -> pd.DataFrame:
    """Fetch historical stock data (Close only) for the configured period."""
    try:
        # Data fetching from yfinance
        data = yf.download(ticker, period=HISTORICAL_PERIOD, progress=False)
    except Exception:
        logger.exception("Data fetch failed for ticker=%s", ticker)
        return pd.DataFrame()

    if data.empty:
        logger.info("No rows returned for ticker=%s", ticker)
        return data

    # yfinance can return MultiIndex columns where Close becomes a 2D frame.
    if isinstance(data.columns, pd.MultiIndex):
        try:
            close_data = data.xs("Close", axis=1, level=0)
        except KeyError:
            logger.warning("Close column not found for ticker=%s", ticker)
            return pd.DataFrame()
        if isinstance(close_data, pd.DataFrame):
            close_data = close_data.iloc[:, 0]
    else:
        if "Close" not in data.columns:
            logger.warning("Close column not found for ticker=%s", ticker)
            return pd.DataFrame()
        close_data = data["Close"]

    close_series = pd.to_numeric(close_data, errors="coerce")
    close_df = pd.DataFrame({"Close": close_series}).dropna()
    return close_df
