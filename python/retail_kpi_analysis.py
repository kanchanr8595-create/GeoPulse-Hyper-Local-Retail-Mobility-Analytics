
import pandas as pd

# Load processed traffic data
df = pd.read_csv("morning_evening_traffic.csv")

# Calculate KPIs
total_visitors = df["Unique_Visitors"].sum()

total_stores = df["StoreID"].nunique()

morning_visitors = df.loc[
    df["Time_Period"] == "Morning",
    "Unique_Visitors"
].sum()

evening_visitors = df.loc[
    df["Time_Period"] == "Evening",
    "Unique_Visitors"
].sum()

# Calculate traffic percentage
morning_percentage = (
    morning_visitors / total_visitors * 100
    if total_visitors else 0
)

evening_percentage = (
    evening_visitors / total_visitors * 100
    if total_visitors else 0
)

# Display KPI results
print("GEO PULSE - RETAIL ANALYTICS KPIs")
print("--------------------------------")
print("Total Visitors:", total_visitors)
print("Total Stores:", total_stores)
print("Morning Visitors:", morning_visitors)
print("Evening Visitors:", evening_visitors)
print("Morning Traffic %:", round(morning_percentage, 2))
print("Evening Traffic %:", round(evening_percentage, 2))

# Save KPI summary
kpi_data = {
    "KPI": [
        "Total Visitors",
        "Total Stores",
        "Morning Visitors",
        "Evening Visitors",
        "Morning Traffic %",
        "Evening Traffic %"
    ],
    "Value": [
        total_visitors,
        total_stores,
        morning_visitors,
        evening_visitors,
        round(morning_percentage, 2),
        round(evening_percentage, 2)
    ]
}

kpi_df = pd.DataFrame(kpi_data)
kpi_df.to_csv("retail_kpi_summary.csv", index=False)

print("KPI Analysis Completed!")
