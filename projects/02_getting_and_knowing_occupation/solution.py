from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_users, heading

heading("Project 02 — Getting and Knowing Your Data: Occupation")
users = load_users().set_index("user_id")
print("First 25 rows:\n", users.head(25))
print("\nLast 10 rows:\n", users.tail(10))
print("\nShape:", users.shape)
print("Columns:", users.columns.tolist())
print("Index:", users.index)
print("\nColumn types:\n", users.dtypes)
print("\nOccupation column:\n", users["occupation"])
print("\nNumber of distinct occupations:", users["occupation"].nunique())
print("Most frequent occupation:", users["occupation"].value_counts().idxmax())
print("\nDataFrame summary:\n", users.describe())
print("\nSummary of all columns:\n", users.describe(include="all"))
print("\nOccupation summary:\n", users["occupation"].describe())
print("\nMean user age:", round(users["age"].mean(), 2))
age_counts = users["age"].value_counts()
least_common = age_counts[age_counts == age_counts.min()]
print("Age(s) with the least occurrence:\n", least_common)
