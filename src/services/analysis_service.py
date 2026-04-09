from typing import Any, Dict

from src.config import MIN_TRAINING_ROWS, PREDICTION_DAYS
from src.data.fetcher import fetch_stock_data
from src.features.indicators import add_moving_averages
from src.models.predictor import predict_next_days
from src.utils.logger import get_logger


logger = get_logger(__name__)


def analyze_stock(ticker: str) -> Dict[str, Any]:
    """
    End-to-end stock workflow:
    1) fetch data
    2) compute indicators
    3) train model and predict next days
    """
    try:
        raw_data = fetch_stock_data(ticker)
        if raw_data.empty:
            return {
                "error": "No data found for this ticker.",
                "error_details": "The ticker may be invalid or data provider returned no records.",
            }

        indicator_data = add_moving_averages(raw_data)
        model_input = indicator_data.dropna()

        if len(model_input) < MIN_TRAINING_ROWS:
            return {
                "error": "Not enough data after indicator calculation to train the model.",
                "error_details": "Try another ticker with longer price history.",
            }

        prediction_df = predict_next_days(indicator_data, PREDICTION_DAYS)
        latest_close = float(indicator_data["Close"].iloc[-1])

        return {
            "stock_data": indicator_data,
            "predictions": prediction_df,
            "latest_close": latest_close,
            "error": None,
            "error_details": None,
        }
    except Exception as exc:
        logger.exception("Analysis pipeline crashed for ticker=%s", ticker)
        return {
            "error": "Analysis failed due to an unexpected error.",
            "error_details": str(exc),
        }
