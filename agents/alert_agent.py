import time

from utils.logger import AgentLogger

from agents.thresholds import *


class AlertAgent:

    def __init__(self):

        self.alerts = []

        self.logger = AgentLogger()

        self.logger.connect()

    ############################################################
    # Check Temperature
    ############################################################

    def check_temperature(self, forecast):
        temperature = forecast.get("temperature", 0)

        if temperature >= HIGH_TEMP:

            self.alerts.append(
                "🔥 High Temperature Warning"
            )

        elif temperature <= LOW_TEMP:

            self.alerts.append(
                "🥶 Low Temperature Warning"
            )

    ############################################################
    # Check AQI
    ############################################################

    def check_aqi(self, forecast):

        aqi = forecast.get("aqi", 0)

        if aqi >= HIGH_AQI:

            self.alerts.append(
                "😷 Poor Air Quality"
            )

    ############################################################
    # Check Humidity
    ############################################################

    def check_humidity(self, forecast):

        humidity = forecast.get("humidity", 0)

        if humidity >= HIGH_HUMIDITY:

            self.alerts.append(
                "💧 High Humidity"
            )

        elif humidity <= LOW_HUMIDITY:

            self.alerts.append(
                "🏜 Low Humidity"
            )

    ############################################################
    # Check UV
    ############################################################

    def check_uv(self, forecast):
        uv = forecast.get("uv_index", 0)

        if uv >= HIGH_UV:

            self.alerts.append(
                "☀ High UV Index"
            )

    ############################################################
    # Check Rain
    ############################################################

    def check_rain(self, forecast):

        rain = forecast.get("precipitation", 0)

        if rain >= HEAVY_RAIN:

            self.alerts.append(
                "🌧 Heavy Rain Expected"
            )

    ############################################################
    # Check Wind
    ############################################################

    def check_wind(self, forecast):

        wind = forecast.get("wind_speed", 0)

        if wind >= HIGH_WIND:

            self.alerts.append(
                "💨 Strong Wind Warning"
            )

    ############################################################
    # Run Agent
    ############################################################

    def run(self, forecast):

        start_time = time.time()

        self.alerts = []

        self.check_temperature(forecast)

        self.check_aqi(forecast)

        self.check_humidity(forecast)

        self.check_uv(forecast)

        self.check_rain(forecast)

        self.check_wind(forecast)

        execution_time = time.time() - start_time


# Save Alerts


        self.logger.save_alerts(
        self.alerts
)

# Save Log


        self.logger.log(

            agent_name="Alert",

            status="Success",

            execution_time=round(execution_time, 2),

            message=f"Generated {len(self.alerts)} alerts"

        )

        return self.alerts


if __name__ == "__main__":

    sample_forecast = {

        "temperature": 38,

        "humidity": 85,

        "aqi": 180,

        "uv_index": 9,

        "precipitation": 14,

        "wind_speed": 45

    }

    agent = AlertAgent()

    alerts = agent.run(sample_forecast)

    print("\nGenerated Alerts:\n")

    for alert in alerts:

        print(alert)