
import pandas as pd
from pathlib import Path

# Load the dataset
file_path = Path(__file__).parent / "Online Retail.xlsx"
df = pd.read_excel(file_path)

# Preview the dataset
print("FIRST FIVE ROWS:")
print(df.head())

# Check the dataset size
print("\nDATASET SHAPE:")
print(df.shape)

# Check column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Check data types
print("\nDATA TYPES:")
print(df.dtypes)

# Identify missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Identify duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())


# DATA CLEANING

print("\n--- DATA CLEANING ---")

# Create a separate copy
clean_df = df.copy()

# Remove exact duplicate records
clean_df = clean_df.drop_duplicates()
print("After removing duplicates:", len(clean_df))

# Remove records without customer IDs
clean_df = clean_df.dropna(subset=["CustomerID"])
print("After removing missing Customer IDs:", len(clean_df))

# Remove cancelled invoices
clean_df = clean_df[
    ~clean_df["InvoiceNo"].astype(str).str.upper().str.startswith("C")
]
print("After removing cancelled invoices:", len(clean_df))

# Remove invalid quantities and prices
clean_df = clean_df[
    (clean_df["Quantity"] > 0) &
    (clean_df["UnitPrice"] > 0)
].copy()

# Handle missing product descriptions
clean_df["Description"] = clean_df["Description"].fillna("Unknown Product")

# Convert customer IDs to identifiers
clean_df["CustomerID"] = clean_df["CustomerID"].astype(int).astype(str)

# Calculate the revenue per transaction line
clean_df["Revenue"] = (
    clean_df["Quantity"] * clean_df["UnitPrice"]
)

# Display cleaned dataset information
print("\nCLEANED DATASET SHAPE:")
print(clean_df.shape)

print("\nREMAINING MISSING VALUES:")
print(clean_df.isnull().sum())

print("\nUNIQUE CUSTOMERS:")
print(clean_df["CustomerID"].nunique())

print("\nTOTAL PURCHASE REVENUE:")
print(f"£{clean_df['Revenue'].sum():,.2f}")

# Export cleaned data
output_path = Path(__file__).parent / "cleaned_online_retail.csv"
clean_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")


# RFM CUSTOMER ANALYSIS

import numpy as np

print("\n--- RFM CUSTOMER ANALYSIS ---")

# Set reference date one day after the last recorded purchase
reference_date = (
    clean_df["InvoiceDate"].max().normalize()
    + pd.Timedelta(days=1)
)

# Calculate RFM metrics for each customer
rfm = clean_df.groupby("CustomerID").agg(
    Recency=("InvoiceDate",
             lambda x: (reference_date - x.max().normalize()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Revenue", "sum")
).reset_index()

# Assign scores from 1 to 5 using percentile ranks
rfm["R_Score"] = np.ceil(
    rfm["Recency"].rank(ascending=False, pct=True) * 5
).astype(int)

rfm["F_Score"] = np.ceil(
    rfm["Frequency"].rank(pct=True) * 5
).astype(int)

rfm["M_Score"] = np.ceil(
    rfm["Monetary"].rank(pct=True) * 5
).astype(int)

# Combine scores
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str)
    + rfm["F_Score"].astype(str)
    + rfm["M_Score"].astype(str)
)

print("\nREFERENCE DATE:")
print(reference_date)

print("\nFIRST FIVE RFM RECORDS:")
print(rfm.head())

print("\nRFM STATISTICS:")
print(rfm[["Recency", "Frequency", "Monetary"]].describe())

# Save customer-level dataset
rfm.to_csv(
    Path(__file__).parent / "customer_rfm.csv",
    index=False
)

print("\nRFM dataset saved successfully!")


# ==================================
# CUSTOMER SEGMENTATION
# ==================================

conditions = [
    (rfm["R_Score"] >= 4) &
    (rfm["F_Score"] >= 4) &
    (rfm["M_Score"] >= 4),

    (rfm["R_Score"] <= 2) &
    ((rfm["F_Score"] >= 3) |
     (rfm["M_Score"] >= 4)),

    (rfm["R_Score"] >= 3) &
    (rfm["F_Score"] >= 4),

    (rfm["M_Score"] >= 4),

    (rfm["R_Score"] >= 4) &
    (rfm["F_Score"] <= 2),

    (rfm["R_Score"] <= 2)
]

segments = [
    "Champions",
    "At-Risk Customers",
    "Loyal Customers",
    "High-Value Customers",
    "Recent Occasional Customers",
    "Low-Activity Customers"
]

# Assign a segment to each customer
rfm["Segment"] = np.select(
    conditions,
    segments,
    default="Developing Customers"
)

# Identify repeat customers
rfm["Purchase_Type"] = np.where(
    rfm["Frequency"] > 1,
    "Repeat Customer",
    "One-Time Customer"
)

# Summarize customer segments
segment_summary = rfm.groupby("Segment").agg(
    Customers=("CustomerID", "nunique"),
    Total_Revenue=("Monetary", "sum"),
    Average_Spending=("Monetary", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Average_Recency=("Recency", "mean")
).round(2)

print("\n--- CUSTOMER SEGMENT SUMMARY ---")
print(segment_summary.to_string())

print("\n--- REPEAT PURCHASE ANALYSIS ---")
print(rfm["Purchase_Type"].value_counts())

# Validate results
assert rfm["CustomerID"].is_unique
assert rfm["Segment"].notna().all()
assert np.isclose(
    rfm["Monetary"].sum(),
    clean_df["Revenue"].sum()
)

# Export final customer segmentation dataset
rfm.to_csv(
    Path(__file__).parent / "customer_rfm.csv",
    index=False
)

segment_summary.to_csv(
    Path(__file__).parent / "customer_segment_summary.csv"
)

print("\nCustomer segmentation completed successfully!")
