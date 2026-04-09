# Module Responsibilities

- app.py: Home page to trigger analysis and store results in Streamlit session state
- pages/1_Overview.py: overview chart and latest closing price
- pages/2_Indicators.py: MA charts and indicator CSV export
- pages/3_Forecast.py: prediction chart and forecast CSV export

- data/fetcher.py: data fetching from yfinance
- features/indicators.py: technical indicator calculations
- models/predictor.py: model training and prediction logic
- services/analysis_service.py: end-to-end workflow orchestration
- visualization/charts.py: matplotlib chart builders
- utils/validation.py: ticker normalization and validation
- utils/logger.py: logging setup and logger creation
