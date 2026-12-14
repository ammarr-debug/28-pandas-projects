from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from common.data_utils import load_csv, heading, save_figure

heading("Project 18 — Visualization: Online Retail")
online_rt = load_csv(
    "Online_Retail.csv",
    url="https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Online_Retail/Online_Retail.csv",
    fallback="online_retail_sample.csv",
    encoding="latin1",
)
online_rt["Quantity"] = pd.to_numeric(online_rt["Quantity"], errors="coerce")
online_rt["UnitPrice"] = pd.to_numeric(online_rt["UnitPrice"], errors="coerce")

# Step 4: ten countries with the highest total quantity, excluding the UK.
top_ten = (online_rt.loc[online_rt.Country.ne("United Kingdom")]
           .groupby("Country")["Quantity"].sum().sort_values(ascending=False).head(10))
fig, ax = plt.subplots(figsize=(10, 5))
top_ten.sort_values().plot(kind="barh", ax=ax)
ax.set_xlabel("Total quantity")
ax.set_title("Top 10 countries by quantity (excluding United Kingdom)")
save_figure(fig, 18, "top_countries_quantity.png")

# Step 5: remove returns and non-positive prices before customer-level analysis.
online_rt = online_rt.loc[online_rt.Quantity.gt(0) & online_rt.UnitPrice.gt(0)].copy()
print("\nUnitPrice dtype:", online_rt["UnitPrice"].dtype)
print("\nRows for CustomerID 12346 and 12347:\n", online_rt.loc[online_rt.CustomerID.isin([12346.0, 12347.0])].head(10))

top_three = (online_rt.loc[online_rt.Country.ne("United Kingdom")]
             .groupby("Country")["Quantity"].sum().sort_values(ascending=False).head(3).index.tolist())
print("\nTop three countries by positive quantity (excluding UK):", top_three)
online_rt["Revenue"] = online_rt["Quantity"] * online_rt["UnitPrice"]
customer = (online_rt.loc[online_rt.Country.isin(top_three) & online_rt.CustomerID.notna()]
            .groupby(["CustomerID", "Country"], as_index=False)
            .agg(Quantity=("Quantity", "sum"), Revenue=("Revenue", "sum")))
customer["AvgPrice"] = customer["Revenue"] / customer["Quantity"]
for country in top_three:
    subset = customer.loc[customer.Country.eq(country)]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(subset["AvgPrice"], subset["Quantity"], alpha=0.65)
    ax.set_xlabel("Average revenue per item ($)")
    ax.set_ylabel("Total quantity per customer")
    ax.set_title(f"Customer quantity vs average unit price — {country}")
    save_figure(fig, 18, f"customer_scatter_{country.lower().replace(' ', '_')}.png")

# Combined customer plot and a zoomed view of the central 95% of values.
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(customer["AvgPrice"], customer["Quantity"], alpha=0.5)
ax.set_xlabel("Average revenue per item ($)")
ax.set_ylabel("Total quantity per customer")
ax.set_title("Customer quantity vs average unit price — all selected countries")
save_figure(fig, 18, "customer_scatter_all.png")
if not customer.empty:
    x_limit = customer["AvgPrice"].quantile(0.95)
    y_limit = customer["Quantity"].quantile(0.95)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(customer["AvgPrice"], customer["Quantity"], alpha=0.5)
    ax.set_xlim(left=0, right=max(float(x_limit), 1))
    ax.set_ylim(bottom=0, top=max(float(y_limit), 1))
    ax.set_xlabel("Average revenue per item ($)")
    ax.set_ylabel("Total quantity per customer")
    ax.set_title("Customer scatterplot — zoomed to 95th percentile")
    save_figure(fig, 18, "customer_scatter_zoomed.png")

# Revenue by one-dollar UnitPrice intervals for prices in [0, 50).
price_bins = np.arange(0, 51, 1)
online_rt["price_bin"] = pd.cut(online_rt["UnitPrice"], bins=price_bins, right=False, include_lowest=True)
price_summary = (online_rt.groupby("price_bin", observed=False)[["Quantity", "Revenue"]]
                 .sum().reset_index())
price_summary["price_midpoint"] = price_summary["price_bin"].apply(lambda interval: interval.mid)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(price_summary["price_midpoint"], price_summary["Revenue"] / 1_000_000, marker="o", linewidth=1)
ax.set_xlabel("Unit price interval midpoint ($)")
ax.set_ylabel("Revenue (millions of currency units)")
ax.set_title("Revenue by unit-price interval")
save_figure(fig, 18, "revenue_by_unit_price.png")
plt.close("all")
print("\nCustomer-level summary:\n", customer.head())
print("\nRevenue by unit-price interval:\n", price_summary.head(10))
