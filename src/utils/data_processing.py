import os
import pandas as pd
import numpy as np


def generate_dummy_data():
    """
    Generates realistic dummy palm oil simulation data and saves it as CSV.
    Automatically called if data file is missing or corrupted.
    """
    os.makedirs("data", exist_ok=True)
    regions = ["North", "South", "East", "West"]
    days = pd.date_range(start="2025-01-01", periods=60)

    rows = []
    for day in days:
        for region in regions:
            rows.append({
                "date": day,
                "region": region,
                "price_index": np.random.randint(95, 115),
                "farmer_income": np.random.randint(48000, 55000),
                "import_volume": np.random.randint(1800, 2200)
            })

    df = pd.DataFrame(rows)
    df.to_csv("data/palm_oil_data.csv", index=False)
    print("✅ Dummy CSV generated successfully at data/palm_oil_data.csv")
    return df


def load_and_clean_data(file_path: str):
    """
    Loads and cleans the palm oil data. Regenerates data if missing or malformed.
    """
    if not os.path.exists(file_path):
        print(f"⚠️ Data file not found at {file_path}. Generating dummy data...")
        return generate_dummy_data()

    df = pd.read_csv(file_path)

    expected_cols = {"date", "region", "price_index", "farmer_income", "import_volume"}
    if not expected_cols.issubset(set(df.columns)):
        print("⚠️ Invalid or missing columns. Regenerating dummy data...")
        return generate_dummy_data()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df.dropna(subset=["date"], inplace=True)
    return df
