import requests
import pandas as pd
import os

# Islamabad Coordinates
LATITUDE = 33.6844
LONGITUDE = 73.0479

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"

url = (
    "https://archive-api.open-meteo.com/v1/archive?"
    f"latitude={LATITUDE}"
    f"&longitude={LONGITUDE}"
    f"&start_date={START_DATE}"
    f"&end_date={END_DATE}"
    "&hourly="
    "temperature_2m,"
    "relative_humidity_2m,"
    "precipitation,"
    "pressure_msl,"
    "cloud_cover,"
    "wind_speed_10m,"
    "wind_direction_10m"
)

print("Downloading historical weather data...")

response = requests.get(url)

if response.status_code != 200:
    raise Exception("Could not fetch historical data.")

data = response.json()

hourly = data["hourly"]

df = pd.DataFrame({
    "timestamp": hourly["time"],
    "temperature": hourly["temperature_2m"],
    "humidity": hourly["relative_humidity_2m"],
    "precipitation": hourly["precipitation"],
    "pressure": hourly["pressure_msl"],
    "clouds": hourly["cloud_cover"],
    "wind_speed": hourly["wind_speed_10m"],
    "wind_direction": hourly["wind_direction_10m"]
})

os.makedirs("data/historical", exist_ok=True)

df.to_csv(
    "data/historical/historical_weather.csv",
    index=False
)

print(df.head())

print(f"\nDownloaded {len(df)} rows.")

print("Historical weather saved successfully!")