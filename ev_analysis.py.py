import pandas as pd

# CSV file load
df = pd.read_csv("IEA-EV-dataEV salesHistoricalCars.csv")

# First 5 rows
print(df.head())

# Column names
print("\nColumns:")
print(df.columns)

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nShape of Dataset:")
print(df.shape)

print("\nUnique Regions:")
print(df["region"].nunique())

print("\nList of Regions:")
print(df["region"].unique())

print("\nParameters:")
print(df["parameter"].unique())

print("\nPowertrains:")
print(df["powertrain"].unique())

print("\nYears:")
print(df["year"].min(), "-", df["year"].max())

# Create a copy
ev_df = df.copy()

# Convert data types
ev_df["year"] = ev_df["year"].astype(int)
ev_df["value"] = ev_df["value"].astype(float)

# Remove duplicate rows
ev_df = ev_df.drop_duplicates()

# Keep only Historical data
ev_df = ev_df[ev_df["category"] == "Historical"]

print("Shape after preprocessing:", ev_df.shape)

# ==============================
# STEP 1: Create Analysis Dataset
# ==============================

sales_df = df[
    (df["parameter"] == "EV sales") &
    (df["category"] == "Historical") &
    (df["mode"] == "Cars")
].copy()

print("\nSales Dataset Shape:", sales_df.shape)


# ==============================
# STEP 2: KPI Analysis
# ==============================

total_sales = sales_df["value"].sum()
total_regions = sales_df["region"].nunique()
year_start = sales_df["year"].min()
year_end = sales_df["year"].max()

highest_region = (
    sales_df.groupby("region")["value"]
    .sum()
    .sort_values(ascending=False)
    .head(1)
)

highest_year = (
    sales_df.groupby("year")["value"]
    .sum()
    .sort_values(ascending=False)
    .head(1)
)

print("\n========== KPI ==========")
print(f"Total EV Sales : {total_sales:,.0f}")
print(f"Regions Covered : {total_regions}")
print(f"Year Range : {year_start} - {year_end}")
print("\nHighest Sales Region")
print(highest_region)
print("\nHighest Sales Year")
print(highest_year)


# ==============================
# STEP 3: Create Clean CSV
# ==============================

sales_df.to_csv("ev_sales_cleaned.csv", index=False)

print("\nClean dataset saved as 'ev_sales_cleaned.csv'")

import matplotlib.pyplot as plt

# Remove aggregated regions
exclude_regions = ["World", "Europe", "EU27", "Rest of the world"]

country_df = sales_df[~sales_df["region"].isin(exclude_regions)].copy()

# Top 10 Countries by EV Sales
top10 = (
    country_df.groupby("region")["value"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 EV Sales Countries")
print(top10)

# Plot
plt.figure(figsize=(10,6))
top10.plot(kind="bar")

plt.title("Top 10 Countries by EV Sales")
plt.xlabel("Country")
plt.ylabel("EV Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("top10_ev_sales.png")
plt.show()

# =========================================
# Year-wise EV Sales Trend
# =========================================

yearly_sales = sales_df.groupby("year")["value"].sum()

plt.figure(figsize=(10,5))
plt.plot(yearly_sales.index, yearly_sales.values, marker="o", linewidth=2)

plt.title("Global EV Sales Trend (2010-2023)")
plt.xlabel("Year")
plt.ylabel("EV Sales")
plt.grid(True)

plt.tight_layout()
plt.savefig("yearly_sales_trend.png")
plt.show()


# =========================================
# BEV vs PHEV Analysis
# =========================================

bev_phev = sales_df[
    sales_df["powertrain"].isin(["BEV", "PHEV"])
]

powertrain_sales = (
    bev_phev.groupby("powertrain")["value"]
    .sum()
)

print("\nBEV vs PHEV")
print(powertrain_sales)

plt.figure(figsize=(6,6))
plt.pie(
    powertrain_sales,
    labels=powertrain_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("BEV vs PHEV Share")
plt.savefig("bev_vs_phev.png")
plt.show()


# =========================================
# India EV Sales Trend
# =========================================

india = sales_df[sales_df["region"] == "India"]

india_year = india.groupby("year")["value"].sum()

plt.figure(figsize=(10,5))
plt.plot(india_year.index, india_year.values, marker="o")

plt.title("India EV Sales Trend")
plt.xlabel("Year")
plt.ylabel("EV Sales")

plt.grid(True)

plt.tight_layout()
plt.savefig("india_sales_trend.png")
plt.show()

# =========================================
# Year-over-Year Growth Analysis
# =========================================

yearly_sales = (
    sales_df.groupby("year")["value"]
    .sum()
    .reset_index()
)

yearly_sales["YoY_Growth_%"] = (
    yearly_sales["value"].pct_change() * 100
).round(2)

print("\nYear-wise EV Sales with Growth")
print(yearly_sales)


# =========================================
# Top 10 Countries (Table)
# =========================================

top10 = (
    country_df.groupby("region")["value"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top10.columns = ["Country", "Total_EV_Sales"]

print("\nTop 10 Countries")
print(top10)


# =========================================
# Save Analysis Files
# =========================================

yearly_sales.to_csv("yearly_sales_analysis.csv", index=False)
top10.to_csv("top10_countries.csv", index=False)

print("\nAnalysis CSV files created successfully!")