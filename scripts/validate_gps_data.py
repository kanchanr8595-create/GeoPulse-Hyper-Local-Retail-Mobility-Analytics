


import csv
from pathlib import Path

input_file = Path("data/raw/GeoPulse_500_Synthetic_GPS_Pings.csv")

required_columns = [
    "ping_id", "device_id", "latitude", "longitude",
    "timestamp", "gps_accuracy_m", "is_anonymized",
    "nearest_store_distance_m"
]

with input_file.open("r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        raise ValueError("GPS dataset has no headers")

    missing_columns = [
        col for col in required_columns
        if col not in reader.fieldnames
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    rows = list(reader)

if not rows:
    raise ValueError("GPS dataset is empty")


def is_valid_number(value):
    try:
        number = float(value)
        return number == number and abs(number) != float("inf")
    except (ValueError, TypeError):
        return False


duplicate_ids = len(rows) - len(set(
    row["ping_id"] for row in rows
))

missing_values = sum(
    1 for row in rows for col in required_columns
    if not row.get(col, "").strip()
)

invalid_coordinates = 0
invalid_gps_accuracy = 0
invalid_store_distances = 0
non_anonymized = 0

for row in rows:
    lat = row["latitude"].strip()
    lon = row["longitude"].strip()
    accuracy = row["gps_accuracy_m"].strip()
    distance = row["nearest_store_distance_m"].strip()

    if not is_valid_number(lat) or not is_valid_number(lon):
        invalid_coordinates += 1
    elif not (-90 <= float(lat) <= 90) or not (-180 <= float(lon) <= 180):
        invalid_coordinates += 1

    if not is_valid_number(accuracy) or (
        is_valid_number(accuracy) and float(accuracy) < 0
    ):
        invalid_gps_accuracy += 1

    if not is_valid_number(distance) or (
        is_valid_number(distance) and float(distance) < 0
    ):
        invalid_store_distances += 1

    if row["is_anonymized"].strip().lower() != "true":
        non_anonymized += 1

checks = {
    "Total GPS records": len(rows),
    "Duplicate ping IDs": duplicate_ids,
    "Missing required values": missing_values,
    "Invalid coordinates": invalid_coordinates,
    "Invalid GPS accuracy": invalid_gps_accuracy,
    "Invalid store distances": invalid_store_distances,
    "Non-anonymized records": non_anonymized
}

print("\nGEOPULSE GPS DATA QUALITY REPORT")
print("--------------------------------")

for name, value in checks.items():
    print(f"{name}: {value}")

print("\nRESULT: CHECK COMPLETE")
