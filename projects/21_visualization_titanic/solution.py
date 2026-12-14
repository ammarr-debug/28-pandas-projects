from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import matplotlib.pyplot as plt
from common.data_utils import load_csv, heading, save_figure

heading("Project 21 — Visualization: Titanic")
titanic = load_csv("titanic_train.csv").set_index("PassengerId")
sex_counts = titanic["Sex"].value_counts()
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(sex_counts, labels=sex_counts.index, autopct="%1.1f%%", startangle=90)
ax.set_title("Passenger proportion by sex")
save_figure(fig, 21, "passenger_sex_pie.png")
fig, ax = plt.subplots(figsize=(8, 5))
for sex, group in titanic.dropna(subset=["Age", "Fare"]).groupby("Sex"):
    ax.scatter(group.Age, group.Fare, alpha=0.55, label=sex)
ax.set_xlabel("Age")
ax.set_ylabel("Fare")
ax.set_title("Fare vs age, separated by sex")
ax.legend(title="Sex")
save_figure(fig, 21, "fare_vs_age.png")
print("\nNumber of passengers who survived:", int(titanic["Survived"].sum()))
fig, ax = plt.subplots(figsize=(7, 5))
ax.hist(titanic.Fare.dropna(), bins=25, edgecolor="black")
ax.set_xlabel("Fare")
ax.set_ylabel("Frequency")
ax.set_title("Distribution of passenger fares")
save_figure(fig, 21, "fare_histogram.png")
fig, ax = plt.subplots(figsize=(7, 5))
titanic.groupby("Pclass").Survived.mean().plot(kind="bar", ax=ax)
ax.set_xlabel("Passenger class")
ax.set_ylabel("Survival rate")
ax.set_title("Bonus: survival rate by passenger class")
save_figure(fig, 21, "bonus_survival_by_class.png")
plt.close("all")
