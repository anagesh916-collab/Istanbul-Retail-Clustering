# Istanbul Retail Customer Segmentation — reproducible pipeline
# Student: Aryan Nagesh | BCA 5th Semester | Naviotech Solutions

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from sklearn.decomposition import PCA

DATA_PATH = "customer_shopping_data.csv"
RANDOM_STATE = 42
SILHOUETTE_SAMPLE_SIZE = 5000

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower()

required = ["invoice_no", "customer_id", "age", "category", "quantity",
            "price", "invoice_date", "shopping_mall"]
missing = sorted(set(required) - set(df.columns))
if missing:
    raise ValueError(f"Missing expected columns: {missing}")

df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
for col in ["quantity", "price", "age"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["customer_id", "age", "quantity", "price", "invoice_date"])
df = df[(df["quantity"] > 0) & (df["price"] > 0) & (df["age"] > 0)]
if df.empty:
    raise ValueError("No valid rows remain after cleaning.")
df["sales"] = df["quantity"] * df["price"]

snapshot = df["invoice_date"].max() + pd.Timedelta(days=1)
customer = df.groupby("customer_id").agg(
    recency=("invoice_date", lambda x: (snapshot - x.max()).days),
    frequency=("invoice_no", "nunique"),
    monetary=("sales", "sum"),
    avg_order_value=("sales", "mean"),
    total_quantity=("quantity", "sum"),
    avg_age=("age", "mean"),
    category_diversity=("category", "nunique"),
    mall_diversity=("shopping_mall", "nunique")
).reset_index()

features = ["recency", "frequency", "monetary", "avg_order_value",
            "total_quantity", "avg_age", "category_diversity", "mall_diversity"]
X = customer[features].copy()
for col in ["recency", "frequency", "monetary", "avg_order_value", "total_quantity"]:
    X[col] = np.log1p(X[col].clip(lower=0))

X_scaled = StandardScaler().fit_transform(X)
if len(customer) < 8:
    raise ValueError(f"Need at least 8 customers for k=2..7 comparison; found {len(customer)}.")

scores = []
models = {}
sample_size = min(SILHOUETTE_SAMPLE_SIZE, len(customer))
for k in range(2, 8):
    model = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=20)
    labels = model.fit_predict(X_scaled)
    models[k] = model
    scores.append({
        "k": k,
        "inertia": model.inertia_,
        "silhouette": silhouette_score(
            X_scaled, labels, sample_size=sample_size, random_state=RANDOM_STATE
        ),
        "davies_bouldin": davies_bouldin_score(X_scaled, labels),
        "calinski_harabasz": calinski_harabasz_score(X_scaled, labels)
    })

score_df = pd.DataFrame(scores)
score_df.to_csv("cluster_scores.csv", index=False)
chosen_k = int(score_df.sort_values(
    ["silhouette", "davies_bouldin"], ascending=[False, True]
).iloc[0]["k"])

customer["cluster"] = models[chosen_k].labels_
summary = customer.groupby("cluster")[features].median().round(2)
summary["customers"] = customer.groupby("cluster").size()
customer.to_csv("customer_segments.csv", index=False)
summary.to_csv("cluster_profile_summary.csv")

pca = PCA(n_components=2, random_state=RANDOM_STATE)
coords = pca.fit_transform(X_scaled)
plt.figure(figsize=(8, 5))
plt.scatter(coords[:, 0], coords[:, 1], c=customer["cluster"], cmap="tab10", s=12, alpha=0.7)
plt.xlabel("Principal component 1")
plt.ylabel("Principal component 2")
plt.title(f"Istanbul retail customer clusters (PCA projection, k={chosen_k})")
plt.tight_layout()
plt.savefig("customer_clusters_pca.png", dpi=160)
plt.close()

print(f"Valid transaction rows: {len(df):,}")
print(f"Unique customers: {len(customer):,}")
print(f"Chosen k: {chosen_k}")
print(f"Silhouette sample size: {sample_size:,}")
print("\nCluster evaluation:")
print(score_df.round(4).to_string(index=False))
print("\nCustomer cluster profiles (medians):")
print(summary.to_string())
