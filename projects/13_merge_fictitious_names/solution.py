from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from common.data_utils import heading
import pandas as pd

heading("Project 13 — Merge: Fictitious Names")
raw_data_1 = {"subject_id": ["1", "2", "3", "4", "5"], "first_name": ["Alex", "Amy", "Allen", "Alice", "Ayoung"], "last_name": ["Anderson", "Ackerman", "Ali", "Aoni", "Atiches"]}
raw_data_2 = {"subject_id": ["4", "5", "6", "7", "8"], "first_name": ["Billy", "Brian", "Bran", "Bryce", "Betty"], "last_name": ["Bonder", "Black", "Balwner", "Brice", "Btisan"]}
raw_data_3 = {"subject_id": ["1", "2", "3", "4", "5", "7", "8", "9", "10", "11"], "test_id": [51, 15, 15, 61, 16, 14, 15, 1, 61, 16]}
data1, data2, data3 = pd.DataFrame(raw_data_1), pd.DataFrame(raw_data_2), pd.DataFrame(raw_data_3)
all_data = pd.concat([data1, data2], axis=0, ignore_index=True)
all_data_col = pd.concat([data1, data2], axis=1)
print("Rows combined:\n", all_data)
print("\nColumns combined:\n", all_data_col)
print("\ndata3:\n", data3)
print("\nMerge all_data with data3 (inner join):\n", pd.merge(all_data, data3, on="subject_id", how="inner"))
print("\nOnly subject IDs common to data1 and data2:\n", pd.merge(data1, data2, on="subject_id", how="inner", suffixes=("_1", "_2")))
print("\nAll subject IDs from data1 and data2 (outer join):\n", pd.merge(data1, data2, on="subject_id", how="outer", suffixes=("_1", "_2")))
