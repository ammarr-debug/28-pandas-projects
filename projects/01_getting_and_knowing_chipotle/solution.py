from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_chipotle, heading

heading("Project 01 — Getting and Knowing Your Data: Chipotle")
chipo = load_chipotle()
print("First 10 rows:\n", chipo.head(10))
print("\nObservations and columns:", chipo.shape)
print("Column names:", chipo.columns.tolist())
print("Index:", chipo.index)

item_totals = chipo.groupby("item_name")["quantity"].sum().sort_values(ascending=False)
print("\nMost-ordered item:", item_totals.index[0])
print("Quantity of most-ordered item:", int(item_totals.iloc[0]))

choice_totals = chipo["choice_description"].dropna().value_counts()
print("\nMost common choice description:", choice_totals.index[0] if not choice_totals.empty else "No descriptions")
print("Total quantity ordered:", int(chipo["quantity"].sum()))
print("item_price dtype after cleaning:", chipo["item_price"].dtype)

chipo["line_revenue"] = chipo["quantity"] * chipo["item_price"]
revenue = chipo["line_revenue"].sum()
orders = chipo["order_id"].nunique()
print(f"\nRevenue in the dataset: ${revenue:,.2f}")
print("Number of orders:", orders)
print(f"Average revenue per order: ${revenue / orders:,.2f}" if orders else "Average revenue per order: N/A")
print("Number of distinct items sold:", chipo["item_name"].nunique())
