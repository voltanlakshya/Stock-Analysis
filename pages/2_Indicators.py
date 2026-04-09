import streamlit as st

from src.visualization.charts import build_moving_average_chart


st.title("Indicators")
st.caption("MA20 and MA50 technical indicators with downloadable data.")

analysis = st.session_state.get("analysis_result")

if not analysis:
    st.info("Run an analysis from Home first.")
else:
    stock_data = analysis["stock_data"]

    st.subheader("Moving Average Chart")
    st.pyplot(build_moving_average_chart(stock_data))

    st.subheader("Indicator Data")
    indicator_df = stock_data[["Close", "MA20", "MA50"]].copy()
    st.dataframe(indicator_df.tail(30), use_container_width=True)

    csv_bytes = indicator_df.to_csv(index=True).encode("utf-8")
    st.download_button(
        label="Download Indicator Data (CSV)",
        data=csv_bytes,
        file_name="indicator_data.csv",
        mime="text/csv",
    )
