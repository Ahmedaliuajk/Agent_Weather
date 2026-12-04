import os
import pandas as pd

from pipelines.weather_api import fetch_weather
from pipelines.aqi_api import fetch_aqi
from pipelines.merge_data import merge_weather_aqi


def save_csv(data, filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    df = pd.DataFrame([data])

    if os.path.exists(filename):
        old = pd.read_csv(filename)
        df = pd.concat([old, df], ignore_index=True)

    df.to_csv(filename, index=False)


def run_pipeline():

    print("Fetching Weather...")
    weather = fetch_weather()

    print("Fetching AQI...")
    aqi = fetch_aqi()

    print("Merging Data...")
    merged = merge_weather_aqi(weather, aqi)

    print("Saving Weather...")
    save_csv(weather, "data/raw/weather_raw.csv")

    print("Saving AQI...")
    save_csv(aqi, "data/raw/aqi_raw.csv")

    print("Saving Merged...")
    save_csv(merged, "data/raw/merged_weather.csv")

    print("Pipeline Completed Successfully!")


if __name__ == "__main__":
    run_pipeline()