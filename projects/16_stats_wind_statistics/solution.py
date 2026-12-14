from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import load_csv, heading

heading("Project 16 — Stats: Wind Statistics")
data = load_csv("wind.data", sep=r"\s+", header=0)
print("Raw data preview:\n", data.head())

def fix_year(year: int) -> int:
    """Convert the two-digit 61/62 years to 1961/1962."""
    return year + 1900 if year < 100 else year

data["Yr"] = data["Yr"].astype(int).apply(fix_year)
dates = pd.to_datetime({"year": data["Yr"], "month": data["Mo"], "day": data["Dy"]})
data = data.drop(columns=["Yr", "Mo", "Dy"])
data.index = pd.DatetimeIndex(dates, name="date")
print("\nDate index type:", data.index.dtype)
print("Missing values by location:\n", data.isna().sum())
print("\nTotal non-missing wind observations:", int(data.count().sum()))
print("Mean windspeed across all locations and days:", round(data.stack().mean(), 3))
loc_stats = data.agg(["min", "max", "mean", "std"]).T
print("\nStatistics by location:\n", loc_stats)
day_stats = data.agg(["min", "max", "mean", "std"], axis=1)
print("\nStatistics across locations by day (first five):\n", day_stats.head())
print("\nAverage January windspeed by location:\n", data.loc[(data.index.month == 1)].mean())
print("\nYearly mean windspeed:\n", data.resample("YE").mean())
print("\nMonthly mean windspeed (first 6):\n", data.resample("ME").mean().head(6))
print("\nWeekly mean windspeed (first 6):\n", data.resample("W").mean().head(6))
weekly_stats = data.resample("W-SUN").agg(["min", "max", "mean", "std"]).head(52)
print("\nFirst 52 weekly statistic rows:\n", weekly_stats)
