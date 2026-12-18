
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Food Delivery Dashboard",
    page_icon="🍔",
    layout="wide"
)

df = pd.read_csv("food_delivery_orders_clean.csv")

st.title("🍔 Food Delivery Analysis Dashboard")
st.markdown("### Interactive Food Delivery Data Analysis")

st.sidebar.header("Filters")

cities = st.sidebar.multiselect(
    "Select City",
    options=df["City"].dropna().unique(),
    default=df["City"].dropna().unique()
)

statuses = st.sidebar.multiselect(
    "Select Status",
    options=df["Status"].dropna().unique(),
    default=df["Status"].dropna().unique()
)

filtered_df = df[
    (df["City"].isin(cities)) &
    (df["Status"].isin(statuses))
]

col1, col2, col3 = st.columns(3)

col1.metric("Total Orders", len(filtered_df))

col2.metric(
    "Average Delivery Time",
    f"{filtered_df['Delivery_Min'].mean():.1f} min"
)

col3.metric(
    "Average Order Amount",
    f"PKR {filtered_df['Order_Amount'].mean():.0f}"
)

st.divider()

# Graph 1
st.subheader("1. Orders per Time Slot")

fig, ax = plt.subplots(figsize=(8, 4))
sns.countplot(
    data=filtered_df,
    x="Time_Slot",
    hue="Status",
    palette="Set2",
    ax=ax
)
ax.set_xlabel("Time Slot")
ax.set_ylabel("Order Count")
ax.set_title("Orders per Time Slot (Categorized by Status)")
st.pyplot(fig)
plt.close(fig)

st.caption(
    "This chart shows the number of orders in different time slots "
    "and their order statuses."
)

# Graph 2
st.subheader("2. Average Delivery Time by City")

fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(
    data=filtered_df,
    x="City",
    y="Delivery_Min",
    hue="Time_Slot",
    palette="Set1",
    errorbar=None,
    ax=ax
)
ax.axhline(y=45, linestyle="--", color="red")
ax.set_xlabel("City")
ax.set_ylabel("Average Delivery Time (Minutes)")
ax.set_title("Average Delivery Time by City")
st.pyplot(fig)
plt.close(fig)

st.caption(
    "This chart compares average delivery times across different "
    "cities and time slots."
)

# Graph 3
st.subheader("3. Order Amount vs Delivery Time")

fig, ax = plt.subplots(figsize=(8, 4))
sns.scatterplot(
    data=filtered_df,
    x="Order_Amount",
    y="Delivery_Min",
    hue="City",
    palette="Set1",
    s=70,
    alpha=0.8,
    ax=ax
)
ax.set_xlabel("Order Amount (PKR)")
ax.set_ylabel("Delivery Time (Minutes)")
ax.set_title("Order Amount vs Delivery Time")
st.pyplot(fig)
plt.close(fig)

st.caption(
    "This chart shows the relationship between order amounts "
    "and delivery times in different cities."
)

# Graph 4
st.subheader("4. Distribution of Delivery Time")

fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(
    data=filtered_df,
    x="Delivery_Min",
    bins=10,
    kde=True,
    ax=ax
)
ax.set_xlabel("Delivery Time (Minutes)")
ax.set_ylabel("Number of Orders")
ax.set_title("Distribution of Delivery Time")
st.pyplot(fig)
plt.close(fig)

st.caption(
    "This histogram shows how delivery times are distributed "
    "and how frequently orders fall within different time ranges."
)

# Graph 5
st.subheader("5. Delivery Time Distribution by City")

fig, ax = plt.subplots(figsize=(8, 4))
sns.boxplot(
    data=filtered_df,
    x="City",
    y="Delivery_Min",
    ax=ax
)
ax.set_xlabel("City")
ax.set_ylabel("Delivery Time (Minutes)")
ax.set_title("Delivery Time Distribution by City")
st.pyplot(fig)
plt.close(fig)

st.caption(
    "This box plot compares delivery times across cities "
    "and helps identify variations and unusual delivery times."
)

st.subheader("Filtered Food Delivery Data")
st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard loaded successfully!")

