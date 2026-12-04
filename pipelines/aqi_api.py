import requests
from datetime import datetime

from config.config import AQICN_API_KEY, CITY


def fetch_aqi():

    url = (
        f"https://api.waqi.info/feed/{CITY}/?token={AQICN_API_KEY}"
    )

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"AQICN API Error: {response.text}")

    data = response.json()

    if data["status"] != "ok":
        raise Exception(f"AQICN Error: {data['data']}")

    iaqi = data["data"]["iaqi"]

    aqi_data = {
        "timestamp": datetime.now(),

        "aqi": data["data"]["aqi"],

        "pm25": iaqi.get("pm25", {}).get("v", None),

        "pm10": iaqi.get("pm10", {}).get("v", None),

        "co": iaqi.get("co", {}).get("v", None),

        "no2": iaqi.get("no2", {}).get("v", None),

        "so2": iaqi.get("so2", {}).get("v", None),

        "o3": iaqi.get("o3", {}).get("v", None),

        "aqi_temperature": iaqi.get("t", {}).get("v", None),

        "aqi_humidity": iaqi.get("h", {}).get("v", None),

        "aqi_pressure": iaqi.get("p", {}).get("v", None),

        "aqi_wind": iaqi.get("w", {}).get("v", None)
    }

    return aqi_data


if __name__ == "__main__":

    aqi = fetch_aqi()

    print(aqi)