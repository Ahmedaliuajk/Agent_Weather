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

# Raw Weather Feature Group
FEATURE_GROUP_NAME = "weather_features"
FEATURE_GROUP_VERSION = 1

# Forecast Feature Group
FORECAST_FEATURE_GROUP = "weather_forecasts"
FORECAST_VERSION = 1

# Drift Feature Group
DRIFT_FEATURE_GROUP = "weather_drift"
DRIFT_VERSION = 1

# Agent Logs Feature Group
AGENT_LOGS_FEATURE_GROUP = "agent_logs"
AGENT_LOGS_VERSION = 1

# Alerts Feature Group
ALERTS_FEATURE_GROUP = "weather_alerts"
ALERTS_VERSION = 1

# Reports Feature Group
REPORTS_FEATURE_GROUP = "weather_reports"
REPORTS_VERSION = 1