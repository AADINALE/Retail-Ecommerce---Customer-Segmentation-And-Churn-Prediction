
import pandas as pd

def clean_retail_data(raw_path="data/raw/Online Retail.xlsx", output_path="data/interim/online_retail_clean.csv"):
    df = pd.read_excel(raw_path)
    df_clean = df.dropna(subset=["CustomerID"]).copy()
    df_clean = df_clean[~df_clean["InvoiceNo"].astype(str).str.startswith("C")]
    df_clean = df_clean[(df_clean["Quantity"] > 0) & (df_clean["UnitPrice"] > 0)]
    df_clean = df_clean.drop_duplicates()

    df_clean["CustomerID"] = df_clean["CustomerID"].astype(int)
    df_clean["InvoiceDate"] = pd.to_datetime(df_clean["InvoiceDate"])
    df_clean["TotalPrice"] = df_clean["Quantity"] * df_clean["UnitPrice"]

    df_clean.to_csv(output_path, index=False)
    print(f"Cleaned dataset saved to {output_path} with shape {df_clean.shape}")
    return df_clean

if __name__ == "__main__":
    clean_retail_data()

