
import pandas as pd
import os

print("GEOPULSE - FINAL PROJECT VALIDATION")
print("----------------------------------")

files = [
    "store_cannibalization_results.csv",
    "morning_evening_traffic.csv",
    "store_performance_summary.csv",
    "retail_kpi_summary.csv",
    "business_insights_summary.csv"
]

for file in files:
    if os.path.exists(file):
        df = pd.read_csv(file)

        print("\nFile:", file)
        print("Rows:", len(df))
        print("Columns:", list(df.columns))
        print("Missing Values:", df.isnull().sum().sum())
        print("Duplicate Rows:", df.duplicated().sum())

    else:
        print("\nFile not found:", file)

print("\nFinal Validation Completed!")
