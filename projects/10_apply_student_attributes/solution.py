from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_csv, heading

heading("Project 10 — Apply: Student Attributes")
# This exercise uses only the school-to-guardian fields from the supplied
# student table; alcohol-use columns are deliberately excluded.
df = load_csv("student_attributes.csv")
student_slice = df.loc[:, "school":"guardian"].copy()
print("Selected columns:\n", student_slice.head())
capitalize_text = lambda value: value.capitalize() if isinstance(value, str) else value
student_slice["Mjob"] = student_slice["Mjob"].apply(capitalize_text)
student_slice["Fjob"] = student_slice["Fjob"].apply(capitalize_text)
print("\nCapitalized parent-job columns:\n", student_slice[["Mjob", "Fjob"]].tail())
print("\nOriginal source remains unchanged (first Mjob):", df["Mjob"].iloc[0])
# Re-apply to the original DataFrame, as requested by the copy/view exercise.
df["Mjob"] = df["Mjob"].apply(capitalize_text)
df["Fjob"] = df["Fjob"].apply(capitalize_text)
print("\nUpdated original DataFrame:\n", df[["Mjob", "Fjob"]].tail())

def majority(age: int) -> bool:
    return age > 17

df["is_adult"] = df["age"].apply(majority)
print("\nAdult-status counts:\n", df["is_adult"].value_counts())
numeric_columns = df.select_dtypes(include="number").columns
scaled_numeric = df.copy()
scaled_numeric[numeric_columns] = scaled_numeric[numeric_columns] * 10
print("\nNumeric columns multiplied by 10 (demonstration):\n", scaled_numeric[numeric_columns].head())
