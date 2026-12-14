from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import pandas as pd
from common.data_utils import load_users, heading

heading("Project 08 — GroupBy: Occupation")
users = load_users()
print("Mean age by occupation:\n", users.groupby("occupation")["age"].mean().sort_values())
users["is_male"] = users["gender"].eq("M")
male_ratio = (users.groupby("occupation")["is_male"].mean() * 100).sort_values(ascending=False)
print("\nMale percentage by occupation (highest first):\n", male_ratio.round(2))
print("\nMinimum and maximum age by occupation:\n", users.groupby("occupation")["age"].agg(["min", "max"]))
print("\nMean age by occupation and gender:\n", users.groupby(["occupation", "gender"])["age"].mean())
gender_percentages = pd.crosstab(users["occupation"], users["gender"], normalize="index") * 100
print("\nPercentage of women and men by occupation:\n", gender_percentages.round(2))
