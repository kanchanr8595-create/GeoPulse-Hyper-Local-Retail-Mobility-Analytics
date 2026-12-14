
import pandas as pd
import matplotlib.pyplot as plt

# Load processed data
df = pd.read_csv("morning_evening_traffic.csv")

# Store-wise traffic comparison
traffic = df.pivot_table(
    index="StoreID",
    columns="Time_Period",
    values="Unique_Visitors",
    aggfunc="sum",
    fill_value=0
)

# Visualization 1: Morning vs Evening Traffic
traffic.plot(kind="bar", figsize=(10, 5))

plt.title("GeoPulse - Morning vs Evening Traffic")
plt.xlabel("Store ID")
plt.ylabel("Unique Visitors")
plt.xticks(rotation=0)
plt.legend(title="Time Period")
plt.tight_layout()
plt.savefig("morning_evening_chart.png")
plt.show()

# Visualization 2: Total Store Traffic
traffic["Total_Visitors"] = traffic.sum(axis=1)

traffic["Total_Visitors"].plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("GeoPulse - Store-wise Total Traffic")
plt.xlabel("Store ID")
plt.ylabel("Total Visitors")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("store_traffic_chart.png")
plt.show()

print("Dashboard visualizations completed!")
