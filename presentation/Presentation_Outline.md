# Presentation Outline — Istanbul Retail Shopping Transaction Segmentation
**Aryan Nagesh | BCA 5th Semester | Naviotech Solutions**

1. **Title** — Istanbul Retail Shopping Transaction Segmentation.
2. **Introduction** — Retail transactions carry information about product choice, quantity, price, mall, payment and demographics.
3. **Problem Statement & Objectives** — Use clustering to discover similar shopping operations from transaction data.
4. **Dataset & Key Data Decision** — 99,457 valid transactions, 99,457 unique customer IDs; customer ID is assigned per operation, so the model segments transactions rather than repeat customers.
5. **Tools & Technologies** — Python, pandas, NumPy, Matplotlib, scikit-learn and GitHub Actions.
6. **Data Cleaning** — Numeric validation, Unknown labels for missing categories, mixed date parsing and sales calculation.
7. **Feature Engineering** — Age, quantity, price, sales, gender, category, payment method, shopping mall, month and weekday.
8. **Preprocessing** — StandardScaler for numeric fields and one-hot encoding for categorical fields.
9. **K-Means Clustering** — Compare k=2 through k=7 using multiple initialisations.
10. **Model Evaluation** — Inertia, sampled silhouette, Davies–Bouldin and Calinski–Harabasz.
11. **Actual Results** — k=2 selected; inertia 699,921.07; silhouette 0.2064; Davies–Bouldin 1.8473; Calinski–Harabasz 21,519.32.
12. **Cluster Profiles** — Cluster 0: 23,845 transactions (24.0%), median quantity 4, median price TL 1,500.40, median sales TL 7,502.00. Cluster 1: 75,612 transactions (76.0%), median quantity 2, median price TL 121.98, median sales TL 300.08.
13. **Business Recommendations & Limitations** — Compare product categories, price bands, malls and payment patterns. Do not claim loyalty/churn segments.
14. **Conclusion & References** — Reproducible transaction-level clustering; dataset source and technical documentation.

The final PDF, Word report, PowerPoint and measured result files are available in the repository.
