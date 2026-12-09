
import pandas as pd

# Load processed GPS data
df = pd.read_csv("processed_gps_data.csv")

# Convert timestamp
df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# Extract hour
df["Hour"] = df["Timestamp"].dt.hour

# Categorize time
def time_period(hour):
    if 6 <= hour < 12:
        return "Morning"
    elif 17 <= hour < 22:
        return "Evening"
    else:
        return "Other"

df["Time_Period"] = df["Hour"].apply(time_period)

# Unique visitors by store and time
traffic = df.groupby(
    ["StoreID", "Time_Period"]
)["DeviceID"].nunique().reset_index()

traffic.columns = [
    "StoreID",
    "Time_Period",
    "Unique_Visitors"
]

print(traffic)

# Save result
traffic.to_csv(
    "morning_evening_traffic.csv",
    index=False
)
