# Istanbul Retail Shopping Transaction Segmentation
# Student: Aryan Nagesh | BCA 5th Semester | Naviotech Solutions
#
# Important data note:
# In the source data, customer_id is assigned per operation rather than being a
# stable repeat-customer key. Therefore, each valid transaction is treated as
# one observation; conventional customer-level RFM is not used.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from sklearn.decomposition import PCA

DATA_PATH = "customer_shopping_data.csv"
RANDOM_STATE = 42
SILHOUETTE_SAMPLE_SIZE = 5000

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower()

required = ["invoice_no", "customer_id", "gender", "age", "category",
            "quantity", "price", "payment_method", "invoice_date", "shopping_mall"]
missing = sorted(set(required) - set(df.columns))
if missing:
    raise ValueError(f"Missing expected columns: {missing}")

for col in ["age", "quantity", "price"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Parse mixed date formats without discarding otherwise valid shopping rows.
dates = pd.to_datetime(df["invoice_date"], errors="coerce", format="mixed", dayfirst=True)
df["invoice_month"] = dates.dt.month.map(lambda x: f"M{x:02d}" if pd.notna(x) else "Unknown")
df["invoice_weekday"] = dates.dt.day_name().fillna("Unknown")

df = df.dropna(subset=["age", "quantity", "price"])
df = df[(df["age"] > 0) & (df["quantity"] > 0) & (df["price"] > 0)].copy()
if df.empty:
    raise ValueError("No valid transactions remain after cleaning.")

for col in ["gender", "category", "payment_method", "shopping_mall"]:
    df[col] = df[col].fillna("Unknown").astype(str).str.strip()
df["sales"] = df["quantity"] * df["price"]

numeric_features = ["age", "quantity", "price", "sales"]
categorical_features = [
    "gender", "category", "payment_method", "shopping_mall",
    "invoice_month", "invoice_weekday"
]
features = numeric_features + categorical_features

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", StandardScaler(), numeric_features),
        ("categorical", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical_features)
    ],
    remainder="drop",
    sparse_threshold=0
)
X_scaled = preprocessor.fit_transform(df[features])

if len(df) < 8:
    raise ValueError(f"Need at least 8 valid transactions to compare k=2..7; found {len(df)}.")

scores = []
models = {}
sample_size = min(SILHOUETTE_SAMPLE_SIZE, len(df))
for k in range(2, 8):
    model = KMeans(n_clusters=k, random_state=RANDOM_STATE, n_init=10)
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

df["cluster"] = models[chosen_k].labels_
summary_numeric = df.groupby("cluster")[numeric_features].median().round(2)
summary_categorical = df.groupby("cluster")[categorical_features].agg(
    lambda values: values.mode().iloc[0] if not values.mode().empty else "Unknown"
)
summary = summary_numeric.join(summary_categorical)
summary["transactions"] = df.groupby("cluster").size()
summary.to_csv("cluster_profile_summary.csv")
df.to_csv("transaction_segments.csv", index=False)

# PCA projection of all encoded transaction rows for visual inspection.
coords = PCA(n_components=2, random_state=RANDOM_STATE).fit_transform(X_scaled)
plt.figure(figsize=(8, 5))
plt.scatter(coords[:, 0], coords[:, 1], c=df["cluster"], cmap="tab10", s=7, alpha=0.55)
plt.xlabel("Principal component 1")
plt.ylabel("Principal component 2")
plt.title(f"Istanbul retail transaction clusters (PCA, k={chosen_k})")
plt.tight_layout()
plt.savefig("transaction_clusters_pca.png", dpi=160)
plt.close()

counts = df["cluster"].value_counts().sort_index()
plt.figure(figsize=(7, 4))
plt.bar(counts.index.astype(str), counts.values)
plt.xlabel("Cluster")
plt.ylabel("Number of transactions")
plt.title("Transaction count by cluster")
plt.tight_layout()
plt.savefig("cluster_size_distribution.png", dpi=160)
plt.close()

print(f"Valid transaction rows: {len(df):,}")
print(f"Unique customer IDs in valid rows: {df['customer_id'].nunique():,}")
print(f"Chosen k: {chosen_k}")
print(f"Silhouette sample size: {sample_size:,}")
print("\nCluster evaluation:")
print(score_df.round(4).to_string(index=False))
print("\nTransaction cluster profiles (medians / modes):")
print(summary.to_string())
