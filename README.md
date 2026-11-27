# Istanbul Retail Shopping Transaction Segmentation

**Student:** Aryan Nagesh  
**Course:** BCA – 5th Semester  
**Internship submission:** Naviotech Solutions  
**Category:** Clustering / Unsupervised Machine Learning

## Project overview
This project groups Istanbul retail shopping transactions into data-driven profiles using K-Means. It cleans transaction data, encodes numeric and categorical attributes, compares candidate cluster counts, and exports segment labels and cluster summaries.

## Important dataset interpretation
The source dataset describes customer_id as assigned per operation. In the analysed file, each valid row had a distinct customer ID. It is therefore treated as an operation/transaction reference, not a stable repeat-customer key. The project clusters **transactions**, not longitudinal customer histories. Conventional customer-level RFM, loyalty and churn analysis is not claimed.

## Repository structure
```text
Istanbul-Retail-Clustering/
├── README.md
├── requirements.txt
├── .gitignore
├── Istanbul_Retail_Clustering.ipynb
├── src/
│   ├── Istanbul_Retail_Clustering.py
│   └── build_submission_docs.py
├── dataset/
├── charts/
├── results/
│   ├── cluster_scores.csv
│   ├── transaction_segments.csv
│   ├── cluster_profile_summary.csv
│   ├── transaction_clusters_pca.png
│   └── cluster_size_distribution.png
├── report/
│   ├── Project_Report.md
│   ├── Project_Report_Aryan_Nagesh.pdf
│   └── Project_Report_Aryan_Nagesh.docx
└── presentation/
    ├── Presentation_Outline.md
    └── Project_Presentation_Aryan_Nagesh.pptx
```

## Dataset
Source: [Customer Shopping Dataset – Retail Sales Data](https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data)

The dataset documentation describes shopping activity across 10 Istanbul malls in 2021–2023. The model uses age, quantity, price, derived sales, gender, product category, payment method, shopping mall, invoice month and weekday.

## Installation and local run
Python 3.10+ is recommended.

```bash
pip install -r requirements.txt
```

Download the source CSV to the repository root as `customer_shopping_data.csv`, then run:

```bash
python src/Istanbul_Retail_Clustering.py
```

The report and presentation can be rebuilt from the generated results with:

```bash
python src/build_submission_docs.py
```

## Actual model result
The public source CSV was processed by GitHub Actions. The pipeline retained **99,457 valid transactions** and found **99,457 unique customer IDs**. The selected solution was **k = 2**, based on the highest sampled silhouette score among k = 2 through 7.

For k=2: inertia = 699,921.07; sampled silhouette = 0.2064; Davies–Bouldin = 1.8473; Calinski–Harabasz = 21,519.32.

Cluster 0 contains 23,845 transactions (24.0%) with median quantity 4, median unit price TL 1,500.40 and median transaction sales TL 7,502.00. Cluster 1 contains 75,612 transactions (76.0%) with median quantity 2, median unit price TL 121.98 and median transaction sales TL 300.08. The complete evaluation and profile tables are saved in `results/`.

## Methodology
1. Load and validate the source CSV.
2. Convert numeric fields and clean invalid values.
3. Derive invoice month and weekday where dates parse successfully.
4. Calculate sales as quantity × unit price.
5. Standardise numeric features and one-hot encode categorical features.
6. Fit K-Means for k values 2 through 7.
7. Compare inertia, sampled silhouette, Davies–Bouldin and Calinski–Harabasz metrics.
8. Interpret transaction profiles and export results.

## Limitations
- Customer IDs are unique per operation in this dataset version, so repeat-customer history is not available.
- These are transaction clusters, not customer loyalty or churn segments.
- K-Means is sensitive to feature selection, outliers and the chosen cluster count.
- Monetary values are in Turkish lira across multiple years; inflation may affect comparisons.

## Author
Aryan Nagesh — BCA 5th Semester
