# PROJECT TITLE (Font 20)
## Stock Analysis

A project report submitted in partial fulfilment of the requirements of

the award of the degree of

**Bachelor of Technology**

in

**Computer Science and Engineering**

by

Akshy Raj Parihar (Font 14), Reg No: PCE22CS077

Ev Methi (Font 14), Reg No: PCE22CS039

Under the guidance of

Rohit Chabra

Assistant Professor, Department of Computer Engineering (Font 12)

[Insert Image/Logo Area: 3.97 cm x 3.97 cm]

(Session 2025-26)

Department of Computer Engineering

Poornima College of Engineering

ISI-6, RIICO Institutional Area, Sitapura, Jaipur - 302022

January-June, 2026

--- PAGE BREAK ---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Akshy Raj Parihar, registration no. PCE22CS077, of the VIII semester Department of Computer Engineering, has submitted this project report entitled "Stock Analysis" under the supervision of Rohit Chabra, Assistant Professor, Department of Computer Engineering, as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.


Dr. Nikita Jain                                 Rohit Chabra
Head, Department of Computer Engineering       Project Guide

--- PAGE BREAK ---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Ev Methi, registration no. PCE22CS039, of the VIII semester Department of Computer Engineering, has submitted this project report entitled "Stock Analysis" under the supervision of Rohit Chabra, Assistant Professor, Department of Computer Engineering, as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.


Dr. Nikita Jain                                 Rohit Chabra
Head, Department of Computer Engineering       Project Guide

--- PAGE BREAK ---

# CANDIDATE'S DECLARATION

We hereby declare that the work presented in this project report entitled "STOCK ANALYSIS" in partial fulfilment for the award of the Degree of Bachelor of Technology in Computer Science and Engineering, submitted in the Department of Computer Engineering, Poornima College of Engineering, Jaipur, is an authentic record of our own work done during the period from January 2026 to June 2026 under the supervision and guidance of Rohit Chabra, Assistant Professor.

We have not submitted the matter embodied in this project report for the award of any other degree.

Signature ____________________         Signature ____________________

Name of Candidate: Akshy Raj Parihar  Name of Candidate: Ev Methi

Registration No.: PCE22CS077          Registration No.: PCE22CS039

Dated: ____________

Place: Jaipur

--- PAGE BREAK ---

# SUPERVISOR'S CERTIFICATE

This is to certify that the above statement made by the candidates is correct to the best of my knowledge.


Dated: ____________                    Rohit Chabra
Place: Jaipur                          Assistant Professor, Department of Computer Engineering

--- PAGE BREAK ---

# ACKNOWLEDGEMENT

We express our sincere gratitude to our supervisor Rohit Chabra, Assistant Professor, Department of Computer Engineering, Poornima College of Engineering, for continuous guidance, constructive feedback, and encouragement throughout the project work.

We are thankful to Dr. Mahesh Bundele, Director, Poornima College of Engineering, for providing the academic environment and institutional support for successful completion of this work.

We gratefully acknowledge Dr. Nikita Jain, HOD, Department of Computer Engineering, and Mr. Manish Dubey, Dy. Head, Department of Computer Engineering, for their valuable motivation and support.

We also thank all faculty members and non-teaching staff of the department for their cooperation and timely assistance.

Finally, we are deeply thankful to our parents and family members for their blessings and moral support.

Akshy Raj Parihar, Department of Computer Engineering, Roll No. PCE22CS077

Ev Methi, Department of Computer Engineering, Roll No. PCE22CS039

--- PAGE BREAK ---

# TABLE OF CONTENTS

ABSTRACT

Chapter 1: Introduction

Chapter 2: Literature Survey

Chapter 3: Proposed Methodology

Chapter 4: Design and Implementation

Chapter 5: Experimental Results and Analysis

Chapter 6: Conclusion and Future Scope

References

Appendices

Plagiarism Report

--- PAGE BREAK ---

# LIST OF FIGURES

1. Figure 3.1: Workflow of AI Stock Analysis Dashboard
2. Figure 4.1: System Architecture
3. Figure 4.2: Data Processing Pipeline
4. Figure 4.3: Home Page Interface
5. Figure 4.4: Overview Page Chart
6. Figure 4.5: Indicators Page (MA20 and MA50)
7. Figure 4.6: Forecast Page (7-day Prediction)
8. Figure 5.1: Historical Price Trend (AAPL)
9. Figure 5.2: Moving Average Comparison
10. Figure 5.3: Predicted Closing Prices

--- PAGE BREAK ---

# LIST OF TABLES

1. Table 2.1: Summary of Literature Review Papers
2. Table 4.1: Input and Output Specifications
3. Table 4.2: Hardware and Software Requirements
4. Table 5.1: Scenario-wise Experimental Results
5. Table 5.2: Comparative Analysis with Contemporary Approaches

--- PAGE BREAK ---

# LIST OF ACRONYMS

1. AI - Artificial Intelligence
2. ML - Machine Learning
3. MA - Moving Average
4. API - Application Programming Interface
5. UI - User Interface
6. CSV - Comma-Separated Values
7. RMSE - Root Mean Square Error
8. MSE - Mean Square Error
9. R2 - Coefficient of Determination
10. DFD - Data Flow Diagram

--- PAGE BREAK ---

# ABSTRACT

The stock market is highly dynamic and difficult to interpret for beginner investors due to frequent fluctuations and large volumes of data. This project presents an AI-based web application named AI Stock Analysis Dashboard that performs stock trend analysis and short-term prediction using machine learning. The application is developed using Python and Streamlit, and uses yfinance to fetch one-year historical stock prices for user-provided ticker symbols such as AAPL, TSLA, and RELIANCE.NS.

The system computes two important technical indicators, Moving Average 20 (MA20) and Moving Average 50 (MA50), for trend visualization. A Linear Regression model is trained on processed closing-price data to forecast the next seven days of stock prices. The web dashboard provides an interactive interface with a ticker input field, prediction trigger, and multiple pages to display historical price chart, moving average chart, forecast chart, and downloadable CSV results.

The project demonstrates practical integration of financial data analytics, machine learning, and web deployment in a lightweight architecture. It is suitable for educational use and foundational decision support. The system is modular, beginner-friendly, and can be extended with advanced models in future.

Keywords: Stock Market Analysis, Machine Learning, Linear Regression, Streamlit, yfinance, Technical Indicators, Forecasting

--- PAGE BREAK ---

# CHAPTER 1: INTRODUCTION

Stock market analysis has become a key research and application area due to increased participation of retail investors and availability of digital financial data. Most users find it difficult to interpret raw stock data and identify short-term trends without a proper analytical tool. This project addresses the problem by designing a simplified AI-powered dashboard for historical analysis and short-term forecasting.

Traditional methods often depend on manual chart inspection, which is time-consuming and subjective. With machine learning, it is possible to learn basic relationships from historical data and provide trend-oriented predictions. In this project, Linear Regression is selected as a baseline model because it is mathematically simple, computationally fast, and easy for students to understand.

## 1.1 Problem Background

- Need for beginner-friendly stock analysis tools
- Difficulty in understanding raw market trends
- Limited access to simple AI-powered forecasting systems

## 1.2 Objectives

- Build a web dashboard for stock analytics
- Compute MA20 and MA50 indicators
- Predict next 7-day prices using Linear Regression
- Provide multipage visual interface and CSV export

## 1.3 Chapter Summary

This chapter introduced the project motivation, challenges, and objectives. Next chapter presents literature survey and research gap analysis.

--- PAGE BREAK ---

# CHAPTER 2: LITERATURE SURVEY

## 2.1 Review Process Adopted

Research papers and technical sources from IEEE, journals, and documentation were reviewed to understand forecasting methods and implementation practices.

## 2.2 Categorical Review

- Regression and statistical models
- Machine learning methods
- Deep learning-based sequence models

## 2.3 Issue-wise Solution Approaches

- Volatility handling with smoothing indicators
- Overfitting control with validation and regularization
- Usability improvements with web-based dashboards

## 2.4 Strengths and Weaknesses

Strengths: interpretability, low cost, easy deployment.

Weaknesses: limited non-linear modeling and market shock sensitivity.

## 2.5 Gaps and Problem Statement

A simple, modular, and explainable educational tool combining real data, indicator analysis, and forecasting is still needed. This project addresses that gap.

--- PAGE BREAK ---

# CHAPTER 3: PROPOSED METHODOLOGY

The system follows a pipeline: input ticker -> data fetch -> preprocessing -> indicator calculation -> model training -> 7-day prediction -> visualization.

## 3.1 Data Collection

One-year close-price data is fetched via yfinance.

## 3.2 Feature Engineering

MA20 and MA50 are computed to visualize trend direction.

## 3.3 Model

Linear Regression maps day index to closing price:

y_hat = beta_0 + beta_1 * x

## 3.4 Prediction

Future day indices for next 7 days are created, and model outputs forecasted values.

## 3.5 Chapter Summary

This chapter discussed conceptual and mathematical methodology used for implementation.

--- PAGE BREAK ---

# CHAPTER 4: DESIGN AND IMPLEMENTATION

## 4.1 Architecture

- UI layer: Streamlit app and pages
- Service layer: workflow orchestration
- Data layer: API fetch and normalization
- Model layer: linear regression predictor
- Visualization layer: chart generation

## 4.2 Inputs/Data Used

- User input: ticker
- Data source: yfinance (1 year)
- Output: charts, latest price, 7-day predictions

## 4.3 Modules Implemented

- app.py
- pages/1_Overview.py
- pages/2_Indicators.py
- pages/3_Forecast.py
- src/data/fetcher.py
- src/features/indicators.py
- src/models/predictor.py
- src/services/analysis_service.py
- src/utils/validation.py
- src/utils/logger.py
- src/visualization/charts.py

## 4.4 Experimental Scenarios

- AAPL
- TSLA
- RELIANCE.NS
- Invalid ticker handling

## 4.5 Software and Platform

Python, Streamlit, pandas, numpy, yfinance, scikit-learn, matplotlib.

## 4.6 Performance Evaluation

- Successful chart generation
- Successful prediction generation
- Proper error handling for invalid inputs

--- PAGE BREAK ---

# CHAPTER 5: EXPERIMENTAL RESULTS AND ANALYSIS

## 5.1 Scenario-wise Results

Scenario 1 (AAPL): successful trend, indicators, and 7-day prediction.

Scenario 2 (TSLA): higher volatility observed; MA helped smooth trend understanding.

Scenario 3 (RELIANCE.NS): successful data fetch and prediction for Indian ticker.

Scenario 4 (Invalid): error shown gracefully without crash.

## 5.2 Discussion

Project fulfills core objectives and provides an educational baseline solution.

## 5.3 Comparison with Contemporary Works

Compared to deep learning systems, this project is simpler, lightweight, and easier to deploy for academic use.

--- PAGE BREAK ---

# CHAPTER 6: CONCLUSION AND FUTURE SCOPE

The developed AI Stock Analysis Dashboard successfully integrates stock data collection, technical analysis, and short-horizon ML forecasting into an interactive web interface. The system is modular, practical, and beginner-friendly.

Future enhancements:

1. Add LSTM/ARIMA/Prophet models
2. Add MSE, RMSE, MAE, and R2 metrics
3. Add news sentiment integration
4. Add portfolio analytics
5. Deploy cloud-hosted version

--- PAGE BREAK ---

# REFERENCES (IEEE STYLE)

[1] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," JMLR, vol. 12, pp. 2825-2830, 2011.

[2] W. McKinney, "Data structures for statistical computing in Python," Proc. Python in Science Conf., 2010.

[3] J. D. Hunter, "Matplotlib: A 2D graphics environment," Computing in Science and Engineering, vol. 9, no. 3, pp. 90-95, 2007.

[4] Streamlit Inc., "Streamlit documentation," 2026.

[5] Ran Aroussi, "yfinance documentation," 2026.

[6] S. Makridakis et al., "Statistical and machine learning forecasting methods," PLOS ONE, 2018.

--- PAGE BREAK ---

# APPENDICES

## Appendix A: Execution Steps

1. pip install -r requirements.txt
2. streamlit run app.py

## Appendix B: Folder Structure

- app.py
- pages/
- src/
- requirements.txt

## Appendix C: Sample I/O

Input: AAPL

Outputs: price chart, MA chart, forecast chart, CSV download

--- PAGE BREAK ---

# PLAGIARISM REPORT

Paste Turnitin screenshots here in final submission copy.

Recommended acceptable limits as per department format:

- General plagiarism <= 10%
- AI plagiarism <= 5%

--- PAGE BREAK ---

# FINAL CHECKLIST BEFORE SUBMISSION

- Replace all placeholder names and registration numbers
- Update guide details
- Insert signatures and date
- Insert figure/table screenshots and page numbers
- Final proofread and export PDF
