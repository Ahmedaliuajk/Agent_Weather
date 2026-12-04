from pipelines.weather_api import fetch_weather
from pipelines.aqi_api import fetch_aqi


def merge_weather_aqi(weather, aqi):
    """
    Merge weather and AQI data into a single dictionary.
    """

    merged_data = {
        **weather,
        **aqi
    }

    return merged_data


if __name__ == "__main__":
    print("This file is intended to be imported into weather_pipeline.py.")