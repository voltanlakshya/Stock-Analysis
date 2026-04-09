import matplotlib.pyplot as plt
import pandas as pd


def build_price_chart(stock_data: pd.DataFrame):
    """Visualization: historical stock closing price chart."""
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(stock_data.index, stock_data["Close"], label="Close Price", color="blue")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.grid(alpha=0.3)
    ax.legend()
    return fig


def build_moving_average_chart(stock_data: pd.DataFrame):
    """Visualization: close price with MA20 and MA50 overlays."""
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(stock_data.index, stock_data["Close"], label="Close", color="gray", alpha=0.7)
    ax.plot(stock_data.index, stock_data["MA20"], label="MA 20", color="orange")
    ax.plot(stock_data.index, stock_data["MA50"], label="MA 50", color="green")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.grid(alpha=0.3)
    ax.legend()
    return fig


def build_prediction_chart(stock_data: pd.DataFrame, prediction_data: pd.DataFrame):
    """Visualization: recent actual values vs next 7-day prediction."""
    fig, ax = plt.subplots(figsize=(10, 4))
    recent_window = min(60, len(stock_data))
    recent_actual = stock_data["Close"].tail(recent_window)
    ax.plot(recent_actual.index, recent_actual, label="Recent Actual", color="blue")

    # Connector line helps the red forecast visually continue from the latest actual point.
    connector_x = [recent_actual.index[-1], prediction_data.index[0]]
    connector_y = [recent_actual.iloc[-1], prediction_data["Predicted Close"].iloc[0]]
    ax.plot(connector_x, connector_y, color="red", alpha=0.5, linestyle="--", linewidth=1)

    ax.plot(
        prediction_data.index,
        prediction_data["Predicted Close"],
        marker="o",
        label="Prediction",
        color="red",
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.grid(alpha=0.3)
    ax.legend()
    return fig
