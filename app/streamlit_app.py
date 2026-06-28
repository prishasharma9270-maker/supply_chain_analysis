import streamlit as st

from metrics import (
    load_data,
    total_revenue,
    total_profit,
    profit_margin,
    total_orders,
    avg_discount
)
from charts import *
from insights import (
    top_market,
    top_customer,
    top_product,
    highest_margin,
    loss_product,
    discount_effect
)

# Page Configuration
st.set_page_config(
    page_title="APL Logistics Dashboard",
    page_icon="📦",
    layout="wide"
)

# Dashboard Title
st.title("📦 APL Logistics Profitability Dashboard")

# Load Data
df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 Filters")

markets = ["All"] + sorted(df["Market"].unique())
selected_market = st.sidebar.selectbox("Market", markets)

regions = ["All"] + sorted(df["Order Region"].unique())
selected_region = st.sidebar.selectbox("Order Region", regions)

segments = ["All"] + sorted(df["Customer Segment"].unique())
selected_segment = st.sidebar.selectbox("Customer Segment", segments)

shipping = ["All"] + sorted(df["Shipping Mode"].unique())
selected_shipping = st.sidebar.selectbox("Shipping Mode", shipping)

categories = ["All"] + sorted(df["Category Name"].unique())
selected_category = st.sidebar.selectbox("Category", categories)

discount = st.sidebar.slider(
    "Maximum Discount",
    float(df["Order Item Discount Rate"].min()),
    float(df["Order Item Discount Rate"].max()),
    float(df["Order Item Discount Rate"].max())
)

st.header("📈 Revenue & Profit Analysis")

# Filter Data
filtered_df = df.copy()

if selected_market != "All":
    filtered_df = filtered_df[filtered_df["Market"] == selected_market]

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Order Region"] == selected_region]

if selected_segment != "All":
    filtered_df = filtered_df[filtered_df["Customer Segment"] == selected_segment]

if selected_shipping != "All":
    filtered_df = filtered_df[filtered_df["Shipping Mode"] == selected_shipping]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category Name"] == selected_category]

filtered_df = filtered_df[
    filtered_df["Order Item Discount Rate"] <= discount
]

# ==============================
# KPI Calculations
# ==============================
revenue = total_revenue(filtered_df)
profit = total_profit(filtered_df)
margin = profit_margin(filtered_df)
orders = total_orders(filtered_df)
average_discount = avg_discount(filtered_df)

# ✅ Columns for KPIs (this was missing in your code)
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("💰 Revenue", f"${revenue:,.0f}")
col2.metric("📈 Profit", f"${profit:,.0f}")
col3.metric("📊 Margin", f"{margin:.2f}%")
col4.metric("📦 Orders", f"{orders:,}")
col5.metric("🏷 Avg Discount", f"{average_discount:.2%}")

# Insights
st.success(f"Top Market: {top_market(filtered_df)}")
st.success(f"Top Customer: {top_customer(filtered_df)}")
st.info(f"Highest Margin Market: {highest_margin(filtered_df)}")
st.warning(f"Loss Making Product: {loss_product(filtered_df)}")

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Overview",
    "👥 Customers",
    "📦 Products",
    "🌍 Markets",
    "🤖 ML"
])

with tab1:
    revenue_market(filtered_df)
    profit_region(filtered_df)

with tab2:
    top_customers(filtered_df)
    bottom_customers(filtered_df)
    customer_segment(filtered_df)
    customer_value(filtered_df)

with tab3:
    top_products(filtered_df)
    sales_profit(filtered_df)
    discount_profit(filtered_df)
    discount_distribution(filtered_df)

with tab4:
    market_margin(filtered_df)

with tab5:
    cluster_count()
    cluster_scatter()
    cluster_summary()

# Display Data
st.write("Filtered Records:", len(filtered_df))
st.dataframe(filtered_df.head())

csv = filtered_df.to_csv(index=False)
st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="APL_Logistics_Filtered.csv",
    mime="text/csv"
)
