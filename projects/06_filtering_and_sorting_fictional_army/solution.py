from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import heading

heading("Project 06 — Filtering and Sorting: Fictional Army")
raw_data = {
    "regiment": ["Nighthawks", "Nighthawks", "Nighthawks", "Nighthawks", "Dragoons", "Dragoons", "Dragoons", "Dragoons", "Scouts", "Scouts", "Scouts", "Scouts"],
    "company": ["1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd"],
    "deaths": [523, 52, 25, 616, 43, 234, 523, 62, 62, 73, 37, 35],
    "battles": [5, 42, 2, 2, 4, 7, 8, 3, 4, 7, 8, 9],
    "size": [1045, 957, 1099, 1400, 1592, 1006, 987, 849, 973, 1005, 1099, 1523],
    "veterans": [1, 5, 62, 26, 73, 37, 949, 48, 48, 435, 63, 345],
    "readiness": [1, 2, 3, 3, 2, 1, 2, 3, 2, 1, 2, 3],
    "armored": [1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1],
    "deserters": [4, 24, 31, 2, 3, 4, 24, 31, 2, 3, 2, 3],
    "origin": ["Arizona", "California", "Texas", "Florida", "Maine", "Iowa", "Alaska", "Washington", "Oregon", "Wyoming", "Louisana", "Georgia"],
}
army = pd.DataFrame(raw_data, columns=["regiment", "company", "deaths", "battles", "size", "veterans", "readiness", "armored", "deserters", "origin"])
army = army.set_index("origin")
print("Army DataFrame:\n", army)
print("\nVeterans:\n", army["veterans"])
print("\nVeterans and deaths:\n", army[["veterans", "deaths"]])
print("\nColumn names:", army.columns.tolist())
print("\nDeaths, size and deserters for Maine and Alaska:\n", army.loc[["Maine", "Alaska"], ["deaths", "size", "deserters"]])
print("\nRows 3–7 and columns 3–6 (one-based positions):\n", army.iloc[2:7, 2:6])
print("\nRows after the fourth row:\n", army.iloc[4:])
print("\nFirst four rows:\n", army.iloc[:4])
print("\nColumns 3–7:\n", army.iloc[:, 2:7])
print("\nRows with more than 50 deaths:\n", army.loc[army.deaths.gt(50)])
print("\nRows with more than 500 or fewer than 50 deaths:\n", army.loc[army.deaths.gt(500) | army.deaths.lt(50)])
print("\nAll regiments except Dragoons:\n", army.loc[army.regiment.ne("Dragoons")])
print("\nTexas and Arizona:\n", army.loc[["Texas", "Arizona"]])
print("\nThird cell in Arizona row:", army.loc["Arizona"].iloc[2])
print("Third value down the deaths column:", army["deaths"].iloc[2])
