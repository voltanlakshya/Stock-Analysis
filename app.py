import streamlit as st

from src.config import APP_TITLE, DEFAULT_TICKER
from src.services.analysis_service import analyze_stock
from src.utils.logger import get_logger
from src.utils.validation import is_valid_ticker, normalize_ticker


logger = get_logger(__name__)


st.set_page_config(page_title=APP_TITLE, layout="wide")
st.title(APP_TITLE)
st.caption("Use this Home page to run analysis, then open Overview/Indicators/Forecast from the sidebar.")

# UI input for stock ticker (examples: AAPL, TSLA, RELIANCE.NS)
raw_ticker = st.text_input("Enter Stock Ticker", DEFAULT_TICKER)
ticker = normalize_ticker(raw_ticker)

if st.button("Predict"):
    if not is_valid_ticker(ticker):
        st.error("Ticker format looks invalid. Use letters, numbers, dot, or dash.")
    else:
        # Service call handles data fetching, indicator creation, model training, and prediction.
        with st.spinner("Running analysis..."):
            result = analyze_stock(ticker)

        if result["error"]:
            logger.warning("Analysis failed for %s: %s", ticker, result["error"])
            st.error(result["error"])
            if result.get("error_details"):
                with st.expander("Error details"):
                    st.code(result["error_details"])
        else:
            st.session_state["analysis_result"] = result
            st.session_state["analysis_ticker"] = ticker
            latest_close = result["latest_close"]
            st.subheader(f"Latest Closing Price: ${latest_close:.2f}")
            st.success("Prediction completed. Open sidebar pages to view charts and downloads.")
else:
    st.info("Enter a stock ticker and click Predict to view analysis.")
