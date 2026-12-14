from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import load_csv, heading
import numpy as np

heading("Project 12 — Merge: Auto MPG Cars")
cars1 = load_csv("cars1.csv")
cars2 = load_csv("cars2.csv")
# The first file has extra empty columns with names beginning 'Unnamed'.
cars1 = cars1.loc[:, ~cars1.columns.str.startswith("Unnamed")]
print("cars1 shape:", cars1.shape)
print("cars2 shape:", cars2.shape)
cars = pd.concat([cars1, cars2], ignore_index=True, sort=False)
print("\nCombined cars shape:", cars.shape)
rng = np.random.default_rng(42)
owners = pd.Series(rng.integers(15000, 73001, size=len(cars)), name="owners")
cars["owners"] = owners
print("\nCombined DataFrame with owners:\n", cars.head())
print("\nOwner value range:", int(cars.owners.min()), "to", int(cars.owners.max()))
