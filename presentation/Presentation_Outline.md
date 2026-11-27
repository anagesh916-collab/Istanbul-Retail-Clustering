# Presentation Outline — Istanbul Retail Shopping Transaction Segmentation
**Aryan Nagesh | BCA 5th Semester | Naviotech Solutions**

1. **Title** — Istanbul Retail Shopping Transaction Segmentation.
2. **Introduction** — Retail transactions contain product, price, location and demographic attributes; clustering can expose similar shopping patterns.
3. **Problem Statement & Objectives** — Understand transaction types and create interpretable groups from unsupervised learning.
4. **Dataset Description** — Istanbul shopping mall dataset, documented for 2021–2023; invoice, customer ID, gender, age, category, quantity, price, payment, date and mall.
5. **Important Data Note** — Customer ID is assigned per operation in this dataset version; it is not a repeat-customer key. Each transaction is treated as one observation.
6. **Tools & Technologies** — Python, pandas, NumPy, Matplotlib, scikit-learn and GitHub Actions.
7. **Data Cleaning** — Numeric validation, categorical missing-value handling, mixed date parsing and derived sales amount.
8. **Feature Engineering** — Age, quantity, price, sales, gender, category, payment method, shopping mall, month and weekday.
9. **Preprocessing** — StandardScaler for numeric features and one-hot encoding for categorical variables.
10. **K-Means Clustering** — Centroids, nearest-centroid assignment and iterative updates; test k=2 through 7.
11. **Model Evaluation** — Inertia, sampled silhouette, Davies–Bouldin and Calinski–Harabasz metrics.
12. **Results & Profiles** — Show the actual metric table, cluster counts, medians and modal categories generated in the results folder.
13. **Business Recommendations** — Interpret transaction groups for category, price-band, mall and payment planning; do not claim loyalty/churn segments.
14. **Limitations & Conclusion** — Transaction-level scope, no longitudinal customer ID, model limitations and future scope.

**Results note:** Use the real files in the repository's `results/` directory; do not substitute illustrative charts or assumed metric values.
