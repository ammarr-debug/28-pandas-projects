from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_chipotle, heading

heading("Project 28 — Indexing: Chipotle")
# The supplied source notebook has blank prompts for Steps 3–16. This is a
# documented replacement exercise covering the indexing topic in its title.
chipo = load_chipotle().reset_index(names="row_id")
chipo = chipo.set_index("row_id")
print("First five rows:\n", chipo.head())
print("\nStep 1 — label-based selection with loc:\n", chipo.loc[0])
print("\nStep 2 — position-based selection with iloc:\n", chipo.iloc[0])
print("\nStep 3 — inclusive label slice 5 through 10:\n", chipo.loc[5:10])
print("\nStep 4 — positional slice 5 through 9:\n", chipo.iloc[5:10])
print("\nStep 5 — select named columns:\n", chipo.loc[:, ["item_name", "quantity", "item_price"]].head())
print("\nStep 6 — boolean filtering with loc:\n", chipo.loc[chipo.item_price.gt(8), ["item_name", "item_price"]])
print("\nStep 7 — one cell with at:", chipo.at[0, "item_name"])
print("Step 8 — one cell with iat:", chipo.iat[0, 2])
print("\nStep 9 — rows with quantity above one:\n", chipo.loc[chipo.quantity.gt(1)].head())
order_indexed = chipo.reset_index().set_index("order_id").sort_index()
print("\nStep 10 — repeated order_id index, first order:\n", order_indexed.loc[1])
print("\nStep 11 — reset index:\n", order_indexed.reset_index().head())
print("\nStep 12 — sort by row_id descending:\n", chipo.sort_index(ascending=False).head())
print("\nStep 13 — multi-index by order_id and row_id:\n", chipo.reset_index().set_index(["order_id", "row_id"]).head())
print("\nBonus — item with the highest total quantity:\n", chipo.groupby("item_name").quantity.sum().sort_values(ascending=False).head(1))
