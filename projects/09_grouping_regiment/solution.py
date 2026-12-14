from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import heading
import pandas as pd

heading("Project 09 — GroupBy: Regiment")
raw_data = {
    "regiment": ["Nighthawks", "Nighthawks", "Nighthawks", "Nighthawks", "Dragoons", "Dragoons", "Dragoons", "Dragoons", "Scouts", "Scouts", "Scouts", "Scouts"],
    "company": ["1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd"],
    "name": ["Miller", "Jacobson", "Ali", "Milner", "Cooze", "Jacon", "Ryaner", "Sone", "Sloan", "Piger", "Riani", "Ali"],
    "preTestScore": [4, 24, 31, 2, 3, 4, 24, 31, 2, 3, 2, 3],
    "postTestScore": [25, 94, 57, 62, 70, 25, 94, 57, 62, 70, 62, 70],
}
regiment = pd.DataFrame(raw_data)
print("Mean pre-test score for Nighthawks:", regiment.loc[regiment.regiment.eq("Nighthawks"), "preTestScore"].mean())
print("\nGeneral statistics by company:\n", regiment.groupby("company").describe())
print("\nMean pre-test score by company:\n", regiment.groupby("company")["preTestScore"].mean())
print("\nMean scores by regiment and company:\n", regiment.groupby(["regiment", "company"])["preTestScore"].mean())
print("\nSame result without hierarchical index:\n", regiment.groupby(["regiment", "company"], as_index=False)["preTestScore"].mean())
groups = regiment.groupby(["regiment", "company"])
print("\nGroup object:", groups)
print("\nObservation count per regiment/company:\n", groups.size())
print("\nIterating over groups:")
for group_name, group_data in groups:
    print(f"\nGroup: {group_name}\n{group_data}")
