import os
import pandas as pd
import plotly.express as px
import streamlit as st


# ------------------ Revenue & Profit ------------------

def revenue_market(df):
    market = df.groupby("Market")["Sales"].sum().reset_index()
    fig = px.bar(market, x="Market", y="Sales", color="Sales", title="Revenue by Market")
    st.plotly_chart(fig, use_container_width=True)


def profit_region(df):
    region = df.groupby("Order Region")["Order Profit Per Order"].sum().reset_index()
    fig = px.bar(region, x="Order Region", y="Order Profit Per Order",
                 color="Order Profit Per Order", title="Profit by Region")
    st.plotly_chart(fig, use_container_width=True)


# ------------------ Customers ------------------

def top_customers(df):
    customer = df.groupby("Customer Id")["Order Profit Per Order"].sum().nlargest(10).reset_index()
    fig = px.bar(customer, x="Customer Id", y="Order Profit Per Order",
                 color="Order Profit Per Order", title="Top 10 Customers")
    st.plotly_chart(fig, use_container_width=True)


def bottom_customers(df):
    customer = df.groupby("Customer Id")["Order Profit Per Order"].sum().nsmallest(10).reset_index()
    fig = px.bar(customer, x="Customer Id", y="Order Profit Per Order",
                 color="Order Profit Per Order", title="Bottom 10 Customers")
    st.plotly_chart(fig, use_container_width=True)


def customer_value(df):
    customer = df.groupby("Customer Id").agg({
        "Sales": "sum",
        "Order Profit Per Order": "sum"
    }).reset_index()
    customer["Customer Value"] = customer["Sales"] * customer["Order Profit Per Order"]
    fig = px.histogram(customer, x="Customer Value", nbins=30, title="Customer Value Distribution")
    st.plotly_chart(fig, use_container_width=True)


def customer_segment(df):
    segment = df.groupby("Customer Segment").size().reset_index(name="Count")
    fig = px.pie(segment, values="Count", names="Customer Segment", title="Customer Segments")
    st.plotly_chart(fig, use_container_width=True)


# ------------------ Products ------------------

def top_products(df):
    product = df.groupby("Product Name")["Order Profit Per Order"].sum().nlargest(10).reset_index()
    fig = px.bar(product, x="Order Profit Per Order", y="Product Name",
                 orientation="h", color="Order Profit Per Order", title="Top Products")
    st.plotly_chart(fig, use_container_width=True)

def bottom_products(df):

    product = (
        df.groupby("Product Name")["Order Profit Per Order"]
        .sum()
        .nsmallest(10)
        .reset_index()
    )

    fig = px.bar(
        product,
        x="Order Profit Per Order",
        y="Product Name",
        orientation="h",
        color="Order Profit Per Order",
        title="Bottom 10 Products"
    )

    st.plotly_chart(fig, use_container_width=True)

def average_profit_discount(df):

    discount = df.copy()

    discount["Discount Group"] = pd.cut(
        discount["Order Item Discount Rate"],
        bins=[0,0.1,0.2,0.3,0.4,1],
        labels=[
            "0-10%",
            "10-20%",
            "20-30%",
            "30-40%",
            "40%+"
        ]
    )

    result = (
        discount.groupby("Discount Group")["Order Profit Per Order"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        result,
        x="Discount Group",
        y="Order Profit Per Order",
        color="Order Profit Per Order",
        title="Average Profit by Discount Group"
    )

    st.plotly_chart(fig, use_container_width=True)

def region_heatmap(df):

    heat = df.pivot_table(
        values="Order Profit Per Order",
        index="Order Region",
        columns="Category Name",
        aggfunc="sum"
    )

    fig = px.imshow(
        heat,
        title="Region vs Category Profit"
    )

    st.plotly_chart(fig, use_container_width=True)
def cluster_recommendation():

    st.success("🟢 VIP Customers → Premium Support")

    st.info("🔵 Regular Customers → Upselling Opportunities")

    st.warning("🔴 Low Profit Customers → Reduce Discounts")
def high_value_customers(df):

    customer = df.groupby("Customer Id").agg({
        "Sales":"sum",
        "Order Profit Per Order":"sum"
    }).reset_index()

    customer["Customer Value"] = (
        customer["Sales"] *
        customer["Order Profit Per Order"]
    )

    st.subheader("High Value Customers")

    st.dataframe(
        customer.sort_values(
            "Customer Value",
            ascending=False
        ).head(10)
    )

def low_profit_customers(df):

    customer = (
        df.groupby("Customer Id")
        ["Order Profit Per Order"]
        .sum()
        .reset_index()
    )

    st.subheader("Low Profit Customers")

    st.dataframe(
        customer.sort_values(
            "Order Profit Per Order"
        ).head(10)
    )


def sales_profit(df):
    product = df.groupby("Product Name").agg({
        "Sales": "sum",
        "Order Profit Per Order": "sum"
    }).reset_index()
    fig = px.scatter(product, x="Sales", y="Order Profit Per Order",
                     hover_name="Product Name", title="Sales vs Profit")
    st.plotly_chart(fig, use_container_width=True)


# ------------------ Discounts ------------------

def discount_profit(df):
    fig = px.scatter(df, x="Order Item Discount Rate", y="Order Item Profit Ratio",
                     title="Discount vs Profit Ratio")
    st.plotly_chart(fig, use_container_width=True)


def discount_distribution(df):
    fig = px.histogram(df, x="Order Item Discount Rate", nbins=20, title="Discount Distribution")
    st.plotly_chart(fig, use_container_width=True)


# ------------------ Market Margin ------------------

def market_margin(df):
    market = df.groupby("Market").agg({
        "Sales": "sum",
        "Order Profit Per Order": "sum"
    }).reset_index()
    market["Margin"] = (market["Order Profit Per Order"] / market["Sales"]) * 100
    fig = px.bar(market, x="Market", y="Margin", color="Margin", title="Market Margin")
    st.plotly_chart(fig, use_container_width=True)


# ------------------ Clustering ------------------

#def load_cluster_data():
    #BASE_DIR = os.path.dirname(os.path.dirname(__file__))
    #path = os.path.join(BASE_DIR, "data", "customer_clusters.csv")
    #return pd.read_csv(path)



@st.cache_data
def load_cluster_data():

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))

    path = os.path.join(BASE_DIR, "data", "customer_clusters.csv")

    return pd.read_csv(path)    

def cluster_count():
    cluster_df = load_cluster_data()
    counts = cluster_df["Cluster"].value_counts().sort_index().reset_index()
    counts.columns = ["Cluster", "Customers"]
    fig = px.bar(counts, x="Cluster", y="Customers", color="Cluster", title="Customer Cluster Count")
    st.plotly_chart(fig, use_container_width=True)


def cluster_scatter():
    cluster_df = load_cluster_data()
    fig = px.scatter(cluster_df, x="Total Sales", y="Total Profit",
                     color="Cluster", hover_data=["Customer Id"], title="Customer Segmentation")
    st.plotly_chart(fig, use_container_width=True)


def cluster_summary():
    cluster_df = load_cluster_data()
    summary = cluster_df.groupby("Cluster").agg({
        "Total Sales": "mean",
        "Total Profit": "mean",
        "Average Discount": "mean",
        "Total Orders": "mean"
    }).round(2)
    st.subheader("Cluster Summary")
    st.dataframe(summary)
