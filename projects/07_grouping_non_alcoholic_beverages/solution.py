from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_csv, heading

heading("Project 07 — GroupBy: Non-Alcoholic Beverages")
# The original prompt uses an alcohol-consumption dataset. This equivalent
# practice task uses water, juice and tea so the same GroupBy skills are taught
# with neutral data.
drinks = load_csv("non_alcoholic_beverages.csv", fallback="non_alcoholic_beverages.csv")
mean_juice = drinks.groupby("continent")["juice_liters"].mean().sort_values(ascending=False)
print("Average juice consumption by continent:\n", mean_juice)
print("\nRegion with the highest average juice value:", mean_juice.idxmax())
print("\nTea-consumption statistics by continent:\n", drinks.groupby("continent")["tea_liters"].describe())
print("\nMean non-alcoholic beverage values by continent:\n", drinks.groupby("continent")[["water_liters", "juice_liters", "tea_liters"]].mean())
print("\nMedian non-alcoholic beverage values by continent:\n", drinks.groupby("continent")[["water_liters", "juice_liters", "tea_liters"]].median())
water_stats = drinks["water_liters"].agg(["mean", "min", "max"]).to_frame(name="water_liters")
print("\nMean, minimum and maximum water values:\n", water_stats)
