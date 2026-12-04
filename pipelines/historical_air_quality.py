import requests
import pandas as pd
import os

LATITUDE = 33.6844
LONGITUDE = 73.0479

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"

url = (
    "https://air-quality-api.open-meteo.com/v1/air-quality?"
    f"latitude={LATITUDE}"
    f"&longitude={LONGITUDE}"
    f"&start_date={START_DATE}"
    f"&end_date={END_DATE}"
    "&hourly="
    "pm2_5,"
    "pm10,"
    "carbon_monoxide,"
    "nitrogen_dioxide,"
    "sulphur_dioxide,"
    "ozone,"
    "uv_index,"
    "european_aqi"
)

print("Downloading historical air quality...")

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

hourly = data["hourly"]

df = pd.DataFrame({
    "timestamp": hourly["time"],
    "pm25": hourly["pm2_5"],
    "pm10": hourly["pm10"],
    "co": hourly["carbon_monoxide"],
    "no2": hourly["nitrogen_dioxide"],
    "so2": hourly["sulphur_dioxide"],
    "o3": hourly["ozone"],
    "uv_index": hourly["uv_index"],
    "aqi": hourly["european_aqi"]
})

os.makedirs("data/historical", exist_ok=True)

df.to_csv(
    "data/historical/historical_air_quality.csv",
    index=False
)

print(df.head())

print("Rows:", len(df))

print("Historical Air Quality Saved.")