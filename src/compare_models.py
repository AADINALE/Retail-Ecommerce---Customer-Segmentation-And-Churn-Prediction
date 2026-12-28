
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

df = pd.read_csv("data/processed/customer_segments.csv")
feats = ["Frequency", "Monetary", "TotalQuantity", "AvgOrderValue", "UniqueProducts", "TenureDays", "Cluster"]
X_tr, X_te, y_tr, y_te = train_test_split(df[feats], df["Churn"], test_size=0.2, random_state=42, stratify=df["Churn"])

for name, m in [("Logistic Regression", make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced", random_state=42))), ("Random Forest", RandomForestClassifier(n_estimators=100, random_state=42, class_weight="balanced"))]:
    m.fit(X_tr, y_tr)
    print(f"\n=== {name} (ROC-AUC: {roc_auc_score(y_te, m.predict_proba(X_te)[:, 1]):.4f}) ===")
    print(classification_report(y_te, m.predict(X_te)))

