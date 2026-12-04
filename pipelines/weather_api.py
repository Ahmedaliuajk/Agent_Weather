import requests
from datetime import datetime

from config.config import OPENWEATHER_API_KEY, CITY


def fetch_weather():

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={CITY}"
        f"&appid={OPENWEATHER_API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"OpenWeather API Error: {response.text}")

    data = response.json()

    weather_data = {
        "timestamp": datetime.now(),
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "wind_direction": data["wind"]["deg"],
        "clouds": data["clouds"]["all"],
        "weather": data["weather"][0]["description"],
        "rain": data.get("rain", {}).get("1h", 0)
    }

    return weather_data


if __name__ == "__main__":
    weather = fetch_weather()
    print(weather)


