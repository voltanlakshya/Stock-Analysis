import streamlit as st

from src.visualization.charts import build_price_chart


st.title("Overview")
st.caption("Quick view of latest close and historical stock price trend.")

analysis = st.session_state.get("analysis_result")
ticker = st.session_state.get("analysis_ticker")

if not analysis:
    st.info("Run an analysis from Home first.")
else:
    stock_data = analysis["stock_data"]
    latest_close = analysis["latest_close"]

    st.subheader(f"Ticker: {ticker}")
    st.metric("Latest Closing Price", f"${latest_close:.2f}")

    st.subheader("Stock Price Line Chart")
    st.pyplot(build_price_chart(stock_data))
