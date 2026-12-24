import mysql.connector
import pandas as pd
import streamlit as st

st.set_page_config(page_title="E-Commerce Sales", layout="wide")
st.title("E-Commerce Sales Dashboard")
st.caption("Sample data, sirf delivered orders")

password = st.sidebar.text_input("MySQL password", type="password")
if not password:
    st.info("Left side mein MySQL password daalo aur Enter dabao.")
    st.stop()

try:
    con = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password=password,
        database="ecommerce_project",
    )
    cur = con.cursor()
    cur.execute("SELECT * FROM sales")
    df = pd.DataFrame(cur.fetchall(), columns=cur.column_names)
    con.close()
except mysql.connector.Error as e:
    st.error(f"Database se connect nahi hua: {e}")
    st.stop()

if df.empty:
    st.warning("`sales` table mein koi data nahi mila.")
    st.stop()

df["revenue"] = df["revenue"].astype(float)
df["month"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m")

city = st.sidebar.selectbox("City", ["All"] + sorted(df["city"].dropna().unique().tolist()))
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
