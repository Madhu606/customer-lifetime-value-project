import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Customer Lifetime Value Estimation")

# Load dataset
df = pd.read_csv("customer_lifetime_value.csv")

# Dataset preview
st.subheader("Dataset Preview")
num_rows = st.slider("Select number of rows to view", 1, len(df), min(7, len(df)))
st.write(df.head(num_rows))

# Keep original copy for dropdown
original_df = df.copy()

# 🔥 FILTER SECTION
st.subheader("Filter Customers")

all_ids = sorted(original_df["customer_id"].astype(str).dropna().unique())

selected_ids = st.multiselect(
    "Select Customer ID(s)",
    options=all_ids
)

if selected_ids:
    df = df[df.iloc[:, 0].astype(str).isin(selected_ids)]

# 🔥 DATA OVERVIEW (cleaned)
st.subheader("Data Overview")
st.write(df.head(5))
st.write("Columns:", df.columns.tolist())
st.write("Shape:", df.shape)

# Column selection
st.subheader("Select Required Columns")
customer_id = st.selectbox("Customer ID", df.columns)
purchase_amount = st.selectbox("Purchase Amount", df.columns)
purchase_frequency = st.selectbox("Purchase Frequency", df.columns)
lifespan = st.selectbox("Customer Lifespan", df.columns)

# Convert numeric columns
df[purchase_amount] = pd.to_numeric(df[purchase_amount], errors="coerce")
df[purchase_frequency] = pd.to_numeric(df[purchase_frequency], errors="coerce")
df[lifespan] = pd.to_numeric(df[lifespan], errors="coerce")

# Drop invalid rows
df = df.dropna(subset=[purchase_amount, purchase_frequency, lifespan])

# Filter by purchase amount
if not df.empty:
    min_val = int(df[purchase_amount].min())
    max_val = int(df[purchase_amount].max())

    if min_val < max_val:
        amount_range = st.slider(
            "Filter by Purchase Amount",
            min_val, max_val, (min_val, max_val)
        )

        df = df[
            (df[purchase_amount] >= amount_range[0]) &
            (df[purchase_amount] <= amount_range[1])
        ]

st.write(f"Showing {len(df)} customers after filtering")

# Calculate CLV
if st.button("Calculate CLV"):

    if df.empty:
        st.warning("No data available after filtering!")
    else:
        df = df.copy()
        df["CLV"] = df[purchase_amount] * df[purchase_frequency] * df[lifespan]

        st.subheader("Average CLV")
        st.write(df["CLV"].mean())

        # Bar Chart
        st.subheader("Top Customers by CLV")
        top_customers = df.sort_values("CLV", ascending=False).head(6)

        if not top_customers.empty:
            fig1, ax1 = plt.subplots()
            ax1.bar(top_customers[customer_id].astype(str), top_customers["CLV"])
            plt.xticks(rotation=45)
            st.pyplot(fig1)

        # Histogram
        st.subheader("CLV Distribution")
        fig2, ax2 = plt.subplots()
        ax2.hist(df["CLV"], bins=20)
        st.pyplot(fig2)

        # Scatter Plot
        st.subheader("Purchase Amount vs CLV")
        fig3, ax3 = plt.subplots()
        ax3.scatter(df[purchase_amount], df["CLV"])
        ax3.set_xlabel("Purchase Amount")
        ax3.set_ylabel("CLV")
        st.pyplot(fig3)