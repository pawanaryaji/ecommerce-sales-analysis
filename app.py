import pandas as pd
import streamlit as st

st.set_page_config(page_title="E-Commerce Sales", layout="wide")
st.title("E-Commerce Sales Dashboard")
st.caption("Sample data, sirf delivered orders")

df = pd.read_csv("sales.csv")
df["revenue"] = df["revenue"].astype(float)
df["month"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m")

cities = sorted(df["city"].dropna().unique().tolist())
city = st.sidebar.selectbox("City", ["All"] + cities)
if city != "All":
    df = df[df["city"] == city]

revenue = df["revenue"].sum()
orders = df["order_id"].nunique()
a, b, c = st.columns(3)
a.metric("Total revenue", f"₹{revenue:,.0f}")
b.metric("Orders", orders)
c.metric("Average order value", f"₹{revenue / orders:,.0f}" if orders > 0 else "₹0")

st.subheader("Monthly sales")
st.line_chart(df.groupby("month")["revenue"].sum())

left, right = st.columns(2)
left.subheader("Revenue by category")
left.bar_chart(df.groupby("category")["revenue"].sum())
right.subheader("Revenue by product")
right.bar_chart(df.groupby("product")["revenue"].sum())

st.subheader("Top customers")
top = df.groupby(["customer_id", "customer"])["revenue"].sum().nlargest(10)
st.dataframe(top.reset_index()[["customer", "revenue"]], hide_index=True)
