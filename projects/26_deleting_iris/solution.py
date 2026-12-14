from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import numpy as np
from sklearn.datasets import load_iris
from common.data_utils import heading

heading("Project 26 — Deleting: Iris")
raw = load_iris(as_frame=True)
iris = raw.data.copy()
iris.columns = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
iris["class"] = raw.target_names[raw.target.to_numpy()]
print("First rows:\n", iris.head())
print("\nMissing values by column:\n", iris.isna().sum())
iris.loc[10:29, "petal_length"] = np.nan
iris["petal_length"] = iris["petal_length"].fillna(1.0)
iris = iris.drop(columns="class")
iris.iloc[:3, :] = np.nan
iris = iris.dropna(axis=0, how="any")
iris = iris.reset_index(drop=True)
print("\nAfter deleting rows with missing values and resetting the index:\n", iris.head())
print("Final shape:", iris.shape)
print("\nBonus: average petal length by petal width:\n", iris.groupby("petal_width")["petal_length"].mean().head())
