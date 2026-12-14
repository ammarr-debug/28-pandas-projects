from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import heading
import numpy as np
import pandas as pd

heading("Project 14 — Merge: Housing Market")
rng = np.random.default_rng(42)
series_1 = pd.Series(rng.integers(1, 5, size=100), name="bedrs")
series_2 = pd.Series(rng.integers(1, 4, size=100), name="bathrs")
series_3 = pd.Series(rng.integers(10000, 30001, size=100), name="price_sqr_meter")
housing = pd.concat([series_1, series_2, series_3], axis=1)
housing.columns = ["bedrs", "bathrs", "price_sqr_meter"]
print("Housing DataFrame:\n", housing.head())
bigcolumn = pd.concat([series_1, series_2, series_3], ignore_index=True).to_frame(name="bigcolumn")
print("\nRows in bigcolumn:", len(bigcolumn))
bigcolumn = bigcolumn.reset_index(drop=True)
print("\nReindexed bigcolumn (first and last rows):\n", pd.concat([bigcolumn.head(), bigcolumn.tail()]))
