import streamlit as st

from src.visualization.charts import build_prediction_chart


st.title("Forecast")
st.caption("Next 7-day prediction using a Linear Regression model.")

analysis = st.session_state.get("analysis_result")

if not analysis:
    st.info("Run an analysis from Home first.")
else:
    stock_data = analysis["stock_data"]
    prediction_data = analysis["predictions"]

    st.subheader("Predicted Price Chart")
    st.pyplot(build_prediction_chart(stock_data, prediction_data))

    st.subheader("Predicted Values")
    st.dataframe(prediction_data, use_container_width=True)

    csv_bytes = prediction_data.to_csv(index=True).encode("utf-8")
    st.download_button(
        label="Download Prediction Data (CSV)",
        data=csv_bytes,
        file_name="prediction_data.csv",
        mime="text/csv",
    )
