from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor as DocRGB
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, KeepTogether
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PptRGB
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(".")
RESULTS = ROOT / "results"
REPORT = ROOT / "report"
PRESENTATION = ROOT / "presentation"
REPORT.mkdir(exist_ok=True)
PRESENTATION.mkdir(exist_ok=True)

scores = pd.read_csv(RESULTS / "cluster_scores.csv")
profiles = pd.read_csv(RESULTS / "cluster_profile_summary.csv").set_index("cluster")
segments = pd.read_csv(RESULTS / "transaction_segments.csv")
n_rows = len(segments)
n_ids = segments["customer_id"].nunique()
chosen_k = int(scores.sort_values(["silhouette", "davies_bouldin"], ascending=[False, True]).iloc[0]["k"])
best = scores.loc[scores["k"] == chosen_k].iloc[0]

def fmt(value, digits=2):
    try:
        return f"{float(value):,.{digits}f}"
    except Exception:
        return str(value)

profile_rows = []
for cluster_id, row in profiles.iterrows():
    profile_rows.append({
        "cluster": int(cluster_id),
        "transactions": int(row["transactions"]),
        "share": int(row["transactions"]) / n_rows * 100,
        "age": row["age"],
        "quantity": row["quantity"],
        "price": row["price"],
        "sales": row["sales"],
        "gender": row["gender"],
        "category": row["category"],
        "payment_method": row["payment_method"],
        "shopping_mall": row["shopping_mall"],
        "invoice_month": row["invoice_month"],
        "invoice_weekday": row["invoice_weekday"]
    })

cluster0 = next((p for p in profile_rows if p["cluster"] == 0), profile_rows[0])
cluster1 = next((p for p in profile_rows if p["cluster"] == 1), profile_rows[-1])

sections = [
("1. Introduction", [
"Retail transaction data records the products purchased, prices, quantities, shopping locations, payment methods and selected demographic attributes associated with each operation. Looking across these records can help a retailer understand different patterns in shopping activity.",
"This project applies unsupervised machine learning to group Istanbul shopping transactions with similar characteristics. K-Means clustering is used to discover transaction profiles without predefined labels. The project follows a reproducible process covering data validation, feature preparation, clustering, evaluation and business interpretation.",
"The purpose is descriptive: clusters summarise patterns in the dataset. They do not prove why a shopper made a purchase or predict future behaviour."
]),
("2. Problem Statement and Objectives", [
"Retailers may hold thousands of transaction rows but have limited visibility into the different types of shopping operations represented in their data. A single average transaction profile cannot describe every product category, price band, quantity, mall or payment combination.",
"The project aims to identify groups of transactions with similar demographic, product and shopping attributes. The resulting groups can support deeper category, location and campaign analysis.",
"Objectives: inspect and clean the dataset; engineer sales and calendar attributes; encode numeric and categorical fields; apply K-Means to candidate cluster counts; compare models with multiple internal metrics; summarise the cluster profiles; and outline responsible business applications."
]),
("3. Dataset Description and Key Data Decision", [
"The project uses the public Customer Shopping Dataset – Retail Sales Data. The dataset documentation describes shopping activity at ten Istanbul shopping malls from 2021 to 2023. Attributes include invoice number, customer ID, gender, age, product category, quantity, unit price, payment method, invoice date and shopping mall.",
f"The executed analysis retained {n_rows:,} valid transactions. There were {n_ids:,} unique customer IDs among those rows. The source dataset describes the customer ID as assigned per operation; in the analysed file, the ID is unique per valid transaction.",
"Important modelling decision: a stable repeat-customer key is not available in this dataset version. Conventional customer-level RFM frequency and recency would therefore be misleading. The model treats each shopping transaction as one observation and performs transaction segmentation, not customer loyalty or churn segmentation.",
"Source: https://github.com/Elma-dev/Customer_Shopping_Dataset-_Retail_Sales_Data"
]),
("4. Tools and Technologies", [
"Python provides the main programming environment. pandas is used for CSV loading, cleaning, grouping and summary tables. NumPy supports numerical transformations. Matplotlib creates the PCA and cluster-size charts.",
"scikit-learn provides StandardScaler, OneHotEncoder, KMeans, PCA and the internal clustering evaluation metrics. Jupyter Notebook or a local Python environment can be used for exploration and re-running the pipeline.",
"GitHub Actions downloads the public CSV, installs the dependencies, executes the model and commits generated result files to the public repository. The source CSV is downloaded during the workflow and is not committed to the project repository."
]),
("5. Data Cleaning and Preparation", [
"The pipeline normalises column names and verifies that the expected data fields exist. Age, quantity and price are converted to numeric values. Rows with missing or non-positive essential numeric values are excluded from modelling.",
"Gender, product category, payment method and shopping mall are cleaned as categorical values. Missing categorical values are represented by an Unknown category rather than silently discarded.",
"Invoice dates are parsed using mixed-format handling. Month and weekday are derived where parsing succeeds. If a date cannot be parsed, the otherwise valid transaction is retained and the derived calendar fields are labelled Unknown.",
"Sales value is calculated as quantity multiplied by unit price. The derived sales field represents the recorded transaction line value used by the model."
]),
("6. Feature Engineering and Encoding", [
"The transaction model uses age, quantity, unit price and derived sales as numeric inputs. It also uses gender, product category, payment method, shopping mall, invoice month and weekday as categorical inputs.",
"Numeric attributes are standardised with StandardScaler so that features measured in larger units do not dominate the distance calculation. Categorical fields are transformed using one-hot encoding, which represents each category as a binary indicator.",
"Invoice number and customer ID are retained in the exported transaction-segment file for traceability but are not used as distance-based model features. This prevents unique identifiers from creating artificial distances."
]),
("7. K-Means Clustering", [
"K-Means partitions observations into k groups represented by centroids. It begins with k initial centroids, assigns each transaction to its nearest centroid, recalculates the centroids and repeats until the assignments stabilise.",
"The project evaluates k values from 2 through 7. A fixed random seed and multiple initialisations are used for reproducibility. K-Means is efficient for this size of dataset, but the result can depend on feature choice, scaling, outliers and the selected number of clusters.",
"Because cluster numbers are arbitrary identifiers, cluster 0 is not inherently better or more valuable than cluster 1. Interpretation must come from the actual profile statistics."
]),
("8. Model Evaluation Metrics", [
"Inertia is the within-cluster sum of squared distances. It usually decreases as more clusters are added, so it is useful for an elbow-style comparison but is not sufficient by itself.",
"Silhouette score compares the cohesion of a point within its assigned cluster with its separation from other clusters. Higher values generally indicate better separation. To reduce computation on the full transaction set, silhouette is calculated on a fixed random sample of up to 5,000 records.",
"Davies–Bouldin index summarises cluster compactness and separation, with lower values generally preferred. Calinski–Harabasz compares between-cluster dispersion with within-cluster dispersion, with higher values generally preferred.",
"The chosen k is determined by comparing these diagnostics together and then checking whether the profile descriptions make practical sense."
]),
("9. Actual Evaluation Results", [
f"The pipeline evaluated k values from 2 to 7 on {n_rows:,} valid transactions. The selected solution was k = {chosen_k}, based on the highest sampled silhouette score and the accompanying internal metrics.",
f"For k = {chosen_k}, inertia was {fmt(best['inertia'], 2)}, sampled silhouette was {fmt(best['silhouette'], 4)}, Davies–Bouldin index was {fmt(best['davies_bouldin'], 4)}, and Calinski–Harabasz index was {fmt(best['calinski_harabasz'], 2)}.",
"The full comparison table is included below. In this run, k=2 had the highest silhouette and Calinski–Harabasz values and the lowest Davies–Bouldin index among the tested candidate values. Inertia continued to decline with increasing k, as expected."
]),
("10. Cluster Profiles", [
f"Cluster 0 contains {cluster0['transactions']:,} transactions ({cluster0['share']:.1f}% of the valid records). Its median quantity is {fmt(cluster0['quantity'], 0)} units, median unit price is TL {fmt(cluster0['price'])}, and median derived sales value is TL {fmt(cluster0['sales'])}.",
f"Cluster 1 contains {cluster1['transactions']:,} transactions ({cluster1['share']:.1f}% of the valid records). Its median quantity is {fmt(cluster1['quantity'], 0)} units, median unit price is TL {fmt(cluster1['price'])}, and median derived sales value is TL {fmt(cluster1['sales'])}.",
"Both clusters share the same most frequent gender, product category, payment method, shopping mall and invoice month in this run. Their profiles differ most clearly in quantity and price/sales levels. Review the exported profile table for every numeric median and categorical mode."
]),
("11. Visual Inspection and Interpretation", [
"The PCA chart projects the encoded feature matrix into two dimensions for visual inspection. PCA is a display aid; it does not replace the clustering model and the plotted axes are combinations of the original features.",
"The cluster-size chart shows the number of transactions assigned to each cluster. It provides a quick view of the relative size of each transaction group.",
"The profiles suggest a lower-price/lower-quantity transaction group and a higher-price/higher-quantity transaction group. These labels describe transaction patterns only. They should not be interpreted as repeat-customer segments, loyal customers or churn risk."
]),
("12. Business Recommendations", [
"Retailers can compare product-category and price-band distributions across the transaction groups to understand which types of shopping operations contribute to each cluster.",
"Mall-level analysis can help identify whether higher-price or higher-quantity transactions are concentrated in particular locations. Payment-method summaries can help guide operational or promotional planning.",
"Promotions can be designed around product and transaction characteristics, then evaluated with a controlled comparison. Monitor transaction count, average basket value and category mix before and after a campaign.",
"Do not use these clusters as evidence of individual loyalty, retention or lifetime value. Those questions require a stable customer key and multiple purchases over time."
]),
("13. Limitations, Conclusion and References", [
"The dataset provides transaction snapshots rather than a longitudinal customer history. In this version, the customer ID is unique per operation, so the project cannot measure repeat purchase frequency or recency for identified individuals. Transaction data also does not capture all customer motivations or interactions.",
"K-Means is sensitive to feature selection, scaling and outliers. Internal metrics are useful diagnostics but do not prove that the clusters are commercially optimal. Monetary values are in Turkish lira and span multiple years, so inflation may influence cross-year comparisons.",
"Conclusion: this project implements a complete transaction-level clustering workflow for Istanbul retail data. It combines data cleaning, numeric scaling, categorical encoding, K-Means, multi-metric evaluation and profile interpretation. The key methodological choice is to cluster transactions rather than claim repeat-customer groups when the source identifier does not support that analysis.",
"References: Customer Shopping Dataset – Retail Sales Data (GitHub); scikit-learn documentation (https://scikit-learn.org/stable/); pandas documentation (https://pandas.pydata.org/docs/); Diyabi et al. (2025), DOI: 10.9781/ijimai.2025.05.001."
])
]

# ---------------- DOCX ----------------
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.65); sec.bottom_margin = Inches(0.65)
sec.left_margin = Inches(0.75); sec.right_margin = Inches(0.75)
styles = doc.styles
styles["Normal"].font.name = "Calibri"
styles["Normal"].font.size = Pt(9.5)
styles["Normal"].paragraph_format.space_after = Pt(4)
styles["Normal"].paragraph_format.line_spacing = 1.05

def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), fill); tcPr.append(shd)

def doc_table(headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Light Shading Accent 1"
    for i,h in enumerate(headers):
        cell = table.rows[0].cells[i]; cell.text = str(h); shade_cell(cell, "D9EAF7")
        for run in cell.paragraphs[0].runs:
            run.bold = True; run.font.size = Pt(8)
    for row in rows:
        cells = table.add_row().cells
        for i,val in enumerate(row):
            cells[i].text = str(val)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cells[i].paragraphs:
                for run in p.runs: run.font.size = Pt(7.5)
    return table

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("INTERNSHIP PROJECT REPORT"); r.bold = True; r.font.size = Pt(25); r.font.color.rgb = DocRGB(35,91,145)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("ISTANBUL RETAIL\nSHOPPING TRANSACTION SEGMENTATION"); r.bold = True; r.font.size = Pt(19)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("\nClustering using Unsupervised Machine Learning\n"); r.italic = True; r.font.size = Pt(14)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("\nSubmitted by\n").bold = True
p.add_run("Aryan Nagesh\nBCA – 5th Semester\n\nInternship Submission\nNaviotech Solutions\n\nNovember 2026")
doc.add_page_break()

doc.add_heading("Table of Contents", 0)
for title, _ in sections:
    doc.add_paragraph(title)
doc.add_paragraph("Appendix: model output files are available in the repository results/ folder.")
doc.add_page_break()

for idx, (title, paras) in enumerate(sections):
    doc.add_heading(title, level=1)
    for para in paras:
        doc.add_paragraph(para)
    if idx == 8:
        doc.add_paragraph("Candidate k comparison:")
        doc_table(
            ["k", "Inertia", "Silhouette", "Davies-Bouldin", "Calinski-Harabasz"],
            [[int(r.k), fmt(r.inertia,1), fmt(r.silhouette,4), fmt(r.davies_bouldin,4), fmt(r.calinski_harabasz,1)]
             for r in scores.itertuples()]
        )
    if idx == 9:
        doc.add_paragraph("Cluster profile summary:")
        doc_table(
            ["Cluster", "Transactions", "Median qty", "Median price (TL)", "Median sales (TL)", "Category mode"],
            [[p["cluster"], f'{p["transactions"]:,}', fmt(p["quantity"],0), fmt(p["price"]), fmt(p["sales"]), p["category"]]
             for p in profile_rows]
        )
    if idx == 10:
        for img in [RESULTS/"cluster_size_distribution.png", RESULTS/"transaction_clusters_pca.png"]:
            if img.exists():
                doc.add_picture(str(img), width=Inches(5.8))
                cap = doc.add_paragraph(img.name); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if idx < len(sections)-1:
        doc.add_page_break()

docx_path = REPORT / "Project_Report_Aryan_Nagesh.docx"
doc.save(docx_path)

# ---------------- PDF ----------------
ss = getSampleStyleSheet()
ss.add(ParagraphStyle(name="CoverTitleX", parent=ss["Title"], fontSize=23, leading=28, textColor=colors.HexColor("#235B91"), alignment=TA_CENTER, spaceAfter=16))
ss.add(ParagraphStyle(name="SectionX", parent=ss["Heading1"], fontSize=15, leading=18, textColor=colors.HexColor("#235B91"), spaceAfter=8))
ss.add(ParagraphStyle(name="BodyX", parent=ss["BodyText"], fontSize=8.8, leading=12, spaceAfter=6))
ss.add(ParagraphStyle(name="SmallX", parent=ss["BodyText"], fontSize=7.3, leading=9, spaceAfter=3))
story = [Spacer(1,42*mm), Paragraph("INTERNSHIP PROJECT REPORT", ss["CoverTitleX"]),
         Paragraph("ISTANBUL RETAIL<br/>SHOPPING TRANSACTION SEGMENTATION", ss["CoverTitleX"]),
         Paragraph("<i>Clustering using Unsupervised Machine Learning</i>", ss["Heading2"]),
         Spacer(1,18*mm),
         Paragraph("<b>Submitted by</b><br/>Aryan Nagesh<br/>BCA – 5th Semester<br/><br/>Internship Submission<br/>Naviotech Solutions<br/><br/>November 2026", ss["BodyX"]),
         PageBreak(), Paragraph("Table of Contents", ss["SectionX"])]
for title, _ in sections:
    story.append(Paragraph(title, ss["BodyX"]))
story.append(Paragraph("Appendix: model output files are available in the repository results/ folder.", ss["BodyX"]))
story.append(PageBreak())

def pdf_table(headers, rows, widths=None):
    data = [[Paragraph(str(x), ss["SmallX"]) for x in headers]]
    for row in rows:
        data.append([Paragraph(str(x), ss["SmallX"]) for x in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#D9EAF7")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.HexColor("#183B5B")),
        ("GRID",(0,0),(-1,-1),0.35,colors.HexColor("#B7C7D6")),
        ("VALIGN",(0,0),(-1,-1),"TOP"),
        ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),
        ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4)
    ]))
    return t

for idx, (title, paras) in enumerate(sections):
    story.append(Paragraph(title, ss["SectionX"]))
    for para in paras:
        story.append(Paragraph(para.replace("&","&amp;"), ss["BodyX"]))
    if idx == 8:
        story.append(Spacer(1,3*mm))
        story.append(pdf_table(
            ["k","Inertia","Silhouette","Davies-Bouldin","Calinski-Harabasz"],
            [[int(r.k),fmt(r.inertia,1),fmt(r.silhouette,4),fmt(r.davies_bouldin,4),fmt(r.calinski_harabasz,1)] for r in scores.itertuples()],
            [12*mm,32*mm,25*mm,35*mm,38*mm]
        ))
    if idx == 9:
        story.append(pdf_table(
            ["Cluster","Transactions","Median qty","Median price TL","Median sales TL","Category"],
            [[p["cluster"],f'{p["transactions"]:,}',fmt(p["quantity"],0),fmt(p["price"]),fmt(p["sales"]),p["category"]] for p in profile_rows],
            [15*mm,24*mm,22*mm,28*mm,28*mm,24*mm]
        ))
    if idx == 10:
        for img in [RESULTS/"cluster_size_distribution.png", RESULTS/"transaction_clusters_pca.png"]:
            if img.exists():
                story.append(Spacer(1,3*mm))
                story.append(Image(str(img), width=150*mm, height=85*mm))
                story.append(Paragraph(img.name, ss["SmallX"]))
    if idx < len(sections)-1:
        story.append(PageBreak())

pdf_path = REPORT / "Project_Report_Aryan_Nagesh.pdf"
def footer(canvas, doc_):
    canvas.saveState()
    canvas.setFont("Helvetica",7.5); canvas.setFillColor(colors.grey)
    canvas.drawString(16*mm,9*mm,"Istanbul Retail Transaction Segmentation | Aryan Nagesh")
    canvas.drawRightString(194*mm,9*mm,f"Page {doc_.page}")
    canvas.restoreState()
SimpleDocTemplate(str(pdf_path), pagesize=A4, rightMargin=15*mm, leftMargin=15*mm, topMargin=14*mm, bottomMargin=15*mm).build(story, onFirstPage=footer, onLaterPages=footer)

# ---------------- PPTX ----------------
prs = Presentation()
prs.slide_width = PInches(13.333); prs.slide_height = PInches(7.5)
BLUE = PptRGB(35,91,145); LIGHT = PptRGB(225,238,249); DARK = PptRGB(40,50,62)
GREY = PptRGB(95,105,115); BG = PptRGB(250,251,253); TEAL = PptRGB(54,145,145); WHITE = PptRGB(255,255,255)

def rect(slide, x,y,w,h, fill, rounded=False):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
                                PInches(x),PInches(y),PInches(w),PInches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill; sh.line.fill.background()
    return sh

def tx(slide, text, x,y,w,h, size=17, color=DARK, bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(PInches(x),PInches(y),PInches(w),PInches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left=PInches(.04); tf.margin_right=PInches(.04); tf.margin_top=PInches(.03); tf.margin_bottom=PInches(.03)
    p=tf.paragraphs[0]; p.alignment=align
    r=p.add_run(); r.text=str(text); r.font.name="Aptos"; r.font.size=PPt(size); r.font.bold=bold; r.font.color.rgb=color
    return box

def slide(title, section, number, bullets=None):
    s=prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb=BG
    rect(s,0,0,13.333,.12,BLUE)
    tx(s,section.upper(),.65,.32,11,.22,9,TEAL,True)
    tx(s,title,.65,.68,12,.55,26,BLUE,True)
    rect(s,.65,1.36,.75,.045,TEAL)
    tx(s,"Naviotech Solutions | Aryan Nagesh",.65,7.12,7,.18,8,GREY)
    tx(s,str(number),12.25,7.1,.35,.2,9,GREY,False,PP_ALIGN.RIGHT)
    if bullets:
        for i,b in enumerate(bullets):
            yy=1.75+i*.82
            rect(s,.9,yy+.1,.12,.12,TEAL,True)
            tx(s,b,1.2,yy,11.2,.66,16,DARK)
    return s

# Cover
s=prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=BG
rect(s,0,0,13.333,.16,BLUE); rect(s,.85,1.0,.12,4.8,TEAL)
tx(s,"INTERNSHIP PROJECT",1.25,1.2,5,.3,12,TEAL,True)
tx(s,"ISTANBUL RETAIL\nSHOPPING TRANSACTION SEGMENTATION",1.2,1.8,10.8,1.4,30,BLUE,True)
tx(s,"Clustering using Unsupervised Machine Learning",1.25,3.45,9,.4,18,GREY)
rect(s,1.25,4.35,10.4,.02,LIGHT)
tx(s,"Submitted by: Aryan Nagesh",1.25,4.75,5,.35,16,DARK,True)
tx(s,"BCA 5th Semester | Naviotech Solutions",1.25,5.2,7,.3,13,GREY)
tx(s,"November 2026",1.25,6.35,4,.25,10,GREY)

slide("Introduction","01 | Overview",2,[
"Retail transactions contain information about product choice, quantity, price, mall, payment method and recorded demographics.",
"Clustering groups transactions with similar characteristics without predefined labels.",
"This project uses K-Means to identify shopping transaction profiles in the Istanbul retail dataset."
])
slide("Problem Statement & Objectives","02 | Project goals",3,[
"Retailers may have many transaction records but limited insight into the different shopping patterns represented in the data.",
"Clean data, prepare numeric and categorical features, apply K-Means and compare candidate cluster counts.",
"Interpret cluster profiles and propose practical category, price-band, mall and payment analyses."
])
slide("Dataset & Key Data Decision","03 | Data understanding",4,[
"Public Customer Shopping Dataset – Retail Sales Data; activity across 10 Istanbul malls (2021–2023).",
f"Modelled records: {n_rows:,}; unique customer IDs: {n_ids:,}. The source describes customer ID as assigned per operation.",
"Each valid row is treated as a transaction. Customer-level RFM/loyalty analysis is not claimed because repeat-customer history is unavailable."
])
slide("Tools & Technologies","04 | Technology",5,[
"Python and pandas / NumPy for data preparation and calculations.",
"Matplotlib for cluster-size and PCA visualisations.",
"scikit-learn for StandardScaler, OneHotEncoder, K-Means, PCA and model metrics.",
"GitHub Actions downloads the public CSV, runs the analysis and saves result files."
])
slide("Data Cleaning","05 | Preparation",6,[
"Validate required columns and convert age, quantity and price to numeric values.",
"Remove rows with missing or non-positive essential numeric attributes.",
"Fill missing categorical fields with Unknown; parse mixed invoice-date formats.",
"Calculate derived sales as quantity × unit price; retain otherwise valid rows with unparseable dates."
])
slide("Feature Engineering","06 | Model inputs",7,[
"Numeric: age, quantity, unit price and derived sales value.",
"Categorical: gender, category, payment method, shopping mall, invoice month and weekday.",
"StandardScaler is applied to numeric features; OneHotEncoder converts categorical fields.",
"Unique identifiers are retained for traceability but excluded from distance-based model features."
])
slide("K-Means Clustering","07 | Algorithm",8,[
"K-Means assigns each transaction to the nearest centroid and iteratively updates cluster centres.",
"Candidate values k = 2 through 7 are compared using a fixed random seed and multiple initialisations.",
"Cluster IDs are arbitrary. Describe each segment by the measured profile, not by its numeric label."
])
slide("Evaluation Metrics","08 | Model assessment",9,[
"Inertia: within-cluster sum of squared distances; generally decreases as k increases.",
"Silhouette: higher values generally indicate stronger separation; sampled on up to 5,000 transactions.",
"Davies–Bouldin: lower is generally better. Calinski–Harabasz: higher is generally better.",
"Use the combination of metrics and interpretability rather than relying on one score alone."
])
s=slide("Actual Model Evaluation","09 | Results",10)
rows=[["k","Inertia","Silhouette","DB Index","CH Index"]]
for r in scores.itertuples():
    rows.append([int(r.k),fmt(r.inertia,0),fmt(r.silhouette,4),fmt(r.davies_bouldin,4),fmt(r.calinski_harabasz,0)])
table=s.shapes.add_table(len(rows),5,PInches(.9),PInches(1.75),PInches(11.5),PInches(3.5)).table
for i,row in enumerate(rows):
    for j,val in enumerate(row):
        cell=table.cell(i,j); cell.text=str(val); cell.margin_left=PInches(.08); cell.margin_right=PInches(.08)
        cell.fill.solid(); cell.fill.fore_color.rgb=LIGHT if i==0 else WHITE
        for p0 in cell.text_frame.paragraphs:
            p0.alignment=PP_ALIGN.CENTER
            for run in p0.runs:
                run.font.size=PPt(13 if i==0 else 12); run.font.bold=(i==0); run.font.color.rgb=BLUE if i==0 else DARK
tx(s,f"Selected k = {chosen_k} | Silhouette = {fmt(best['silhouette'],4)} | Davies–Bouldin = {fmt(best['davies_bouldin'],4)}",1.0,5.65,11.2,.45,16,BLUE,True,PP_ALIGN.CENTER)
slide("Cluster Profiles","10 | Actual output",11,[
f"Cluster 0: {cluster0['transactions']:,} transactions ({cluster0['share']:.1f}%); median quantity {fmt(cluster0['quantity'],0)}, median unit price TL {fmt(cluster0['price'])}, median sales TL {fmt(cluster0['sales'])}.",
f"Cluster 1: {cluster1['transactions']:,} transactions ({cluster1['share']:.1f}%); median quantity {fmt(cluster1['quantity'],0)}, median unit price TL {fmt(cluster1['price'])}, median sales TL {fmt(cluster1['sales'])}.",
"Both clusters share the same modal gender, category, payment method, mall and invoice month; their key difference is quantity and price/sales levels."
])
s=slide("Visual Results","11 | Charts",12)
for idx,img in enumerate([RESULTS/"cluster_size_distribution.png",RESULTS/"transaction_clusters_pca.png"]):
    if img.exists():
        x=.75 if idx==0 else 6.8
        s.shapes.add_picture(str(img),PInches(x),PInches(1.8),width=PInches(5.75),height=PInches(3.45))
tx(s,"Cluster-size distribution",1.1,5.55,4.8,.3,12,BLUE,True,PP_ALIGN.CENTER)
tx(s,"PCA projection (visual aid)",7.1,5.55,4.8,.3,12,BLUE,True,PP_ALIGN.CENTER)
slide("Business Recommendations","12 | Application",13,[
"Compare category and price-band distributions across transaction groups.",
"Review mall-level differences in higher-price and higher-quantity operations.",
"Use payment-method summaries to inform operational and promotional planning.",
"Evaluate campaigns with controlled comparisons; do not claim loyalty or churn segments from this dataset."
])
slide("Limitations & Conclusion","13 | Closing",14,[
"The source customer ID is unique per operation in this dataset version; repeat-customer behaviour cannot be tracked.",
"K-Means depends on feature selection, scaling, outliers and the chosen k. Internal metrics do not prove commercial value.",
"The project provides a reproducible transaction-level clustering workflow, actual model diagnostics and interpretable profiles.",
"References: dataset source, scikit-learn documentation, pandas documentation and Diyabi et al. (2025)."
])

ppt_path=PRESENTATION/"Project_Presentation_Aryan_Nagesh.pptx"
prs.core_properties.title="Istanbul Retail Shopping Transaction Segmentation"
prs.core_properties.author="Aryan Nagesh"
prs.core_properties.subject="BCA 5th Semester Internship Project"
prs.save(ppt_path)

print("Generated:", docx_path, pdf_path, ppt_path)
