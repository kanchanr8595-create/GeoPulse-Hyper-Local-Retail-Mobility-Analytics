
import pandas as pd
from pathlib import Path

input_file = Path(
    "data/processed/GeoPulse_Store_Proximity_Analysis.csv"
)

output_file = Path(
    "data/processed/GeoPulse_Location_Opportunity_Assessment.csv"
)

df = pd.read_csv(input_file)

existing = df[df["store_status"] == "existing"]
candidate = df[df["store_status"] == "candidate"]

if existing.empty or candidate.empty:
    raise ValueError("Existing stores or candidate location not found.")

metrics = {
    "Footfall Records": "footfall_records",
    "Unique Devices": "unique_devices",
    "500m Coverage Percentage": "within_500m_percentage",
    "Average Distance (m)": "average_distance_m"
}

results = []

for metric_name, column in metrics.items():
    existing_average = existing[column].mean()
    candidate_value = candidate[column].mean()

    difference = candidate_value - existing_average

    percentage_difference = (
        difference / existing_average * 100
        if existing_average != 0 else None
    )

    results.append({
        "metric": metric_name,
        "existing_store_average": round(existing_average, 2),
        "candidate_value": round(candidate_value, 2),
        "difference": round(difference, 2),
        "difference_percentage": (
            round(percentage_difference, 2)
            if percentage_difference is not None else None
        )
    })

report = pd.DataFrame(results)

output_file.parent.mkdir(parents=True, exist_ok=True)
report.to_csv(output_file, index=False)

print("\nLOCATION OPPORTUNITY ASSESSMENT")
print(report.to_string(index=False))

print(f"\nReport saved to: {output_file}")
