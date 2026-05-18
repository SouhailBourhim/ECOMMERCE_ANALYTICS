import streamlit as st
import duckdb
import pandas as pd

DB_PATH = "data/ecommerce.duckdb"

@st.cache_data
def query(sql):
    conn = duckdb.connect(DB_PATH)
    df = conn.execute(sql).fetchdf()
    conn.close()
    return df

st.title("E-Commerce Analytics Dashboard")

# --- KPI Cards ---
st.subheader("Overview")

total_revenue   = query("SELECT ROUND(SUM(revenue), 2) FROM marts.fct_orders WHERE status != 'Cancelled'").iloc[0, 0]
total_orders    = query("SELECT COUNT(*) FROM marts.fct_orders WHERE status != 'Cancelled'").iloc[0, 0]
total_customers = query("SELECT COUNT(DISTINCT customer_id) FROM marts.fct_orders").iloc[0, 0]

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Orders",  f"{total_orders}")
col3.metric("Unique Customers", f"{total_customers}")

st.divider()

# --- Revenue by Category ---
st.subheader("Revenue by Category")
df_category = query("""
    SELECT p.category, ROUND(SUM(o.revenue), 2) AS revenue
    FROM marts.fct_orders o
    LEFT JOIN marts.dim_products p ON o.product_id = p.product_id
    WHERE o.status != 'Cancelled'
    GROUP BY p.category
    ORDER BY revenue DESC
""")
st.bar_chart(df_category.set_index("category"))

st.divider()

# --- Monthly Sales Trend ---
st.subheader("Monthly Sales Trend")
df_monthly = query("""
    SELECT
        STRFTIME(order_date, '%Y-%m') AS month,
        ROUND(SUM(revenue), 2) AS revenue
    FROM marts.fct_orders
    WHERE status != 'Cancelled'
    GROUP BY month
    ORDER BY month
""")
st.line_chart(df_monthly.set_index("month"))

st.divider()

# --- Customer LTV ---
st.subheader("Top 10 Customers by Lifetime Value")
df_ltv = query("""
    SELECT
        c.name,
        c.city,
        c.segment,
        ROUND(SUM(o.revenue), 2) AS ltv
    FROM marts.fct_orders o
    LEFT JOIN marts.dim_customers c ON o.customer_id = c.customer_id
    WHERE o.status != 'Cancelled'
    GROUP BY c.name, c.city, c.segment
    ORDER BY ltv DESC
    LIMIT 10
""")
st.dataframe(df_ltv, use_container_width=True)

st.divider()

# --- Revenue by City ---
st.subheader("Revenue by City")
df_city = query("""
    SELECT
        c.city,
        ROUND(SUM(o.revenue), 2) AS revenue
    FROM marts.fct_orders o
    LEFT JOIN marts.dim_customers c ON o.customer_id = c.customer_id
    WHERE o.status != 'Cancelled'
    GROUP BY c.city
    ORDER BY revenue DESC
""")
st.bar_chart(df_city.set_index("city"))