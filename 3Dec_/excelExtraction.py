from pathlib import Path
import pandas as pd

path = Path(__file__).resolve().parent / "sample pdf" / "student_marks_100.xlsx"
sheets = pd.read_excel(path, sheet_name=None)
print(list(sheets.keys()))