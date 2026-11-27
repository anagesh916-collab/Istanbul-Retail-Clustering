# Istanbul Retail Customer Segmentation

**Student:** Aryan Nagesh  
**Course:** BCA – 5th Semester  
**Internship submission:** Naviotech Solutions  
**Category:** Clustering / Unsupervised Machine Learning

## Project overview
This project explores customer segmentation using retail transaction data. It cleans transaction records, aggregates them into customer-level behavioural features, scales the features, applies K-Means clustering, compares candidate cluster counts and exports segment profiles.

## Objectives
- Understand customer purchase behaviour.
- Clean and prepare transaction-level data.
- Engineer Recency, Frequency, Monetary (RFM) and additional customer features.
- Evaluate K-Means models using multiple metrics.
- Interpret segments and suggest possible business actions.

## Repository structure
```text
Istanbul-Retail-Clustering/
├── README.md
├── requirements.txt
├── src/
│   └── Istanbul_Retail_Clustering.py
├── dataset/
│   └── README.md
├── results/
│   └── README.md
├── charts/
│   └── README.md
├── report/
│   └── README.md
└── presentation/
    └── README.md
```

## Dataset
The script expects `customer_shopping_data.csv` in the repository root. The dataset itself is not included. Download it from the dataset source and add it locally:

- Source: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data

Expected columns: `invoice_no`, `customer_id`, `age`, `category`, `quantity`, `price`, `invoice_date`, and `shopping_mall`. Additional fields such as gender and payment method may also be present. Verify the exact CSV schema before running.

## Installation
Python 3.10+ is recommended.

```bash
pip install -r requirements.txt
```

## Run
After placing `customer_shopping_data.csv` in the root folder:

```bash
python src/Istanbul_Retail_Clustering.py
```

Outputs:
- `cluster_scores.csv`
- `customer_segments.csv`
- `cluster_profile_summary.csv`
- `customer_clusters_pca.png`

## Methodology
1. Load and validate data.
2. Parse dates and clean essential numeric values.
3. Calculate line sales as quantity × price.
4. Aggregate transactions to one row per customer.
5. Transform skewed metrics and standardise features.
6. Fit K-Means models for k values 2 through 7.
7. Compare inertia, silhouette, Davies–Bouldin and Calinski–Harabasz scores.
8. Review customer profiles and export segment labels.

## Important results note
No actual clustering metrics or segment counts are claimed here because the original CSV has not been provided and run in this workspace. Results should be generated from the genuine dataset. Any example charts in the presentation/report are illustrative, not measured output.

## Limitations
- Transaction data does not capture every interaction or customer motivation.
- Monetary comparisons over multiple years can be influenced by inflation.
- K-Means is sensitive to scaling, outliers and feature selection.
- Segment names should be based on actual cluster profiles, not cluster IDs.

## Author
Aryan Nagesh — BCA 5th Semester
