
# Final Business & Technical Report: Customer Segmentation & Churn Prediction

## 1. Executive Summary
This project analyzes 541,909 raw retail transactions (cleaned to 392,692 valid orders across 4,338 unique customers) to segment customers using RFM behavior and predict churn risk (>90 days inactivity).

## 2. Cluster Selection Evidence (K = 4)
Using log-transformed and scaled RFM features, K-Means clustering was evaluated across K = 2 to 8 via the Elbow Method and Silhouette Score (`reports/figures/04_elbow_silhouette.png`). **K = 4** provides the optimal balance between statistical separation and actionable business segments:
- **Segment 0 (Champions / High-Value Loyal):** Frequent buyers with highest monetary spend. *Action:* VIP loyalty rewards, early access to new collections.
- **Segment 1 (At-Risk High Spenders):** Previously strong spenders showing rising recency. *Action:* Personalized win-back discounts and account manager outreach.
- **Segment 2 (Potential Loyalists / Recent Buyers):** Newer or moderate-frequency customers. *Action:* Cross-sell product bundles and repeat-purchase incentives.
- **Segment 3 (Hibernating / Lost Low-Value):** Long inactivity and low order frequency. *Action:* Automated low-cost re-engagement emails; avoid heavy ad spend.

## 3. Churn Modeling & Comparison
To prevent target leakage, `Recency` was excluded from model features since churn was defined as `Recency > 90 days`.
- **Logistic Regression (Baseline):** 73% Accuracy | 0.8368 ROC-AUC
- **Random Forest Classifier (Selected):** 83% Accuracy | 0.9082 ROC-AUC
- **Top Drivers:** `TenureDays` and `UniqueProducts` emerged as the strongest behavioral predictors of customer retention.

## 4. Limitations & Next Steps
- **Proxy Churn Label:** No explicit subscription cancellation exists in retail data; a 90-day inactivity cutoff was used.
- **Single-Year Window:** Seasonality across multiple years could not be modeled from a 12-month dataset.
- **Next Steps:** Deploy automated weekly scoring via `src/modeling/predict.py` and track A/B test uplift on the 1,391 flagged high-risk customers.

