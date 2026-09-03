import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
#      POSTGRES_USER: ecommerce_user
#      POSTGRES_PASSWORD: ecommerce_pass
#    POSTGRES_DB: ecommerce_dw
st.set_page_config(page_title="E-Commerce Analytics", layout="wide")

engine = create_engine("postgresql://ecommerce_user:ecommerce_pass@localhost:5433/ecommerce_dw")

st.title("📊 E-Commerce Analytics Dashboard")

# --- Load data ---
@st.cache_data
def load_data():
    fact = pd.read_sql('SELECT * FROM gold.fact_orders', engine)
    customers = pd.read_sql('SELECT * FROM gold.dim_customers', engine)
    products = pd.read_sql('SELECT * FROM gold.dim_products', engine)
    return fact, customers, products

fact, customers, products = load_data()

merged = fact.merge(customers, on='customer_id').merge(products, on='stock_code')

# --- KPI row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${merged['total_amount'].sum():,.0f}")
col2.metric("Total Orders", f"{merged['invoice'].nunique():,}")
col3.metric("Total Customers", f"{merged['customer_id'].nunique():,}")
col4.metric("Avg Order Value", f"${merged.groupby('invoice')['total_amount'].sum().mean():,.2f}")

st.divider()

# --- Revenue by country ---
st.subheader("Revenue by Country")
country_rev = merged.groupby('country')['total_amount'].sum().sort_values(ascending=False).head(10).reset_index()
fig1 = px.bar(country_rev, x='country', y='total_amount', title="Top 10 Countries by Revenue")
st.plotly_chart(fig1, use_container_width=True)

# --- Top products ---
st.subheader("Top 10 Products by Revenue")
top_products = merged.groupby('description')['total_amount'].sum().sort_values(ascending=False).head(10).reset_index()
fig2 = px.bar(top_products, x='total_amount', y='description', orientation='h', title="Top Products")
st.plotly_chart(fig2, use_container_width=True)

# --- Revenue over time ---
st.subheader("Revenue Trend Over Time")
merged['order_date'] = pd.to_datetime(merged['order_date'])
daily_rev = merged.groupby(merged['order_date'].dt.to_period('M'))['total_amount'].sum().reset_index()
daily_rev['order_date'] = daily_rev['order_date'].astype(str)
fig3 = px.line(daily_rev, x='order_date', y='total_amount', title="Monthly Revenue Trend")
st.plotly_chart(fig3, use_container_width=True)

# --- Filter by country ---
st.sidebar.header("Filters")
selected_country = st.sidebar.selectbox("Select Country", ["All"] + sorted(merged['country'].unique().tolist()))
if selected_country != "All":
    filtered = merged[merged['country'] == selected_country]
    st.subheader(f"Data for {selected_country}")
    st.dataframe(filtered.head(50))