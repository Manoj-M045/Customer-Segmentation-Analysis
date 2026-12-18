# Customer Segmentation Analysis Using K-Means Clustering

An end-to-end machine learning project that identifies customer groups based on purchasing behaviour using RFM analysis and K-Means clustering. An interactive dashboard built with Streamlit provides insights into customer distribution, purchase frequency, and spending patterns.

## Project Overview

Understanding customer purchasing behaviour helps businesses identify valuable customers and improve their marketing strategies.

This project uses the Customer Personality Analysis dataset to group customers based on three important factors:

- **Recency:** How recently a customer made a purchase.
- **Frequency:** How frequently a customer makes purchases.
- **Monetary:** How much a customer spends.

After data preprocessing and feature engineering, K-Means clustering was applied to identify customer segments with similar purchasing patterns.

## Dataset

**Dataset:** Customer Personality Analysis

- Original records: 2,240
- Records after preprocessing: 2,215
- Features used for clustering: 3 (Recency, Total Purchases, Total Spending)

The dataset contains customer demographic details, product spending information, and purchasing behaviour across different shopping channels.

## Project Workflow

1. **Data Loading:** Imported the dataset using Pandas.
2. **Data Cleaning:** Handled missing values, removed duplicate records, and addressed an extreme income outlier.
3. **Feature Engineering:** Created three RFM-based features:
   - Recency
   - Total Purchases
   - Total Spending
4. **Feature Scaling:** Standardized the selected features using StandardScaler.
5. **Optimal Cluster Selection:** Used the Elbow Method to identify the appropriate number of clusters.
6. **Model Building:** Applied K-Means clustering with 3 clusters.
7. **Customer Profiling:** Analysed cluster characteristics and assigned meaningful segment names.
8. **Dashboard Development:** Created an interactive dashboard using Streamlit and Plotly.

## Customer Segments

The analysis identified three distinct customer segments:

| Segment | Description |
|---|---|
| High-Value Customers | Customers with higher purchase frequency and significantly higher spending. |
| Recent Low-Value Customers | Customers who purchased recently but have relatively lower spending. |
| Inactive Customers | Customers who have not purchased recently and have relatively lower spending. |

## Dashboard

An interactive dashboard was developed using Streamlit to explore the customer segments and understand their purchasing patterns.

### Key Performance Indicators

- Total Customers
- Total Spending
- Average Spending
- Total Segments

### Visualizations

**1. Customer Distribution**

Displays the distribution of customers across the three segments.

![Customer Distribution](images/customer-distribution.png)

**2. Spending vs Purchases**

Shows the relationship between the number of purchases and total customer spending.

![Spending vs Purchases](images/spending-vs-purchases.png)

**3. Recency vs Spending**

Visualizes the relationship between purchase recency and customer spending.

![Recency vs Spending](images/recency-vs-spending.png)

### Dashboard Preview

The complete dashboard, including KPIs, interactive filters, visualizations, and customer details:

[View Customer Segmentation Dashboard (PDF)](dashboard/Customer%20Segmentation%20Dashboard.pdf)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Feature scaling and K-Means clustering |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data visualization |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| Google Colab | Model development |
| VS Code | Application development |

## Project Structure

```text
Customer-Segmentation-Analysis/
│
├── app.py
├── customer_segments.csv
├── kmeans_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
│
├── notebook/
│   └── Customer_Segmentation.ipynb
│
├── dashboard/
│   └── Dashboard.pdf
│
└── images/
    ├── customer_distribution.png
    ├── spending_vs_purchases.png
    └── recency_vs_spending.png
```

## Run Locally

Follow these steps to run the dashboard on your system.

**1. Clone the repository**

```bash
git clone https://github.com/Manoj-M045/Customer-Segmentation-Analysis.git
```

**2. Navigate to the project directory**

```bash
cd Customer-Segmentation-Analysis
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

The dashboard will open in your default web browser.

## Future Enhancements

- Predict customer segments for newly provided customer data.
- Explore other clustering algorithms and compare their performance.
- Develop targeted marketing recommendations for each customer segment.
