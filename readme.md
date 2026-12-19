# Customer Segmentation and Churn Prediction

## Business Problem
Understand customer value, segment customers and identify customers at risk of becoming inactive.

## Tools
Python, Pandas, NumPy, PostgreSQL, Scikit-learn, Matplotlib, Seaborn, Power BI, Git and GitHub.

## Status
Day 1 - Project initialization.

## Dataset Source & Documentation
- **Source:** [UCI Machine Learning Repository — Online Retail Dataset](https://uci.edu)
- **File Name:** `Online Retail.xlsx` (stored immutably in `data/raw/`)
- **Download Date:** 19 December 2026
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

### Column Definitions

| Field | Meaning | Use |
| :--- | :--- | :--- |
| `InvoiceNo` | Transaction / invoice ID | Order counting; inspect cancellation patterns (starts with 'C'). |
| `StockCode` | Product code | Item-level identification. |
| `Description` | Product name | Optional product analysis. |
| `Quantity` | Units purchased | Inspect negative quantities / returns. |
| `InvoiceDate` | Invoice timestamp | Time windows, recency, and churn cutoff. |
| `UnitPrice` | Price per unit (Sterling) | Revenue = Quantity x UnitPrice. |
| `CustomerID` | Customer identifier | Customer-level RFM and churn grouping. |
| `Country` | Customer country | Geographic breakdown. |

### Churn Definition Caveat
This dataset does not contain an official churn label. A time-based proxy label will be defined during feature engineering and documented clearly.

## Status
Day 2 - Downloaded raw dataset and documented source metadata.
