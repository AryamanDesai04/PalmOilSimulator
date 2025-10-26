import pandas as pd
import numpy as np
import os

# Ensure 'data' folder exists
os.makedirs("data", exist_ok=True)

regions = ["North", "South", "East", "West"]
days = pd.date_range(start="2025-01-01", periods=30)

rows = []
for day in days:
    for region in regions:
        rows.append({
            "date": day,
            "region": region,
            "price_index": np.random.randint(95, 110),
            "farmer_income": np.random.randint(48000, 55000),
            "import_volume": np.random.randint(1800, 2200)
        })

df = pd.DataFrame(rows)
df.to_csv("data/palm_oil_data.csv", index=False)
print("✅ Dummy CSV generated successfully at data/palm_oil_data.csv")
print(df.head())
