import pandas as pd
import numpy as np
from datetime import datetime, timedelta

num_days = 365
regions = ["North", "South", "East", "West"]
start_date = datetime(2024, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(num_days)]
data = []

for date in dates:
    for region in regions:
        import_volume = np.random.randint(500, 1500)
        export_volume = np.random.randint(100, 400)
        tariff_rate = np.random.choice([0, 5, 10, 15, 20])
        price_index = np.round(np.random.uniform(50, 150), 2)
        data.append([date.strftime("%Y-%m-%d"), import_volume, export_volume, tariff_rate, price_index, region])

df = pd.DataFrame(data, columns=["date", "import_volume", "export_volume", "tariff_rate", "price_index", "region"])
df.to_csv("data/mock_data.csv", index=False)
print("Mock dataset created at data/mock_data.csv")
