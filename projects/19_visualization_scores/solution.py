from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import matplotlib.pyplot as plt
import pandas as pd
from common.data_utils import heading, save_figure

heading("Project 19 — Visualization: Scores")
scores = pd.DataFrame({
    "first_name": ["Jason", "Molly", "Tina", "Jake", "Amy"],
    "last_name": ["Miller", "Jacobson", "Ali", "Milner", "Cooze"],
    "age": [42, 52, 36, 24, 73],
    "preTestScore": [4, 24, 31, 2, 3],
    "postTestScore": [25, 94, 57, 62, 70],
    "sex": ["M", "F", "F", "M", "F"],
})
print("Scores DataFrame:\n", scores)
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(scores.preTestScore, scores.postTestScore, s=scores.age * 8, alpha=0.6)
ax.set_xlabel("Pre-test score")
ax.set_ylabel("Post-test score")
ax.set_title("Pre-test vs post-test (marker size represents age)")
save_figure(fig, 19, "scores_by_age.png")
fig, ax = plt.subplots(figsize=(7, 5))
for sex, group in scores.groupby("sex"):
    ax.scatter(group.preTestScore, group.postTestScore, s=group.postTestScore * 4.5, alpha=0.65, label=sex)
ax.set_xlabel("Pre-test score")
ax.set_ylabel("Post-test score")
ax.set_title("Pre-test vs post-test (size = 4.5 × post-test; grouped by sex)")
ax.legend(title="Sex")
save_figure(fig, 19, "scores_by_sex.png")
plt.close("all")
