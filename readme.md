
# Retail E-Commerce: Customer Segmentation & Churn Prediction

![Power BI Dashboard](reports/figures/05_powerbi_dashboard.png)

## Executive Summary
An end-to-end data analytics and machine learning pipeline built on the **UCI Online Retail Dataset** (541,909 raw transactions across 4,338 unique customers). The workflow spans **Python**, **PostgreSQL**, **Scikit-learn**, and **Power BI** to clean noisy retail logs, engineer RFM features, segment customers into 4 actionable groups, and identify **1,391 high-risk customers** for targeted retention.

## Key Results & Business Insights
- **Data Cleaning & SQL Verification:** Retained **392,692 valid transactions** (£8,887,208.89 total revenue), verified identically across Python and **PostgreSQL** (`sql/business_queries.sql`).
- **Customer Segmentation (K-Means):** Validated `K = 4` clusters via Elbow Method and Silhouette Score (`reports/figures/04_elbow_silhouette.png`).
- **Churn Prediction Model Comparison:** Trained without `Recency` to prevent target leakage:
  - **Random Forest:** **83% Accuracy** | **0.9082 ROC-AUC** (Selected)
  - **Logistic Regression:** **73% Accuracy** | **0.8368 ROC-AUC**
- **Actionable Retention Output:** Flagged **1,391 High-Risk customers** (`Churn_Probability > 0.70`) in `reports/high_risk_customers.csv` and visualized in `reports/retail_churn_dashboard.pbix`.

## Project Structure
- `data/` — Raw, interim cleaned, and processed RFM/prediction datasets
- `notebooks/` — Step-by-step EDA, Cleaning, RFM, Clustering & Modeling notebooks
- `sql/` — PostgreSQL analytical queries (`business_queries.sql`)
- `src/` — Reusable modules (`dataset.py`, `features.py`, `evaluate_clusters.py`, `compare_models.py`, `modeling/predict.py`)
- `reports/` — Power BI dashboard (`.pbix`), analytical figures, `high_risk_customers.csv`, and `final-report.md`

## How to Run Locally
1. `.\.venv\Scripts\Activate.ps1`
2. `pip install -r requirements.txt`
3. `py src/modeling/predict.py`

