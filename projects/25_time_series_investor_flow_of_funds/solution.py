from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import load_csv, heading

heading("Project 25 — Time Series: Investor Flow of Funds")
flows = load_csv(
    "weekly.csv",
    url="https://raw.githubusercontent.com/datasets/investor-flow-of-funds-us/master/data/weekly.csv",
    fallback="investor_flows_sample.csv",
)
print("First rows:\n", flows.head())
if "Date" not in flows.columns:
    raise ValueError("Expected a Date column in the investor-flow dataset.")
flows["Date"] = pd.to_datetime(flows["Date"])
flows = flows.set_index("Date").sort_index()
print("\nInferred data frequency:", pd.infer_freq(flows.index) or "irregular/insufficient points to infer")
print("Index type before conversion:", type(flows.index).__name__)
flows.index = pd.DatetimeIndex(flows.index)
print("Index type after conversion:", type(flows.index).__name__)
monthly = flows.resample("ME").sum(numeric_only=True)
monthly = monthly.dropna(how="all")
print("\nMonthly totals:\n", monthly.head(12))
yearly = flows.resample("YE").sum(numeric_only=True).dropna(how="all")
print("\nYearly totals:\n", yearly)
