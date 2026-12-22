# Retail E-Commerce: Customer Segmentation & Churn Prediction

## Executive Summary
An end-to-end data science and machine learning solution built on the **UCI Online Retail Dataset** (541,909 raw transactions across 4,338 unique customers). The project cleans noisy retail transaction logs, engineers **RFM (Recency, Frequency, Monetary)** and behavioral features, segments customers via **K-Means Clustering**, and predicts customer churn risk using a **Random Forest Classifier** (83% accuracy, 0.80+ ROC-AUC) to generate an actionable retention list of **1,391 high-risk customers**.

## Key Results & Business Insights
- **Data Cleaning:** Filtered out 135,080 missing CustomerID records, cancelled orders, negative quantities, and duplicates—retaining **392,692 valid transactions**.
- **Customer Segmentation (K-Means):** Grouped 4,338 customers into **4 distinct behavioral segments** based on scaled RFM metrics.
- **Churn Prediction (Random Forest):** Trained without Recency to prevent target leakage; achieved **83% test accuracy** with **TenureDays** and **UniqueProducts** as top retention drivers.
- **Actionable Retention Output:** Flagged **1,391 High-Risk customers** (churn probability > 70%) sorted by spend in `reports/high_risk_customers.csv`

## How to Run Locally
1. `.\.venv\Scripts\Activate.ps1`
2. `pip install -r requirements.txt`
3. `py src/modeling/predict.py`
