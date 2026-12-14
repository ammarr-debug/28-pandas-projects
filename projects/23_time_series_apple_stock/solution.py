from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import matplotlib.pyplot as plt
import pandas as pd
from common.data_utils import load_csv, heading, save_figure

heading("Project 23 — Time Series: Apple Stock")
apple = load_csv("apple_stock.csv", parse_dates=["Date"])
print("Column types before index conversion:\n", apple.dtypes)
apple["Date"] = pd.to_datetime(apple["Date"])
apple = apple.set_index("Date").sort_index()
print("\nDuplicate dates:", int(apple.index.duplicated().sum()))
print("\nOldest date first:", apple.index[0])
last_trading_day = apple.groupby(apple.index.to_period("M")).tail(1)
print("\nLast available trading day in each month (first 12):\n", last_trading_day.head(12))
span_days = (apple.index.max() - apple.index.min()).days
print("\nDate span in days:", span_days)
print("Number of distinct months:", apple.index.to_period("M").nunique())
fig, ax = plt.subplots(figsize=(13.5, 9))
ax.plot(apple.index, apple["Adj Close"], linewidth=0.8)
ax.set_xlabel("Date")
ax.set_ylabel("Adjusted close price")
ax.set_title("Apple adjusted closing price")
save_figure(fig, 23, "apple_adjusted_close.png")
plt.close("all")
