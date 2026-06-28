import os
import pandas as pd
import streamlit as st


@st.cache_data
def load_data():

    BASE_DIR = os.path.dirname(os.path.dirname(__file__))

    file_path = os.path.join(
        BASE_DIR,
        "data",
        "APL_Logistics_Cleaned.csv"
    )

    return pd.read_csv(file_path)


def total_revenue(df):
    return df["Sales"].sum()


def total_profit(df):
    return df["Order Profit Per Order"].sum()


def profit_margin(df):

    revenue = total_revenue(df)

    if revenue == 0:
        return 0

    return (total_profit(df) / revenue) * 100


def total_orders(df):
    return len(df)


def avg_discount(df):
    return df["Order Item Discount Rate"].mean()