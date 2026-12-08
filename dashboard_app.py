import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Retail BI & Customer Insights", layout="wide")
st.title("Retail Business Intelligence Dashboard")
st.caption("UCI Online Retail | Historical transactions, Dec 2010–Dec 2011 | Currency: GBP")
path = "outputs/cleaned_retail_data.csv"
if not os.path.exists(path):
    st.error("Run Business_Analytics_Project.ipynb first. It creates outputs/cleaned_retail_data.csv.")
    st.stop()
df = pd.read_csv(path, parse_dates=["InvoiceDate"])
countries = ["All"] + sorted(df.Country.dropna().unique().tolist())
selected_country = st.sidebar.selectbox("Country", countries)
min_date, max_date = df.InvoiceDate.min().date(), df.InvoiceDate.max().date()
date_range = st.sidebar.date_input("Invoice date range", (min_date, max_date), min_value=min_date, max_value=max_date)
filtered = df.copy()
if selected_country != "All": filtered = filtered[filtered.Country == selected_country]
if isinstance(date_range, tuple) and len(date_range)==2:
    filtered = filtered[(filtered.InvoiceDate.dt.date>=date_range[0]) & (filtered.InvoiceDate.dt.date<=date_range[1])]
revenue = filtered.Revenue.sum()
orders = filtered.InvoiceNo.nunique()
customers = filtered.CustomerID.nunique()
aov = revenue/orders if orders else 0
c1,c2,c3,c4 = st.columns(4)
c1.metric("Revenue", f"£{revenue:,.0f}")
c2.metric("Orders", f"{orders:,}")
c3.metric("Customers", f"{customers:,}")
c4.metric("Average Order Value", f"£{aov:,.2f}")
filtered["YearMonth"] = filtered.InvoiceDate.dt.to_period("M").astype(str)
monthly = filtered.groupby("YearMonth",as_index=False).Revenue.sum()
country = filtered.groupby("Country",as_index=False).Revenue.sum().sort_values("Revenue",ascending=False).head(12)
prod = filtered.groupby("Description",as_index=False).agg(Revenue=("Revenue","sum"),Units=("Quantity","sum")).nlargest(12,"Revenue")
customer_orders = filtered.groupby("CustomerID").agg(Revenue=("Revenue","sum"),Orders=("InvoiceNo","nunique")).reset_index()
weekday = filtered.assign(Weekday=filtered.InvoiceDate.dt.day_name()).groupby("Weekday",as_index=False).Revenue.sum()
weekday["Weekday"] = pd.Categorical(weekday.Weekday,["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],ordered=True)
weekday=weekday.sort_values("Weekday")
l,r=st.columns(2)
l.plotly_chart(px.line(monthly,x="YearMonth",y="Revenue",markers=True,title="Monthly Revenue Trend"),use_container_width=True)
r.plotly_chart(px.bar(country,x="Revenue",y="Country",orientation="h",title="Revenue by Country"),use_container_width=True)
l,r=st.columns(2)
l.plotly_chart(px.bar(prod,x="Revenue",y="Description",orientation="h",title="Top Products by Revenue"),use_container_width=True)
r.plotly_chart(px.scatter(customer_orders,x="Orders",y="Revenue",title="Customer Orders vs Revenue"),use_container_width=True)
st.plotly_chart(px.bar(weekday,x="Weekday",y="Revenue",title="Revenue by Weekday"),use_container_width=True)
st.subheader("Filtered transaction data")
st.dataframe(filtered.head(1000),use_container_width=True)
st.download_button("Download filtered CSV",filtered.to_csv(index=False).encode("utf-8"),"filtered_retail_data.csv","text/csv")
