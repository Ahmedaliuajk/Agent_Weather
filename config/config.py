from dotenv import load_dotenv
import os

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
AQICN_API_KEY = os.getenv("AQICN_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HOPSWORKS_API_KEY = os.getenv("HOPSWORKS_API_KEY")
CITY = os.getenv("CITY")


# Hopsworks Configuration

PROJECT_NAME = "AgentWeather"

FEATURE_GROUP_NAME = "weather_features"
FEATURE_GROUP_VERSION = 1

MODEL_NAME = "lstm_model"

FORECAST_FEATURE_GROUP = "weather_forecasts"

FORECAST_VERSION = 1

DRIFT_FEATURE_GROUP = "weather_drift"

DRIFT_VERSION = 1