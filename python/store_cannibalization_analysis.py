
import pandas as pd

# Load processed GPS data
df = pd.read_csv("processed_gps_data.csv")

# Unique visitors per store
store_visitors = df.groupby("StoreID")["DeviceID"].nunique()

# Shared visitors between stores
stores = df["StoreID"].dropna().unique()

results = []

for i in range(len(stores)):
    for j in range(i + 1, len(stores)):
        store_a = stores[i]
        store_b = stores[j]

        visitors_a = set(df[df["StoreID"] == store_a]["DeviceID"])
        visitors_b = set(df[df["StoreID"] == store_b]["DeviceID"])

        shared = visitors_a.intersection(visitors_b)

        overlap = (
            len(shared) / len(visitors_a) * 100
            if len(visitors_a) > 0 else 0
        )

        results.append({
            "Store_A": store_a,
            "Store_B": store_b,
            "Shared_Visitors": len(shared),
            "Overlap_Percentage": round(overlap, 2)
        })

result_df = pd.DataFrame(results)

print(result_df)

result_df.to_csv(
    "store_cannibalization_results.csv",
    index=False
)
