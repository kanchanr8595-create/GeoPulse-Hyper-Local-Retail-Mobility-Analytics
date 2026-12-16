
import pandas as pd

# Load store performance data
df = pd.read_csv("store_performance_summary.csv")

# Calculate total visitors
df["Total_Visitors"] = df["Morning"] + df["Evening"]

# Identify highest traffic store
highest_store = df.loc[
    df["Total_Visitors"].idxmax()
]

# Identify lowest traffic store
lowest_store = df.loc[
    df["Total_Visitors"].idxmin()
]

# Generate business insights
print("GEOPULSE - BUSINESS INSIGHTS")
print("----------------------------")

print(
    "Highest Traffic Store:",
    highest_store["StoreID"]
)

print(
    "Highest Store Visitors:",
    highest_store["Total_Visitors"]
)

print(
    "Lowest Traffic Store:",
    lowest_store["StoreID"]
)

print(
    "Lowest Store Visitors:",
    lowest_store["Total_Visitors"]
)

print("\nBUSINESS RECOMMENDATIONS")

print("1. Focus marketing on low-traffic stores.")
print("2. Allocate staff based on peak traffic.")
print("3. Monitor customer overlap between stores.")
print("4. Use traffic patterns for store planning.")

# Save insights
insights = pd.DataFrame({
    "Metric": [
        "Highest Traffic Store",
        "Highest Store Visitors",
        "Lowest Traffic Store",
        "Lowest Store Visitors"
    ],
    "Value": [
        highest_store["StoreID"],
        highest_store["Total_Visitors"],
        lowest_store["StoreID"],
        lowest_store["Total_Visitors"]
    ]
})

insights.to_csv(
    "business_insights_summary.csv",
    index=False
)

print("\nBusiness Insights Analysis Completed!")
