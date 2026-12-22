import pandas as pd
import joblib

def generate_retention_list():
    # Load processed customer segments and trained model
    df = pd.read_csv("data/processed/customer_segments.csv")
    model = joblib.load("models/churn_rf_model.joblib")

    features = ['Frequency', 'Monetary', 'TotalQuantity', 'AvgOrderValue', 'UniqueProducts', 'TenureDays', 'Cluster']
    df['Churn_Probability'] = model.predict_proba(df[features])[:, 1].round(3)

    # Assign Risk Tiers
    df['Risk_Level'] = pd.cut(
        df['Churn_Probability'],
        bins=[-0.01, 0.30, 0.70, 1.00],
        labels=['Low Risk', 'Medium Risk', 'High Risk']
    )

    # Filter top High-Risk customers sorted by highest spending (Monetary)
    high_risk = df[df['Risk_Level'] == 'High Risk'].sort_values(by='Monetary', ascending=False)
    high_risk.to_csv("reports/high_risk_customers.csv", index=False)

    print("=== Customer Risk Summary ===")
    print(df['Risk_Level'].value_counts())
    print(f"\nSaved {len(high_risk)} High-Risk customers to reports/high_risk_customers.csv!")

if __name__ == "__main__":
    generate_retention_list()
