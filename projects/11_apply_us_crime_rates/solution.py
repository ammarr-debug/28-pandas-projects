from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import load_csv, heading

heading("Project 11 — Apply: US Crime Rates")
crime = load_csv("US_Crime_Rates_1960_2014.csv")
print("Original column types:\n", crime.dtypes)
crime["Year"] = pd.to_datetime(crime["Year"].astype(str), format="%Y")
crime = crime.set_index("Year").sort_index()
crime = crime.drop(columns="Total")
print("\nIndex type after conversion:", type(crime.index).__name__)
# Sum crime counts by decade, but average population instead of summing it.
crime_columns = [c for c in crime.columns if c != "Population"]
crime["decade"] = (crime.index.year // 10) * 10
decade_crimes = crime.groupby("decade")[crime_columns].sum()
population_by_decade = crime.groupby("decade")["Population"].mean().rename("Population_mean")
crime_by_decade = decade_crimes.join(population_by_decade)
print("\nCrime totals by decade (population shown as a mean):\n", crime_by_decade)
danger_score = decade_crimes[["Violent", "Property"]].sum(axis=1)
print("\nMost dangerous decade by combined recorded crime totals:", f"{int(danger_score.idxmax())}s")
