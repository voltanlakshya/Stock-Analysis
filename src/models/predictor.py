import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


LOOKBACK_DAYS = 120


def predict_next_days(data: pd.DataFrame, days: int) -> pd.DataFrame:
    """
    Train a Linear Regression model using day index as feature and close price as target.
    Then predict closing prices for the next N calendar days.
    """
    train_data = data.dropna().copy()
    # Train on recent history so forecast stays close to current trend on chart.
    train_data = train_data.tail(LOOKBACK_DAYS).copy()
    train_data["DayIndex"] = np.arange(len(train_data))

    # Model training
    X_train = train_data[["DayIndex"]]
    y_train = train_data["Close"].to_numpy().ravel()
    model = LinearRegression()
    model.fit(X_train, y_train)

    # Prediction logic for future days
    future_idx = np.arange(len(train_data), len(train_data) + days)
    future_frame = pd.DataFrame({"DayIndex": future_idx})
    predictions = np.asarray(model.predict(future_frame)).ravel()

    last_date = train_data.index[-1]
    future_dates = pd.date_range(start=last_date + pd.Timedelta(days=1), periods=days)
    return pd.DataFrame({"Predicted Close": predictions}, index=future_dates)
