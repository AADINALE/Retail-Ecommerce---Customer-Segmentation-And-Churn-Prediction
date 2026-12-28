
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("data/processed/customer_features.csv")
X = StandardScaler().fit_transform(np.log1p(df[["Recency", "Frequency", "Monetary"]]))

for k in range(2, 9):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X)
    print(f"K={k} | Inertia={km.inertia_:.1f} | Silhouette={silhouette_score(X, labels):.4f}")

inertias = [KMeans(n_clusters=k, random_state=42, n_init=10).fit(X).inertia_ for k in range(2, 9)]
sils = [silhouette_score(X, KMeans(n_clusters=k, random_state=42, n_init=10).fit_predict(X)) for k in range(2, 9)]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
a1.plot(range(2, 9), inertias, "o-"); a1.set_title("Elbow Method")
a2.plot(range(2, 9), sils, "s-", color="green"); a2.set_title("Silhouette Score")
plt.tight_layout(); plt.savefig("reports/figures/04_elbow_silhouette.png", dpi=150)
print("Chart saved!")

