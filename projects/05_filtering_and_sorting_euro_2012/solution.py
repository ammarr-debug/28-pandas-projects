from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import load_csv, heading

heading("Project 05 — Filtering and Sorting: Euro 2012")
euro12 = load_csv("Euro_2012_stats_TEAM.csv")
print("Goals column:\n", euro12["Goals"])
print("\nNumber of teams:", euro12["Team"].nunique())
print("Number of columns:", euro12.shape[1])
discipline = euro12[["Team", "Yellow Cards", "Red Cards"]].copy()
print("\nDiscipline table:\n", discipline)
print("\nSorted by red cards, then yellow cards:\n", discipline.sort_values(["Red Cards", "Yellow Cards"], ascending=[False, False]))
print("\nMean yellow cards per team:", round(discipline["Yellow Cards"].mean(), 2))
print("\nTeams scoring more than 6 goals:\n", euro12.loc[euro12.Goals.gt(6), ["Team", "Goals"]])
print("\nTeams beginning with G:\n", euro12.loc[euro12.Team.str.startswith("G"), "Team"])
print("\nFirst seven columns:\n", euro12.iloc[:, :7].head())
print("\nAll columns except the last three:\n", euro12.iloc[:, :-3].head())
print("\nShooting accuracy for England, Italy and Russia:\n", euro12.loc[euro12.Team.isin(["England", "Italy", "Russia"]), ["Team", "Shooting Accuracy"]])
