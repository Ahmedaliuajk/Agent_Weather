import pandas as pd

# Read historical data
df = pd.read_csv("data/historical/historical_weather.csv")

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

df.to_csv(
    "data/historical/historical_weather_clean.csv",
    index=False
)