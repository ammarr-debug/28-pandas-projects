from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import matplotlib.pyplot as plt
from common.data_utils import load_chipotle, heading, save_figure

heading("Project 17 — Visualization: Chipotle")
chipo = load_chipotle()
top_items = chipo.groupby("item_name")["quantity"].sum().sort_values(ascending=False).head(5)
fig, ax = plt.subplots(figsize=(9, 5))
top_items.sort_values().plot(kind="barh", ax=ax)
ax.set_xlabel("Quantity ordered")
ax.set_ylabel("Item")
ax.set_title("Top five Chipotle items by quantity")
save_figure(fig, 17, "top_five_items.png")

orders = chipo.assign(line_total=chipo.quantity * chipo.item_price).groupby("order_id").agg(
    order_price=("line_total", "sum"), items_ordered=("quantity", "sum")
)
fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(orders["order_price"], orders["items_ordered"], alpha=0.7)
ax.set_xlabel("Order price ($)")
ax.set_ylabel("Items ordered")
ax.set_title("Number of items ordered per order price")
ax.set_ylim(bottom=0)
save_figure(fig, 17, "items_per_order_price.png")
plt.close("all")
print("\nTop five items:\n", top_items)
print("\nOrder-level summary:\n", orders.head())
