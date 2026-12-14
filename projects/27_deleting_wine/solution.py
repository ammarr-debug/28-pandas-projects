from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import numpy as np
from sklearn.datasets import load_wine
from common.data_utils import heading

heading("Project 27 — Deleting: Wine")
raw = load_wine(as_frame=True)
all_wine = raw.data.copy()
wine = all_wine[["alcohol", "malic_acid", "alcalinity_of_ash", "magnesium", "flavanoids", "proanthocyanins", "hue"]].copy()
print("Selected columns:\n", wine.head())
wine.loc[wine.index[:3], "alcohol"] = np.nan
wine.loc[wine.index[3:5], "magnesium"] = np.nan
wine["alcohol"] = wine["alcohol"].fillna(10)
wine["magnesium"] = wine["magnesium"].fillna(100)
print("\nMissing values after the targeted fills:\n", wine.isna().sum())
rng = np.random.default_rng(42)
random_rows = rng.integers(0, min(10, len(wine)), size=10)
wine.loc[random_rows, "alcohol"] = np.nan
print("\nRandom row indices used:", random_rows.tolist())
print("Missing values after random NaNs:\n", wine.isna().sum())
wine = wine.dropna(axis=0, how="any")
print("\nNon-null alcohol values:\n", wine["alcohol"].dropna().head(15))
wine = wine.reset_index(drop=True)
print("\nFinal shape after dropping missing rows:", wine.shape)
print("Reset index starts at:", wine.index[0])
