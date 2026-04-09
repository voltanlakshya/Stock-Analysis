# Stock Analysis

Final year college project: an AI-based stock analysis dashboard built with Python and Streamlit.

## Project Team

- Dev Methi
- Lakshy Raj Parihar

## Guide

- Rohit Chabra, Assistant Professor

## Project Overview

This project fetches 1 year of historical stock data, computes technical indicators (MA20 and MA50), and predicts the next 7 days of closing prices using Linear Regression.

The app provides multipage visualization:

- Home: run analysis for a ticker
- Overview: latest close and historical trend
- Indicators: MA20 and MA50 with CSV download
- Forecast: next 7-day predicted prices with CSV download

## Tech Stack

- Python
- Streamlit
- yfinance
- pandas
- numpy
- scikit-learn
- matplotlib

## Project Structure

- app.py
- setup_and_run.ps1
- requirements.txt
- pages/
   - 1_Overview.py
   - 2_Indicators.py
   - 3_Forecast.py
- src/
   - config.py
   - data/fetcher.py
   - features/indicators.py
   - models/predictor.py
   - services/analysis_service.py
   - utils/logger.py
   - utils/validation.py
   - visualization/charts.py

## Quick Start (Recommended)

Run this single command in PowerShell from project root:

```powershell
powershell -ExecutionPolicy Bypass -File .\setup_and_run.ps1
```

This script will:

1. Create a local virtual environment (`.venv`) if missing
2. Upgrade pip
3. Install all required packages from `requirements.txt`
4. Start Streamlit app

## Manual Setup

1. Create virtual environment:

```powershell
py -m venv .venv
```

2. Activate virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Run app:

```powershell
streamlit run app.py
```

## Usage

1. Enter stock ticker (examples: AAPL, TSLA, RELIANCE.NS)
2. Click Predict on Home page
3. Open sidebar pages for charts and downloads

## Notes

- Logs are written to `logs/app.log`
- Internet is required for yfinance data fetching
- Forecast is a lightweight ML baseline and not financial advice
