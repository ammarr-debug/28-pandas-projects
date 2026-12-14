from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_chipotle, heading

heading("Project 04 — Filtering and Sorting: Chipotle")
chipo = load_chipotle()
print("Number of distinct products with a listed price above $10:", chipo.loc[chipo.item_price > 10, "item_name"].nunique())
print("\nDistinct item names and prices:\n", chipo[["item_name", "item_price"]].drop_duplicates().sort_values("item_name"))
print("\nSorted by item name:\n", chipo.sort_values("item_name").head(20))
max_price = chipo["item_price"].max()
print("\nMost expensive line(s):\n", chipo.loc[chipo.item_price.eq(max_price), ["item_name", "quantity", "item_price"]])
veggie = chipo.loc[chipo.item_name.eq("Veggie Salad Bowl"), "quantity"].sum()
print("Total Veggie Salad Bowls ordered:", int(veggie))
canned_multiple = chipo.loc[chipo.item_name.eq("Canned Soda") & chipo.quantity.gt(1)]
print("Rows where more than one Canned Soda was ordered:", len(canned_multiple))
print("Total Canned Sodas in those rows:", int(canned_multiple.quantity.sum()))
