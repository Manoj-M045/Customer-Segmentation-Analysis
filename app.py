
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Segmentation",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F4F6FA;
}

.block-container {
    padding: 1.5rem 2rem;
}

h1, h2, h3 {
    color: #172B4D !important;
    font-weight: 800 !important;
}

h1 {
    font-size: 30px !important;
}

h2 {
    font-size: 21px !important;
    text-transform: uppercase;
}

section[data-testid="stSidebar"] {
    background-color: #E9EEF5;
    border-right: 2px solid #253858;
}

section[data-testid="stSidebar"] * {
    color: #172B4D !important;
}

div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 2px solid #253858;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 6px rgba(23,43,77,0.08);
}

div[data-testid="stMetricLabel"] {
    color: #42526E !important;
    font-weight: 700;
}

div[data-testid="stMetricValue"] {
    color: #172B4D !important;
    font-weight: 800;
}

div[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 2px solid #253858;
    border-radius: 12px;
    padding: 8px;
    box-shadow: 0 2px 6px rgba(23,43,77,0.08);
}

div[data-testid="stDataFrame"] {
    border: 2px solid #253858;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    return pd.read_csv("customer_segments.csv")


df = load_data()

st.title("CUSTOMER SEGMENTATION DASHBOARD")

st.sidebar.title("FILTERS")

segments = [
    "All",
    "High-Value Customers",
    "Recent Low-Value Customers",
    "Inactive Customers"
]

selected_segment = st.sidebar.selectbox(
    "CUSTOMER SEGMENT",
    segments
)

if selected_segment == "All":
    filtered_df = df.copy()
else:
    filtered_df = df[
        df["Customer_Segment"] == selected_segment
    ].copy()


# KPI CARDS

total_spending = filtered_df["Total_Spending"].sum()

if total_spending >= 1_000_000:
    spending_display = f"₹{total_spending / 1_000_000:.2f}M"
elif total_spending >= 100_000:
    spending_display = f"₹{total_spending / 100_000:.2f}L"
else:
    spending_display = f"₹{total_spending:,.2f}"

col1, col2, col3, col4 = st.columns(4)

col1.metric("TOTAL CUSTOMERS", f"{len(filtered_df):,}")
col2.metric("TOTAL SPENDING", spending_display)
col3.metric("AVERAGE SPENDING", f"₹{filtered_df['Total_Spending'].mean():,.2f}")
col4.metric("TOTAL SEGMENTS", df["Customer_Segment"].nunique())


# PLOT COLOURS

segment_colors = {
    "Recent Low-Value Customers": "#245B8F",
    "High-Value Customers": "#087E75",
    "Inactive Customers": "#B45309"
}


# CUSTOMER DISTRIBUTION

segment_counts = (
    filtered_df["Customer_Segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = ["Customer_Segment", "Customers"]



fig1 = px.pie(
    segment_counts,
    names="Customer_Segment",
    values="Customers",
    hole=0.55,
    color="Customer_Segment",
    color_discrete_map=segment_colors,
    title="CUSTOMER DISTRIBUTION"
)

fig1.update_layout(
    height=400,
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#172B4D"),
    title_font=dict(size=16, color="#172B4D"),
    margin=dict(t=65, b=25, l=10, r=10)
)

st.plotly_chart(fig1, use_container_width=True)


# SPENDING VS PURCHASES

fig2 = px.scatter(
    filtered_df,
    x="Total_Purchases",
    y="Total_Spending",
    color="Customer_Segment",
    color_discrete_map=segment_colors,
    title="SPENDING VS PURCHASES",
    opacity=0.75
)

fig2.update_layout(
    height=400,
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#172B4D"),
    title_font=dict(size=16, color="#172B4D"),
    margin=dict(t=65, b=35, l=15, r=15),
    xaxis=dict(gridcolor="#E5EAF1"),
    yaxis=dict(gridcolor="#E5EAF1")
)

st.plotly_chart(fig2, use_container_width=True)


# RECENCY VS SPENDING

fig3 = px.scatter(
    filtered_df,
    x="Recency",
    y="Total_Spending",
    color="Customer_Segment",
    color_discrete_map=segment_colors,
    title="RECENCY VS SPENDING",
    opacity=0.75
)

fig3.update_layout(
    height=400,
    paper_bgcolor="white",
    plot_bgcolor="white",
    font=dict(color="#172B4D"),
    title_font=dict(size=16, color="#172B4D"),
    margin=dict(t=65, b=35, l=15, r=15),
    xaxis=dict(gridcolor="#E5EAF1"),
    yaxis=dict(gridcolor="#E5EAF1")
)

st.plotly_chart(fig3, use_container_width=True)


# CUSTOMER DETAILS

st.subheader("CUSTOMER DETAILS")

analysis_df = filtered_df.copy()

analysis_df.insert(
    0,
    "CUSTOMER",
    ["Customer " + str(i) for i in analysis_df.index]
)

display_df = analysis_df[
    [
        "CUSTOMER",
        "Customer_Segment",
        "Recency",
        "Total_Purchases",
        "Total_Spending"
    ]
].rename(columns={
    "Customer_Segment": "CUSTOMER SEGMENT",
    "Recency": "RECENCY",
    "Total_Purchases": "TOTAL PURCHASES",
    "Total_Spending": "TOTAL SPENDING"
})

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)
