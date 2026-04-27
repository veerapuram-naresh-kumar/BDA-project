# Gold Price Analysis Using PySpark & Random Forest Regression

## 📌 Project Overview
This project explores historical gold prices using data science to uncover patterns, trends, and correlations influencing global market fluctuations. It implements a data-driven approach using PySpark and Random Forest Regressor in a distributed environment (Apache Spark).

### 👥 Team Members (BDA - Batch 23)
- **Vikas Mada** (23241A6763)
- **V. Naresh Kumar** (23241A6762)
- **Y. Dwarak** (23241A6765)
- **Under the Guidance of:** Department of Data Science, Gokaraju Rangaraju Institute of Engineering and Technology (Academic Year 2024-2025)

## 🎯 Problem Statement & Objectives
Accurately predicting gold prices remains a challenge due to volatile macroeconomic factors. Traditional models fail to capture nonlinear dynamics, while existing ML approaches lack scalability and real-time applicability. This project addresses this gap by combining PySpark + Random Forest Regression for a scalable, accurate, and interpretable forecasting system.

### Objectives:
- Collect and preprocess historical gold price data with financial indicators (USO, SPX, SLV, EUR/USD).
- Perform correlation analysis to identify influential features.
- Implement Random Forest Regressor using PySpark MLlib for distributed computing.
- Evaluate using MAE, MSE, RMSE, and R² metrics (achieving > 98% R² score on actual data).
- Visualize correlation matrix and actual vs. predicted values.

## ⚙️ System Architecture & Flow
1. **Data Ingestion:** Load `gld_price_data.csv` with PySpark session.
2. **Data Cleaning:** Remove nulls, duplicates, standardize formats.
3. **Preprocessing:** Feature scaling, encoding, `VectorAssembler`.
4. **EDA:** Correlation matrix, histograms, trend plots.
5. **Feature Selection:** Identify key predictors (SPX, SLV, EUR/USD).
6. **Model Training:** Random Forest Regressor via PySpark MLlib.
7. **Model Evaluation:** MAE, RMSE, R² on test split.
8. **Visualization:** Heatmap, Actual vs Predicted plot.

## 🛠️ Tech Stack
- Python 3.8+
- Apache Spark 3.x / PySpark MLlib
- NumPy, Pandas, Matplotlib, Seaborn

## 🚀 Setup & Execution

1. Create a virtual environment and install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main PySpark pipeline (this will also generate a dummy dataset if `gld_price_data.csv` is not present):
   ```bash
   python main.py
   ```

3. View the generated model evaluation metrics in the console output, and check your directory for the generated visualizations:
   - `correlation_heatmap.png`
   - `actual_vs_predicted.png`
