from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_csv, heading

heading("Project 03 — Getting and Knowing Your Data: World Food Facts")
# For exact assignment results, place the complete Kaggle TSV at data/food_facts.tsv.
# The bundled sample only verifies the Pandas operations offline.
food = load_csv("food_facts.tsv", fallback="food_facts_sample.tsv", sep="\t", low_memory=False)
print("First five rows:\n", food.head())
print("\nNumber of observations:", len(food))
print("Number of columns:", len(food.columns))
print("Column names:\n", food.columns.tolist())
if len(food.columns) >= 105:
    column_105 = food.columns[104]
    print("\nName of the 105th column:", column_105)
    print("Data type of the 105th column:", food.iloc[:, 104].dtype)
else:
    print("The loaded file has fewer than 105 columns; use the complete World Food Facts TSV.")
print("\nIndex:", food.index)
if len(food) >= 19:
    product_column = "product_name" if "product_name" in food.columns else food.columns[0]
    print("Product name in the 19th observation:", food.iloc[18][product_column])
else:
    print("The loaded file has fewer than 19 observations; use the complete TSV for the original question.")
