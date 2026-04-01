import streamlit as st
import pandas as pd

st.title("📊 E-commerce Sales Dashboard")

# Load data
df = pd.read_csv("data/data.csv")
##kpi cards
st.write(df.head())
total_revenue = df['Total_Price'].sum()
total_orders = df['InvoiceNo'].nunique()
total_customers = df['CustomerID'].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Total Customers", total_customers)
##montly revenue chart
df['Month'] = pd.to_datetime(df['InvoiceDate']).dt.to_period('M').astype(str)

monthly = df.groupby('Month')['Total_Price'].sum()

st.line_chart(monthly)

## top product
top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

st.bar_chart(top_products)


###country analysis
country = df.groupby('Country')['Total_Price'].sum().sort_values(ascending=False).head(10)

st.bar_chart(country)


##constumer segment
rfm = pd.read_csv("data/rfm.csv")
st.write(rfm.groupby('Cluster').mean())

st.subheader("Customer Segments")

st.write(rfm.groupby('Cluster').mean())


## filter
country_filter = st.selectbox("Select Country", df['Country'].unique())

filtered_df = df[df['Country'] == country_filter]

st.write(filtered_df.head())

