import pandas as pd
import sys

df = pd.read_csv("data.csv")

missing = df.isnull().sum().sum()

if missing > 0:
    print("Data Quality Check Failed: Missing values found")
    sys.exit(1)
else:
    print("Data Quality Check Passed")