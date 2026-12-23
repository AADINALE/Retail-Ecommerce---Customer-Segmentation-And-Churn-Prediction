
from urllib.parse import quote_plus
import pandas as pd
from sqlalchemy import create_engine, text

env_vars = dict(line.strip().split("=", 1) for line in open(".env") if "=" in line)
user = env_vars["DB_USER"]
pw = quote_plus(env_vars["DB_PASSWORD"])
host = env_vars["DB_HOST"]
port = env_vars["DB_PORT"]
db = env_vars["DB_NAME"]

engine = create_engine(f"postgresql+psycopg2://{user}:{pw}@{host}:{port}/{db}")

print("Loading data into PostgreSQL...")
df_clean = pd.read_csv("data/interim/online_retail_clean.csv")
df_clean.to_sql("transactions", engine, if_exists="replace", index=False)

df_seg = pd.read_csv("data/processed/final_customer_predictions.csv")
df_seg.to_sql("customer_segments", engine, if_exists="replace", index=False)

q = """
SELECT 
    COUNT(*) AS total_rows,
    COUNT(DISTINCT "InvoiceNo") AS total_orders,
    COUNT(DISTINCT "CustomerID") AS total_customers,
    ROUND(SUM("TotalPrice")::numeric, 2) AS sql_revenue
FROM transactions;
"""
with engine.connect() as conn:
    print("\n=== SQL Query Result ===")
    print(pd.read_sql(text(q), conn).to_string(index=False))

print("Pandas Total Revenue:", round(df_clean["TotalPrice"].sum(), 2))

