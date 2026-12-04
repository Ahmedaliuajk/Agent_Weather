import os
import requests
from dotenv import load_dotenv

load_dotenv()

city = os.getenv("CITY")
weather_key = os.getenv("OPENWEATHER_API_KEY")
aqi_key = os.getenv("AQICN_API_KEY")

# Add these three lines
print("City:", city)
print("Weather Key:", weather_key)
print("AQICN Key:", aqi_key)

# -------------------------
# Test OpenWeather API
# -------------------------

weather_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_key}&units=metric"

weather = requests.get(weather_url)

print("OpenWeather Status:", weather.status_code)

if weather.status_code == 200:
    data = weather.json()
    print("Temperature:", data["main"]["temp"])
    print("Humidity:", data["main"]["humidity"])
else:
    print(weather.text)

# -------------------------
# Test AQICN API
# -------------------------

aqi_url = f"https://api.waqi.info/feed/{city}/?token={aqi_key}"

aqi = requests.get(aqi_url)

print("\nAQICN Status:", aqi.status_code)

data = aqi.json()

import json
print(json.dumps(data, indent=4))



