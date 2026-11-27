# Internship Project Report
# Istanbul Retail Shopping Transaction Segmentation

**Student:** Aryan Nagesh  
**Course:** BCA – 5th Semester  
**Internship:** Naviotech Solutions  
**Project category:** Clustering / Unsupervised Machine Learning

## 1. Introduction
Retail transaction data contains details about products, prices, shopping locations and customer demographics. Analysing these records can help a retailer understand different shopping patterns. Clustering is an unsupervised machine learning technique that groups observations with similar characteristics without requiring predefined labels.

This project applies K-Means clustering to shopping transactions from the Istanbul retail dataset. The aim is to identify groups of transactions that have similar demographic, product, quantity, price, payment and mall attributes.

## 2. Problem Statement
Retailers may have thousands of transaction rows but limited visibility into the different types of shopping operations represented in the data. A single average profile does not describe every transaction. The project applies clustering to discover transaction patterns that can be interpreted and used to plan product, location and campaign decisions.

## 3. Objectives
- Understand the source dataset and its attributes.
- Clean missing and invalid transaction values.
- Engineer sales and date-related attributes.
- Encode numeric and categorical shopping features for machine learning.
- Apply K-Means for candidate cluster counts from 2 to 7.
- Evaluate candidate solutions using multiple clustering metrics.
- Summarise clusters and describe possible business applications.

## 4. Dataset Description
The project uses the public **Customer Shopping Dataset – Retail Sales Data**. Its documentation describes shopping activity at ten shopping malls in Istanbul between 2021 and 2023. Attributes include:
- `invoice_no`: invoice/operation identifier.
- `customer_id`: customer identifier assigned per operation in this dataset version.
- `gender` and `age`: demographic information recorded for a transaction.
- `category`: purchased product category.
- `quantity` and `price`: quantity of items and unit price in Turkish lira.
- `payment_method`: cash, credit card or debit card.
- `invoice_date`: date of the operation.
- `shopping_mall`: mall where the transaction was recorded.

**Important interpretation:** In the analysed source file, each valid row had a distinct customer ID. That means the ID does not provide a repeat-purchase history. Customer-level RFM frequency and recency would therefore be misleading. The analysis treats each transaction as one observation and performs transaction segmentation, not loyalty or churn segmentation.

Dataset source: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data

## 5. Tools and Technologies
Python is used with pandas and NumPy for data preparation, Matplotlib for charts, and scikit-learn for preprocessing, K-Means, PCA and evaluation metrics. GitHub Actions downloads the public source CSV, installs the dependencies, runs the Python script and commits generated result files to the repository.

## 6. Data Cleaning and Preparation
The workflow standardises column names and checks that the expected fields exist. Age, quantity and price are converted to numeric values. Rows with missing or non-positive values in these essential numeric fields are excluded. Categorical values such as gender, category, payment method and shopping mall are filled with an Unknown label when missing.

Invoice dates are parsed using mixed-format date handling. Month and weekday attributes are extracted when possible. Rows with an unparseable date are retained and assigned Unknown for these derived date fields, rather than being discarded solely because the date could not be parsed.

Sales value is calculated as quantity multiplied by unit price. This derived value provides a transaction-level measure of the recorded purchase amount.

## 7. Feature Engineering
The model uses the following features:
- Age
- Quantity
- Unit price
- Derived sales value
- Gender
- Product category
- Payment method
- Shopping mall
- Invoice month
- Invoice weekday

Numeric attributes are standardised using StandardScaler so that variables with larger numerical units do not dominate the distance calculation. Categorical attributes are converted using one-hot encoding. The customer ID and invoice number are retained as identifiers in the exported file but are not used as distance-based model features.

## 8. Clustering Methodology
K-Means is selected because it is a widely used and efficient clustering algorithm. It partitions observations into k groups by assigning each transaction to its nearest centroid and iteratively updating the centroid positions.

The workflow tests k values from 2 to 7. Each model uses a fixed random seed and multiple initialisations to improve reproducibility. Since silhouette calculation can be expensive on a large dataset, the silhouette score is calculated on a fixed random sample of up to 5,000 transactions. Inertia, Davies–Bouldin and Calinski–Harabasz metrics are calculated for the fitted model.

## 9. Model Evaluation
The project uses four internal evaluation measures:
- **Inertia:** within-cluster sum of squared distances; it generally decreases as k increases.
- **Silhouette score:** compares within-cluster cohesion with separation from other clusters; higher values are generally preferred.
- **Davies–Bouldin index:** evaluates cluster compactness and separation; lower values are generally preferred.
- **Calinski–Harabasz index:** compares between-cluster dispersion with within-cluster dispersion; higher values are generally preferred.

No single metric should be treated as a complete answer. The final k is selected by comparing these diagnostics and checking whether the resulting transaction profiles are understandable.

## 10. Results and Cluster Interpretation
The exact scores, selected k, cluster counts and profile values are generated by the repository workflow and stored in the `results/` directory. The report does not invent metric values. The cluster profile file contains numeric medians, modal categorical values and transaction counts for each cluster.

When interpreting the output, compare clusters by age, quantity, price, sales value, product category, payment method and mall. A cluster might represent transactions with higher unit prices, a particular category mix or a concentration in certain mall/payment combinations. Such descriptions must be based on the generated profile table, not inferred from cluster numbers.

## 11. Business Recommendations
After reviewing the actual profiles, a retailer may:
- Compare product categories and price bands across transaction groups.
- Review mall-level differences in transaction mix.
- Plan category-specific promotions based on observed purchase patterns.
- Compare payment-method distribution across transaction segments.
- Use cluster counts to prioritise deeper analysis of high-volume transaction types.

These recommendations describe transaction patterns. They should not be presented as customer loyalty or retention actions because the dataset version does not provide a stable repeat-customer key.

## 12. Limitations and Future Scope
The analysis is based on recorded transactions and does not represent all customer motivations or interactions. The customer ID is assigned per operation in this dataset version, so longitudinal repeat-customer analysis is not possible from this identifier. K-Means is sensitive to outliers, feature selection and the chosen value of k. Monetary comparisons across 2021–2023 may be affected by inflation.

Future work could compare hierarchical clustering, DBSCAN and Gaussian Mixture Models; perform category-level and mall-level deep dives; and use a different dataset with stable customer identifiers and repeated purchases for genuine RFM, loyalty and churn analysis.

## 13. Conclusion
This project demonstrates an end-to-end clustering workflow for Istanbul retail shopping transactions. It uses data cleaning, transaction-level feature preparation, categorical encoding, scaling, K-Means modelling, multi-metric evaluation and cluster profiling. The key methodological decision is to cluster transaction rows rather than claim repeat-customer segments when the available customer identifier is unique per operation.

## References
1. Customer Shopping Dataset – Retail Sales Data: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data
2. scikit-learn documentation: https://scikit-learn.org/stable/
3. pandas documentation: https://pandas.pydata.org/docs/
4. Diyabi et al. (2025), “Evaluating Customer Segmentation Techniques in the Retail Sector,” DOI: https://doi.org/10.9781/ijimai.2025.05.001
