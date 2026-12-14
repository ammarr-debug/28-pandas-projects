from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import matplotlib.pyplot as plt
from common.data_utils import load_csv, heading, save_figure

heading("Project 20 — Visualization: Tips")
tips = load_csv("tips.csv").drop(columns="Unnamed: 0", errors="ignore")
fig, ax = plt.subplots(figsize=(7, 5))
ax.hist(tips.total_bill, bins=15, edgecolor="black")
ax.set_xlabel("Total bill")
ax.set_ylabel("Frequency")
ax.set_title("Distribution of total bills")
save_figure(fig, 20, "total_bill_histogram.png")
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(tips.total_bill, tips.tip, alpha=0.65)
ax.set_xlabel("Total bill")
ax.set_ylabel("Tip")
ax.set_title("Total bill vs tip")
save_figure(fig, 20, "bill_vs_tip.png")
fig, ax = plt.subplots(figsize=(7, 5))
points = ax.scatter(tips.total_bill, tips.tip, s=tips["size"] * 30, alpha=0.5)
ax.set_xlabel("Total bill")
ax.set_ylabel("Tip")
ax.set_title("Total bill vs tip (marker size represents party size)")
save_figure(fig, 20, "bill_tip_party_size.png")
fig, ax = plt.subplots(figsize=(8, 5))
tips.boxplot(column="total_bill", by="day", ax=ax)
ax.set_title("Total bill by day")
ax.set_xlabel("Day")
ax.set_ylabel("Total bill")
fig.suptitle("")
save_figure(fig, 20, "bill_by_day.png")
fig, ax = plt.subplots(figsize=(8, 5))
for sex, group in tips.groupby("sex"):
    y = group.day.astype("category").cat.codes
    ax.scatter(group.tip, y, alpha=0.6, label=sex)
ax.set_yticks(range(len(tips.day.astype("category").cat.categories)))
ax.set_yticklabels(tips.day.astype("category").cat.categories)
ax.set_xlabel("Tip")
ax.set_ylabel("Day")
ax.set_title("Tip by day, separated by sex")
ax.legend(title="Sex")
save_figure(fig, 20, "tip_by_day_and_sex.png")
fig, ax = plt.subplots(figsize=(9, 5))
labels, groups = [], []
for day in ["Thur", "Fri", "Sat", "Sun"]:
    for time in ["Lunch", "Dinner"]:
        values = tips.loc[tips.day.eq(day) & tips.time.eq(time), "total_bill"]
        if not values.empty:
            labels.append(f"{day}\n{time}")
            groups.append(values)
ax.boxplot(groups, labels=labels)
ax.set_xlabel("Day and time")
ax.set_ylabel("Total bill")
ax.set_title("Total bill by day and meal time")
save_figure(fig, 20, "bill_by_day_and_time.png")
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, time in zip(axes, ["Dinner", "Lunch"]):
    ax.hist(tips.loc[tips.time.eq(time), "tip"], bins=12, edgecolor="black")
    ax.set_title(time)
    ax.set_xlabel("Tip")
axes[0].set_ylabel("Frequency")
fig.suptitle("Tip distributions by meal time")
save_figure(fig, 20, "tip_histograms_by_time.png")
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, sex in zip(axes, ["Male", "Female"]):
    subset = tips.loc[tips.sex.eq(sex)]
    for smoker, group in subset.groupby("smoker"):
        ax.scatter(group.total_bill, group.tip, alpha=0.6, label=f"Smoker: {smoker}")
    ax.set_title(sex)
    ax.set_xlabel("Total bill")
    ax.legend(fontsize=8)
axes[0].set_ylabel("Tip")
fig.suptitle("Total bill vs tip by sex and smoking status")
save_figure(fig, 20, "bill_tip_by_sex_smoker.png")
fig, ax = plt.subplots(figsize=(7, 5))
tips.groupby("day").tip.mean().reindex(["Thur", "Fri", "Sat", "Sun"]).plot(kind="bar", ax=ax)
ax.set_ylabel("Average tip")
ax.set_title("Bonus: average tip by day")
save_figure(fig, 20, "bonus_average_tip_by_day.png")
plt.close("all")
print("\nTips dataset shape:", tips.shape)
