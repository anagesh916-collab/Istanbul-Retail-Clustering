# Istanbul Retail Customer Segmentation
**Internship Project Report | Aryan Nagesh | BCA 5th Semester | Naviotech Solutions**

## 1. Introduction
Retailers serve customers with different budgets, interests and shopping habits. Customer segmentation groups shoppers who exhibit similar patterns and gives businesses a structured way to plan relevant communication, loyalty activities and retention campaigns. This project applies unsupervised machine learning to transaction-level shopping records associated with Istanbul malls.

## 2. Problem Statement
A retailer may have many invoices but no clear view of the different customer behaviours represented by those records. Campaigns designed for one average customer may be irrelevant to many shoppers. The project turns transaction histories into customer-level behavioural profiles and groups similar profiles through clustering.

## 3. Objectives
- Explore the retail transaction data and validate its quality.
- Clean essential fields and create a transaction sales measure.
- Aggregate records to one row per customer.
- Engineer RFM (Recency, Frequency, Monetary) and additional behavioural features.
- Apply K-Means clustering and compare candidate values of k.
- Interpret the resulting profiles and outline suitable business actions.

## 4. Dataset Description
The project uses the publicly described Customer Shopping Dataset – Retail Sales Data. The dataset describes shopping activity at Istanbul shopping malls and contains fields such as invoice number, customer ID, gender, age, product category, quantity, price, payment method, invoice date and shopping mall. The documented period is 2021–2023. The original CSV is not included in this repository; the user must download it from the linked dataset source and verify its exact schema.

Dataset source: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data

## 5. Tools and Technologies
Python is used with pandas and NumPy for data processing, Matplotlib for visualisation, and scikit-learn for feature scaling, K-Means, PCA and internal clustering metrics. The workflow can be run from a local Python environment or Jupyter/Google Colab.

## 6. Data Cleaning
The pipeline standardises column names, checks required columns, parses invoice dates and converts age, quantity and price to numeric values. Rows missing essential fields are removed from the analysis. Records with non-positive age, quantity or price are filtered. A derived sales value is calculated as quantity multiplied by price. Duplicate and cancellation handling should be reviewed against the exact source file and documented before final analysis.

## 7. Feature Engineering
Transactions are aggregated by customer ID. Features include:
- **Recency:** days since the customer's latest recorded purchase.
- **Frequency:** number of distinct invoices.
- **Monetary:** total observed sales value.
- **Average order value proxy:** mean transaction-line sales, not necessarily full basket-level invoice value.
- **Total quantity:** sum of units purchased.
- **Average age:** mean recorded age.
- **Category diversity:** number of unique product categories.
- **Mall diversity:** number of unique malls represented.

## 8. Clustering Method
K-Means is used to partition customer profiles into k groups by distance from cluster centroids. Behavioural variables that may be highly skewed are transformed using log1p, then all selected numerical features are standardised with StandardScaler. Candidate values of k from 2 through 7 are compared. The final choice should combine numerical diagnostics and business interpretability.

## 9. Model Evaluation
The code calculates inertia (within-cluster sum of squared distances), silhouette score, Davies–Bouldin index and Calinski–Harabasz score. In general, higher silhouette and Calinski–Harabasz values and lower Davies–Bouldin values are preferred. The elbow method is a visual aid, not a definitive selection rule. PCA is used to project the scaled feature matrix to two dimensions for visual inspection.

## 10. Results and Interpretation
The actual cluster count, score values and segment sizes must be obtained by running the pipeline against the original CSV. This repository does not claim measured clustering metrics before that execution. After running, review `cluster_scores.csv`, `customer_segments.csv` and `cluster_profile_summary.csv`. Possible profile labels include loyal/high-value, promising, occasional and at-risk, but these labels should only be applied when supported by the actual medians and customer counts.

## 11. Business Recommendations
- Loyal/high-value customers: consider loyalty benefits, early access and relevant rewards.
- At-risk customers: consider carefully timed win-back messages and feedback requests.
- Promising customers: introduce relevant categories and explain loyalty benefits.
- Occasional customers: test useful bundles and clear value offers.
Campaigns should be tested against a control group and measured using conversion, repeat purchase and average order value. Customer data should be handled responsibly.

## 12. Limitations and Future Scope
The dataset represents recorded transactions rather than all customer interactions. Monetary comparisons over multiple years may be affected by inflation. K-Means is sensitive to scaling, outliers and feature selection, and its clusters are descriptive rather than causal. Future work can compare hierarchical clustering, DBSCAN and Gaussian Mixture Models, consider basket-level features, validate segments on a later period and monitor segment stability.

## 13. Conclusion
This project provides a reproducible workflow for understanding customer patterns in Istanbul retail transaction data. The essential steps are data validation, customer-level feature engineering, scaling, K-Means clustering, multi-metric evaluation and careful interpretation. Business conclusions should be based on the genuine model output rather than illustrative examples.

## References
1. Customer Shopping Dataset – Retail Sales Data: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data
2. Diyabi et al. (2025), “Evaluating Customer Segmentation Techniques in the Retail Sector,” DOI: https://doi.org/10.9781/ijimai.2025.05.001
3. scikit-learn documentation: https://scikit-learn.org/stable/
4. pandas documentation: https://pandas.pydata.org/docs/
