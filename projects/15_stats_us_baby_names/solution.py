from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_csv, heading

heading("Project 15 — Stats: US Baby Names")
baby_names = load_csv(
    "US_Baby_Names_right.csv",
    url="https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/US_Baby_Names/US_Baby_Names_right.csv",
    fallback="baby_names_sample.csv",
)
print("First 10 rows:\n", baby_names.head(10))
baby_names = baby_names.drop(columns=["Unnamed: 0", "Id"], errors="ignore")
print("\nRows by gender:\n", baby_names["Gender"].value_counts())
names = baby_names.groupby("Name")["Count"].sum().sort_values(ascending=False)
print("\nNumber of different names:", baby_names["Name"].nunique())
print("Name with most total occurrences:", names.index[0], "—", int(names.iloc[0]))
least_count = names.min()
print("Number of names with the least occurrences:", int(names.eq(least_count).sum()))
print("Median total occurrence per name:", names.median())
print("Standard deviation of total occurrences:", names.std())
print("\nSummary statistics:\n", names.describe())
