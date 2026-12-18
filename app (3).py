import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Food Delivery Dashboard",
    page_icon="🍔",
    layout="wide")
df = pd.read_csv("food_delivery_orders_clean.csv")
st.title("🍔 Food Delivery Analysis Dashboard")
st.markdown("### Interactive Food Delivery Data Analysis")
st.sidebar.header("Filters")
cities = st.sidebar.multiselect(
    "Select City",
    options=df["City"].dropna().unique(),
    default=df["City"].dropna().unique())
statuses = st.sidebar.multiselect(
    "Select Status",
    options=df["Status"].dropna().unique(),
    default=df["Status"].dropna().unique())
filtered_df = df[
    (df["City"].isin(cities)) &
    (df["Status"].isin(statuses))]
col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(filtered_df))

col2.metric(
    "Average Delivery Time",
    f"{filtered_df['Delivery_Min'].mean():.1f} min")
col3.metric(
    "Average Order Amount",
    f"PKR {filtered_df['Order_Amount'].mean():.0f}")

st.divider()
st.subheader("Orders by City")
fig, ax = plt.subplots(figsize=(8, 4))
sns.countplot(data=filtered_df, x="City", hue="City", legend=False, ax=ax)
ax.set_xlabel("City")
ax.set_ylabel("Orders")
st.pyplot(fig)
plt.close(fig)
st.subheader("Orders by Time Slot")
fig, ax = plt.subplots(figsize=(8, 4))
sns.countplot(data=filtered_df, x="Time_Slot", hue="Time_Slot", legend=False, ax=ax)
ax.set_xlabel("Time Slot")
ax.set_ylabel("Orders")
st.pyplot(fig)
plt.close(fig)
st.subheader("Order Status Distribution")
fig, ax = plt.subplots(figsize=(8, 4))
sns.countplot(data=filtered_df, x="Status", hue="Status", legend=False, ax=ax)
ax.set_xlabel("Status")
ax.set_ylabel("Orders")
st.pyplot(fig)
plt.close(fig)

st.subheader("Filtered Food Delivery Data")
st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard loaded successfully!")
