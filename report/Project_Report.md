# Internship Project Report
# Istanbul Retail Shopping Transaction Segmentation

**Student:** Aryan Nagesh  
**Course:** BCA – 5th Semester  
**Internship:** Naviotech Solutions  
**Project category:** Clustering / Unsupervised Machine Learning

## 1. Introduction
Retail transaction data records products purchased, prices, quantities, shopping locations, payment methods and selected demographic attributes associated with each operation. Clustering can reveal groups of transactions with similar characteristics without requiring predefined labels.

This project applies K-Means clustering to shopping transactions from Istanbul malls. The objective is to identify transaction profiles that may support product, price-band, mall and campaign analysis.

## 2. Problem Statement and Objectives
Retailers may have thousands of transactions but limited visibility into the different types of shopping operations. The project aims to reveal these patterns by preparing transaction attributes, applying K-Means and interpreting the resulting groups.

Objectives include cleaning the dataset, deriving sales and calendar attributes, encoding numeric and categorical fields, comparing k values from 2 to 7, evaluating candidate models and making practical recommendations.

## 3. Dataset Description and Key Data Decision
The project uses the public Customer Shopping Dataset – Retail Sales Data. Its documentation describes shopping activity at ten Istanbul malls from 2021 to 2023. Fields include invoice number, customer ID, gender, age, category, quantity, unit price, payment method, invoice date and shopping mall.

The executed analysis retained **99,457 valid transactions** and counted **99,457 unique customer IDs**. The source describes customer ID as assigned per operation. Therefore, the ID is treated as an operation reference, not as a stable repeat-customer identifier. The analysis clusters transactions, not repeat-customer histories. Customer loyalty, churn or traditional customer-level RFM conclusions are not claimed.

Dataset source: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data

## 4. Tools and Technologies
Python is used with pandas and NumPy for data preparation, Matplotlib for visualisation and scikit-learn for feature transformation, K-Means, PCA and clustering metrics. GitHub Actions downloads the public CSV, installs dependencies, runs the model and saves the results and generated submission documents.

## 5. Data Cleaning and Preparation
The workflow normalises column names and validates required fields. Age, quantity and price are converted to numeric values. Rows with missing or non-positive essential numeric values are excluded. Missing gender, category, payment method and mall fields are represented as Unknown.

Invoice dates are parsed using mixed-format handling. Month and weekday are derived when possible. Otherwise valid transactions are retained with Unknown for the derived calendar fields. Sales value is calculated as quantity multiplied by unit price.

## 6. Feature Engineering and Encoding
Numeric model inputs are age, quantity, unit price and derived sales. Categorical inputs are gender, product category, payment method, shopping mall, invoice month and weekday.

Numeric features are standardised using StandardScaler. Categorical fields are transformed using one-hot encoding. Invoice number and customer ID remain in the exported file for traceability but are excluded from the model feature matrix.

## 7. K-Means Clustering
K-Means partitions observations into k groups represented by centroids. It assigns each transaction to the nearest centroid, updates the centroids and repeats until the assignments stabilise. Candidate k values from 2 to 7 were tested with a fixed random seed and multiple initialisations.

## 8. Model Evaluation
The project compares inertia, silhouette score, Davies–Bouldin index and Calinski–Harabasz index. Inertia generally decreases when k increases. Higher silhouette and Calinski–Harabasz values and lower Davies–Bouldin values are generally preferred. Silhouette was calculated on a fixed random sample of up to 5,000 transactions to limit computation.

## 9. Actual Evaluation Results
The model retained 99,457 valid transactions and selected **k = 2**. For this selected solution:
- Inertia: **699,921.07**
- Sampled silhouette: **0.2064**
- Davies–Bouldin index: **1.8473**
- Calinski–Harabasz index: **21,519.32**

The score comparison for each candidate k is saved in `results/cluster_scores.csv`.

| k | Inertia | Silhouette | Davies–Bouldin | Calinski–Harabasz |
|---:|---:|---:|---:|---:|
| 2 | 699,921.07 | 0.2064 | 1.8473 | 21,519.32 |
| 3 | 641,145.66 | 0.1188 | 2.2504 | 16,304.50 |
| 4 | 594,780.61 | 0.1156 | 2.3095 | 14,301.10 |
| 5 | 557,734.29 | 0.1090 | 2.1704 | 13,089.62 |
| 6 | 540,596.38 | 0.0958 | 2.2959 | 11,434.12 |
| 7 | 523,819.62 | 0.0953 | 2.4171 | 10,364.37 |

## 10. Cluster Profiles
Cluster 0 contains **23,845 transactions (24.0%)**. Its median quantity is 4 units, median unit price is TL 1,500.40 and median derived sales value is TL 7,502.00.

Cluster 1 contains **75,612 transactions (76.0%)**. Its median quantity is 2 units, median unit price is TL 121.98 and median derived sales value is TL 300.08.

Both clusters share the same modal gender, category, payment method, mall and invoice month in this run. Their principal differences are quantity and price/sales levels. The full numeric medians and categorical modes are in `results/cluster_profile_summary.csv`.

## 11. Visual Inspection and Interpretation
The PCA chart projects the encoded feature matrix into two dimensions for visual inspection; it does not replace the clustering model. The cluster-size chart displays the distribution of transaction counts across the selected groups.

The profiles suggest a lower-price/lower-quantity transaction group and a higher-price/higher-quantity transaction group. These labels describe transaction characteristics only; they do not imply customer loyalty or churn.

## 12. Business Recommendations
Retailers can compare product-category and price-band distributions across groups, review mall-level differences in higher-price and higher-quantity operations, and analyse payment-method patterns. Campaigns should be evaluated using controlled comparisons and measures such as transaction count, average transaction value and category mix.

These groups should not be used as repeat-customer or retention segments because a stable customer key and longitudinal purchase history are unavailable in this dataset version.

## 13. Limitations, Conclusion and References
The source data provides transaction snapshots rather than stable customer histories. K-Means is sensitive to feature design, scaling, outliers and the chosen cluster count. Monetary comparisons across 2021–2023 may be affected by inflation.

This project implements a reproducible transaction-level clustering workflow using data cleaning, feature encoding, K-Means, multi-metric evaluation and profile interpretation. Its central methodological decision is to cluster transactions rather than make unsupported claims about repeat customers.

References:
1. Customer Shopping Dataset – Retail Sales Data: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data
2. scikit-learn documentation: https://scikit-learn.org/stable/
3. pandas documentation: https://pandas.pydata.org/docs/
4. Diyabi et al. (2025), DOI: https://doi.org/10.9781/ijimai.2025.05.001
