import pandas as pd
import os

weather = pd.read_csv("data/historical/historical_weather.csv")

air = pd.read_csv("data/historical/historical_air_quality.csv")

merged = pd.merge(
    weather,
    air,
    on="timestamp",
    how="inner"
)

os.makedirs("data/historical", exist_ok=True)

merged.to_csv(
    "data/historical/historical_merged.csv",
    index=False
)

print("Merged Shape:", merged.shape)

print()

print(merged.head())