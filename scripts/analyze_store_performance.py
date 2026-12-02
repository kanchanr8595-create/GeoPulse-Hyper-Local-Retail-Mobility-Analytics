
import pandas as pd
from pathlib import Path

input_file = Path("data/processed/GeoPulse_Store_Proximity_Analysis.csv")
output_file = Path("data/processed/GeoPulse_Store_Performance_Ranking.csv")

df = pd.read_csv(input_file)

required_columns = [
    "store_id",
    "store_name",
    "store_status",
    "footfall_records",
    "unique_devices",
    "average_distance_m",
    "pings_within_500m",
    "within_500m_percentage"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing required columns: {missing}")

if df.empty:
    raise ValueError("Input file contains no store records.")

numeric_columns = [
    "footfall_records",
    "unique_devices",
    "average_distance_m",
    "pings_within_500m",
    "within_500m_percentage"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="raise")

if (df["footfall_records"] < 0).any():
    raise ValueError("Footfall cannot be negative.")

if (df["unique_devices"] > df["footfall_records"]).any():
    raise ValueError("Unique devices cannot exceed footfall records.")

if (df["pings_within_500m"] > df["footfall_records"]).any():
    raise ValueError("500m pings cannot exceed total footfall.")

df["performance_rank"] = (
    df["footfall_records"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

df["visitor_to_footfall_percentage"] = (
    df["unique_devices"] /
    df["footfall_records"].replace(0, float("nan")) * 100
).round(2)

df["business_insight"] = df.apply(
    lambda row: (
        "Strong catchment performance"
        if row["within_500m_percentage"] >= 80
        else "Needs catchment improvement"
    ),
    axis=1
)

df = df.sort_values(
    by=["performance_rank", "within_500m_percentage"],
    ascending=[True, False]
)

output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("\nSTORE PERFORMANCE RANKING")
print(df.to_string(index=False))

print(f"\nReport saved: {output_file}")
