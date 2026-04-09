# PROJECT TITLE (Font 20)
## AI Stock Analysis Dashboard Using Machine Learning

A project report submitted in partial fulfilment of the requirements of

**the award of the degree of**

**Bachelor of Technology**

**in**

**Computer Science and Engineering**

**by**

Name of Student 1 (Font 14), Reg No: __________

Name of Student 2 (Font 14), Reg No: __________

Name of Student 3 (Font 14), Reg No: __________

Name of Student 4 (Font 14), Reg No: __________

**Under the guidance of**

Guide Name

Designation, Affiliation (Font 12)

[Insert Guide Photograph / Logo Area: 3.97 cm x 3.97 cm]

(Session 2025-26)

Department of Computer Engineering

Poornima College of Engineering

ISI-6, RIICO Institutional Area, Sitapura, Jaipur - 302022

January-June, 2026

---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Student Name 1, registration no. Registration No., of the VIII semester Department of Computer Engineering, has submitted this project report entitled "AI Stock Analysis Dashboard Using Machine Learning" under the supervision of Guide Name, working in division of Computer Engineering as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.

Dr. Nikita Jain                                Name of Project Guide
Head, Department of Computer Engineering      Project Guide

---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Student Name 2, registration no. Registration No., of the VIII semester Department of Computer Engineering, has submitted this project report entitled "AI Stock Analysis Dashboard Using Machine Learning" under the supervision of Guide Name, working in division of Computer Engineering as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.

Dr. Nikita Jain                                Name of Project Guide
Head, Department of Computer Engineering      Project Guide

---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Student Name 3, registration no. Registration No., of the VIII semester Department of Computer Engineering, has submitted this project report entitled "AI Stock Analysis Dashboard Using Machine Learning" under the supervision of Guide Name, working in division of Computer Engineering as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.

Dr. Nikita Jain                                Name of Project Guide
Head, Department of Computer Engineering      Project Guide

---

# DEPARTMENT CERTIFICATE

This is to certify that Mr./Ms./Mrs. Student Name 4, registration no. Registration No., of the VIII semester Department of Computer Engineering, has submitted this project report entitled "AI Stock Analysis Dashboard Using Machine Learning" under the supervision of Guide Name, working in division of Computer Engineering as per the requirements of the Bachelor of Technology program at Poornima College of Engineering, Jaipur affiliated by Rajasthan Technical University.

Dr. Nikita Jain                                Name of Project Guide
Head, Department of Computer Engineering      Project Guide

---

# CANDIDATE'S DECLARATION

We hereby declare that the work presented in this project report entitled "AI STOCK ANALYSIS DASHBOARD USING MACHINE LEARNING" in partial fulfilment for the award of the Degree of Bachelor of Technology in Computer Science and Engineering, submitted in the Department of Computer Engineering, Poornima College of Engineering, Jaipur, is an authentic record of our own work done during the period from January 2026 to June 2026 under the supervision and guidance of Guide Name and Designation of Supervisor.

We have not submitted the matter embodied in this project report for the award of any other degree.

Signature ____________________  Signature ____________________

Name of Candidate: ___________  Name of Candidate: ___________

Registration No.: _____________ Registration No.: _____________

Signature ____________________  Signature ____________________

Name of Candidate: ___________  Name of Candidate: ___________

Registration No.: _____________ Registration No.: _____________

Dated: ____________

Place: Jaipur

---

# SUPERVISOR'S CERTIFICATE

This is to certify that the above statement made by the candidates is correct to the best of my knowledge.

Dated: ____________

Place: Jaipur

Guide Name

(Designation and Affiliation)

---

# ACKNOWLEDGEMENT

We express our sincere gratitude to our supervisor Guide Name, Designation, Department of Computer Engineering, Poornima College of Engineering, for continuous guidance, constructive feedback, and encouragement throughout the project work.

We are thankful to Dr. Mahesh Bundele, Director, Poornima College of Engineering, for providing the academic environment and institutional support for successful completion of this work.

We gratefully acknowledge Dr. Nikita Jain, HOD, Department of Computer Engineering, and Mr. Manish Dubey, Dy. Head, Department of Computer Engineering, for their valuable motivation and support.

We also thank all faculty members and non-teaching staff of the department for their cooperation and timely assistance.

Finally, we are deeply thankful to our parents and family members for their blessings and moral support.

Student Name 1, Department of Computer Engineering, Roll No. ________

Student Name 2, Department of Computer Engineering, Roll No. ________

Student Name 3, Department of Computer Engineering, Roll No. ________

Student Name 4, Department of Computer Engineering, Roll No. ________

---

# TABLE OF CONTENTS

1. ABSTRACT
2. CHAPTER 1: INTRODUCTION
3. CHAPTER 2: LITERATURE SURVEY
4. CHAPTER 3: PROPOSED METHODOLOGY
5. CHAPTER 4: DESIGN AND IMPLEMENTATION
6. CHAPTER 5: EXPERIMENTAL RESULTS AND ANALYSIS
7. CHAPTER 6: CONCLUSION AND FUTURE SCOPE
8. REFERENCES
9. APPENDICES
10. PLAGIARISM REPORT

---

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

---

# LIST OF TABLES

1. Table 2.1: Summary of Literature Review Papers
2. Table 4.1: Input and Output Specifications
3. Table 4.2: Hardware and Software Requirements
4. Table 5.1: Scenario-wise Experimental Results
5. Table 5.2: Comparative Analysis with Contemporary Approaches

---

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

---

# ABSTRACT

The stock market is highly dynamic and difficult to interpret for beginner investors due to frequent fluctuations and large volumes of data. This project presents an AI-based web application named **AI Stock Analysis Dashboard** that performs stock trend analysis and short-term prediction using machine learning. The application is developed using Python and Streamlit, and uses yfinance to fetch one-year historical stock prices for user-provided ticker symbols such as AAPL, TSLA, and RELIANCE.NS.

The system computes two important technical indicators, Moving Average 20 (MA20) and Moving Average 50 (MA50), for trend visualization. A Linear Regression model is trained on processed closing-price data to forecast the next seven days of stock prices. The web dashboard provides an interactive interface with a ticker input field, prediction trigger, and multiple pages to display historical price chart, moving average chart, forecast chart, and downloadable CSV results.

The project demonstrates practical integration of financial data analytics, machine learning, and web deployment in a lightweight architecture. It is suitable for educational use and foundational decision support. The system is modular, beginner-friendly, and can be extended with advanced models such as LSTM, ARIMA, or ensemble regressors in future.

**Keywords:** Stock Market Analysis, Machine Learning, Linear Regression, Streamlit, yfinance, Technical Indicators, Forecasting

---

# CHAPTER 1: INTRODUCTION

Stock market analysis has become a key research and application area due to increased participation of retail investors and availability of digital financial data. Most users find it difficult to interpret raw stock data and identify short-term trends without a proper analytical tool. This project addresses the problem by designing a simplified AI-powered dashboard for historical analysis and short-term forecasting.

Traditional methods often depend on manual chart inspection, which is time-consuming and subjective. With machine learning, it is possible to learn basic relationships from historical data and provide trend-oriented predictions. In this project, Linear Regression is selected as a baseline model because it is mathematically simple, computationally fast, and easy for students to understand.

The developed system accepts stock ticker input from the user, fetches one-year historical close prices, computes MA20 and MA50 indicators, trains a model, predicts next seven days closing prices, and displays all outputs through a web interface.

### 1.1 Problem Background

- Investors need a simple, accessible tool for understanding recent stock trends.
- Beginners often lack domain knowledge for reading raw market data.
- Existing professional tools are complex and expensive.

### 1.2 Issues and Challenges

- Inconsistent stock data formats from API providers.
- Noise and short-term volatility in market prices.
- Need for robust handling of invalid ticker symbols.
- Requirement of explainable and lightweight prediction model.

### 1.3 Objectives

- Build a web app for stock analysis and short-term prediction.
- Compute and visualize MA20 and MA50 indicators.
- Implement Linear Regression-based 7-day forecasting.
- Provide an intuitive multipage user interface.
- Support CSV export and basic logging for reliability.

This chapter introduced the motivation, problem context, and project objectives. The next chapter reviews related research and identifies gaps addressed by this work.

---

# CHAPTER 2: LITERATURE SURVEY

This chapter summarizes studies related to stock trend prediction, technical indicator usage, and machine learning-based financial forecasting. A representative set of contemporary papers and technical sources was reviewed to identify methods, strengths, and limitations.

## 2.1 Review Process Adopted

- Sources used: IEEE Xplore, ScienceDirect, Springer, and technical documentation.
- Publication span considered: approximately 2018 to 2025.
- Keywords used: stock prediction, machine learning, regression, time series forecasting, technical indicators.
- Selection criteria: relevance, reproducibility, and model clarity.

## 2.2 Categorical Review

### 2.2.1 Classical Statistical and Regression Methods

Regression-based methods are widely used due to interpretability and low computational overhead. They perform reasonably for short horizon forecasting but may fail in non-linear or highly volatile scenarios.

### 2.2.2 ML-Based Methods

Decision trees, random forests, support vector machines, and gradient boosting methods often improve robustness but require stronger feature engineering and parameter tuning.

### 2.2.3 Deep Learning Methods

LSTM/GRU models can capture temporal dependencies better, but they need larger datasets, higher training time, and careful hyperparameter design.

## 2.3 Issue-wise Solution Approaches

- **Issue: Data volatility** -> Solution in literature: smoothing indicators (MA, EMA), denoising.
- **Issue: Overfitting** -> Solution: cross-validation, regularization, rolling evaluation.
- **Issue: Practical usability** -> Solution: deployment via interactive dashboards.
- **Issue: Data quality** -> Solution: cleaning, missing-value handling, API validation.

## 2.4 Strengths and Weaknesses

### 2.4.1 Strengths

- Demonstrated usefulness of ML for short-term trend approximation.
- Indicators improve interpretability for end users.
- Web dashboards improve accessibility and decision support.

### 2.4.2 Weaknesses

- Many models are tested only on limited tickers.
- Limited focus on usability and robust error handling.
- Deep models often increase complexity without guaranteed gains.

## 2.5 Research Gaps

- Lack of beginner-friendly solutions combining analytics and forecasting.
- Need for modular architecture for easy extension.
- Requirement of lightweight implementation suitable for academic projects.

## 2.6 Problem Statement

To develop an interactive and modular AI-based stock analysis dashboard that predicts next seven-day closing prices using one-year historical data and provides transparent visual analysis through technical indicators.

## 2.7 Chapter Summary

This chapter presented reviewed approaches, identified strengths/limitations, and justified the need for a simple and deployable ML-based dashboard. The next chapter details the proposed methodology.

---

# CHAPTER 3: PROPOSED METHODOLOGY

This chapter describes the conceptual framework of the proposed system and theoretical basis of the methods used.

## 3.1 Method Overview

The methodology follows five stages:

1. User enters stock ticker.
2. System fetches 1-year historical close prices.
3. MA20 and MA50 are computed.
4. Linear Regression model is trained.
5. Next 7-day prices are predicted and visualized.

## 3.2 Data Acquisition and Preprocessing

- Data source: yfinance API.
- Field used: daily closing price.
- Preprocessing includes:
  - handling empty responses,
  - normalization of Close column to 1D,
  - missing value removal after indicator generation.

## 3.3 Technical Indicators

Two moving averages are used:

- MA20: short-term trend indicator.
- MA50: medium-term trend indicator.

Mathematically,

$$MA_n(t) = \frac{1}{n} \sum_{i=0}^{n-1} P_{t-i}$$

where $P_t$ is closing price at time $t$.

## 3.4 Linear Regression for Forecasting

A Linear Regression model maps day index to closing price:

$$\hat{y} = \beta_0 + \beta_1 x$$

where:
- $x$ = day index,
- $\hat{y}$ = predicted closing price,
- $\beta_0, \beta_1$ are learned coefficients.

The trained model predicts prices for next 7 sequential day indices.

## 3.5 Why Linear Regression

- Easy to implement and explain in academic context.
- Fast training and inference.
- Useful as a baseline before advanced methods.

## 3.6 Chapter Summary

This chapter discussed the complete methodological pipeline and theoretical equations used. The next chapter explains design and implementation details.

---

# CHAPTER 4: DESIGN AND IMPLEMENTATION

This chapter presents system architecture, implementation modules, data flow, tools, and evaluation setup.

## 4.1 Architectural Design of the Work

The project follows a modular architecture:

- Frontend/UI layer: Streamlit pages.
- Service layer: analysis orchestration.
- Data layer: yfinance fetch and validation.
- Feature layer: moving average computation.
- Model layer: Linear Regression prediction.
- Visualization layer: Matplotlib charts.

## 4.2 Details of Inputs/Data Used

- Input from user: ticker symbol (e.g., AAPL).
- API input: ticker + period = 1 year.
- Model input: cleaned close prices and generated day index.
- Output: latest close, MA chart, price chart, and 7-day forecast.

## 4.3 Input/Output Requirements, Variables, Assumptions

### Inputs

- Valid ticker format (letters, digits, dot, dash).

### Outputs

- Historical line chart.
- MA20 and MA50 chart.
- Forecast chart and tabular predictions.
- CSV download files.

### Variables and Assumptions

- Prediction horizon fixed at 7 days.
- Regression assumes linear local trend over training window.
- API availability and internet connectivity required.

## 4.4 Experimental Scenarios

- Scenario 1: Large-cap international ticker (AAPL).
- Scenario 2: High-volatility ticker (TSLA).
- Scenario 3: Indian market ticker (RELIANCE.NS).
- Scenario 4: Invalid ticker to test error handling.

## 4.5 Hardware/Software/Platform

### Hardware

- Processor: Intel/AMD dual-core or above.
- RAM: 4 GB minimum (8 GB recommended).
- Storage: 1 GB free disk.

### Software

- OS: Windows 10/11 or Linux.
- Python 3.10+
- Streamlit
- yfinance
- pandas
- numpy
- scikit-learn
- matplotlib

### Platform

- Local execution in VS Code terminal.
- Browser-based dashboard interface.

## 4.6 Performance Evaluation

The following factors are considered:

- Prediction generation success rate.
- Runtime responsiveness of UI.
- Stability against invalid inputs/API failures.
- Visual interpretability of trends and outputs.

## 4.7 Implemented Project Modules

- app.py: home page and trigger point.
- pages/1_Overview.py: latest close and history chart.
- pages/2_Indicators.py: MA chart + CSV export.
- pages/3_Forecast.py: prediction chart + CSV export.
- src/data/fetcher.py: yfinance fetch and close-series normalization.
- src/features/indicators.py: MA20 and MA50 calculation.
- src/models/predictor.py: Linear Regression training and prediction.
- src/services/analysis_service.py: end-to-end workflow.
- src/utils/validation.py: ticker validation.
- src/utils/logger.py: logging setup to logs/app.log.
- src/visualization/charts.py: Matplotlib chart builders.

This chapter described practical architecture and implementation details. Next chapter presents observed results and analysis.

---

# CHAPTER 5: EXPERIMENTAL RESULTS AND ANALYSIS

This chapter summarizes project behavior under different scenarios and discusses analytical outcomes.

## 5.1 Scenario-wise Results

### Scenario 1: AAPL

- Historical and MA charts generated correctly.
- 7-day predictions generated successfully.
- CSV exports for indicators and forecast available.

### Scenario 2: TSLA

- Higher volatility visible in historical chart.
- MA lines smooth short-term fluctuations.
- Prediction follows overall local trend.

### Scenario 3: RELIANCE.NS

- Data fetching successful for Indian market ticker.
- Indicators and forecast charts rendered correctly.
- Multipage navigation worked as expected.

### Scenario 4: Invalid ticker

- User-facing error displayed.
- No application crash.
- Error details and logs captured.

## 5.2 Discussion

The developed system successfully meets functional goals for data retrieval, indicator computation, and short-horizon forecast generation. Linear Regression provides understandable baseline predictions. While it cannot capture sudden non-linear jumps, it is effective for demonstrating practical AI integration in a web application.

## 5.3 Comparison with Contemporary Works

Compared with heavy deep-learning solutions, this project emphasizes simplicity, interpretability, and deployability. It offers lower computational cost and easier reproducibility for academic settings, while maintaining useful analytical output.

## 5.4 Limitations

- Linear model cannot capture complex non-linear market behavior.
- Prediction accuracy can vary across stocks and volatility regimes.
- Real-time intraday data is not included.

## 5.5 Chapter Summary

Experimental outcomes validate that the proposed dashboard is functional, stable, and educationally effective. The next chapter concludes contributions and future enhancements.

---

# CHAPTER 6: CONCLUSION AND FUTURE SCOPE

This project proposed and implemented an AI-based Stock Analysis Dashboard that integrates stock data acquisition, indicator-based analysis, and machine learning prediction into a single web platform. The work addressed the need for a beginner-friendly stock analytics system using modular and maintainable architecture.

The project objectives were achieved by implementing one-year historical data fetch, MA20/MA50 indicators, seven-day prediction using Linear Regression, interactive multipage dashboard visualization, and CSV export support. The system also includes logging and robust error handling for invalid tickers and API-related issues.

The project is distinct in combining educational simplicity with practical deployment features. It serves as a strong baseline for future intelligent financial applications.

## Future Scope

1. Integrate advanced models such as LSTM, ARIMA, Prophet, or XGBoost.
2. Add model evaluation metrics (MSE, RMSE, MAE, R2) on validation split.
3. Include sentiment analysis from financial news.
4. Support portfolio-level analysis and risk scoring.
5. Add backtesting and strategy simulation modules.
6. Deploy to cloud platform for public access.

---

# REFERENCES (IEEE Style)

[1] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in Proc. 22nd ACM SIGKDD, 2016.

[2] S. Hochreiter and J. Schmidhuber, "Long short-term memory," Neural Computation, vol. 9, no. 8, pp. 1735-1780, 1997.

[3] F. A. Gers, J. Schmidhuber, and F. Cummins, "Learning to forget: Continual prediction with LSTM," Neural Computation, vol. 12, no. 10, pp. 2451-2471, 2000.

[4] S. Makridakis, E. Spiliotis, and V. Assimakopoulos, "Statistical and machine learning forecasting methods," PLOS ONE, vol. 13, no. 3, 2018.

[5] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," Journal of Machine Learning Research, vol. 12, pp. 2825-2830, 2011.

[6] W. McKinney, "Data structures for statistical computing in Python," in Proc. Python in Science Conf., 2010.

[7] J. D. Hunter, "Matplotlib: A 2D graphics environment," Computing in Science and Engineering, vol. 9, no. 3, pp. 90-95, 2007.

[8] Streamlit Inc., "Streamlit documentation," 2026. [Online]. Available: https://docs.streamlit.io/

[9] Ran Aroussi, "yfinance documentation," 2026. [Online]. Available: https://pypi.org/project/yfinance/

[10] G. E. P. Box, G. M. Jenkins, and G. C. Reinsel, Time Series Analysis: Forecasting and Control, 5th ed. Hoboken, NJ, USA: Wiley, 2015.

---

# APPENDICES

## Appendix A: Installation and Execution Steps

1. Install dependencies:

   pip install -r requirements.txt

2. Run project:

   streamlit run app.py

3. Open browser URL generated by Streamlit.

## Appendix B: Folder Structure

- app.py
- pages/1_Overview.py
- pages/2_Indicators.py
- pages/3_Forecast.py
- requirements.txt
- src/config.py
- src/data/fetcher.py
- src/features/indicators.py
- src/models/predictor.py
- src/services/analysis_service.py
- src/utils/logger.py
- src/utils/validation.py
- src/visualization/charts.py

## Appendix C: Sample Input and Output

- Input ticker: AAPL
- Output: historical chart, MA chart, 7-day forecast table and chart.

---

# PLAGIARISM REPORT

[Paste Turnitin plagiarism report screenshots here in final submitted document]

Recommended acceptable limit as per department guideline:

- General plagiarism <= 10%
- AI plagiarism <= 5%

---

## IMPORTANT EDITING CHECKLIST BEFORE FINAL SUBMISSION

- Replace all Student Name and Registration No. placeholders.
- Replace Guide Name, Designation, and Affiliation.
- Add signatures, date, and place in certificate/declaration sections.
- Add actual screenshots of app pages in Chapter 4 and Chapter 5.
- Add actual table/figure page numbers after final pagination in Word/PDF.
- Verify reference formatting according to your guide's final instructions.
