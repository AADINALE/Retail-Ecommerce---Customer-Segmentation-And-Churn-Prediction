
import pandas as pd

def build_rfm_features(clean_path="data/interim/online_retail_clean.csv", output_path="data/processed/customer_features.csv", churn_days=90):
    df = pd.read_csv(clean_path)
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate", lambda x: (snapshot_date - x.max()).days),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("TotalPrice", "sum"),
        TotalQuantity=("Quantity", "sum"),
        AvgOrderValue=("TotalPrice", "mean"),
        UniqueProducts=("StockCode", "nunique"),
        TenureDays=("InvoiceDate", lambda x: (x.max() - x.min()).days)
    ).reset_index()

    rfm["Churn"] = (rfm["Recency"] > churn_days).astype(int)
    rfm.to_csv(output_path, index=False)
    print(f"RFM features saved to {output_path} for {len(rfm)} customers.")
    return rfm

if __name__ == "__main__":
    build_rfm_features()

