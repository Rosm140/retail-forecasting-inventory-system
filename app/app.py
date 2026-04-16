import streamlit as st
import pandas as pd

st.set_page_config(page_title="Retail Forecasting System", layout="wide")

st.title("📊 Retail Sales Forecasting & Inventory Optimization")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/retail_data.csv", parse_dates=["date"])
    forecast = pd.read_csv("outputs/forecast.csv")
    inventory = pd.read_csv("outputs/inventory_plan.csv")
    return df, forecast, inventory

df, forecast, inventory = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")

store = st.sidebar.selectbox("Select Store", df["store_id"].unique())
product = st.sidebar.selectbox("Select Product", df["product_id"].unique())

filtered_df = df[(df["store_id"] == store) & (df["product_id"] == product)]
# 📈 Sales Trend
st.subheader("📈 Sales Trend")

st.line_chart(filtered_df.set_index("date")["sales"])

# ➕ Add this below
st.subheader("📊 Daily Sales Distribution")
sales_daily = filtered_df.groupby("date")["sales"].sum().reset_index()
sales_daily = sales_daily.set_index("date")

st.bar_chart(sales_daily)

# 🔮 Forecast Preview
st.subheader("🔮 Forecast Preview")

st.dataframe(forecast.head(20))

# 📦 Inventory Plan
st.subheader("📦 Inventory Recommendations")

filtered_inventory = inventory[
    (inventory["store_id"] == store) &
    (inventory["product_id"] == product)
]

st.dataframe(filtered_inventory)

# 📊 Metrics
st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", int(filtered_df["sales"].sum()))

if not filtered_inventory.empty:
    col2.metric("Avg Demand", round(filtered_inventory["avg_demand"].values[0], 2))
    col3.metric("Reorder Point", round(filtered_inventory["reorder_point"].values[0], 2))

st.success("✅ System Running Successfully!")