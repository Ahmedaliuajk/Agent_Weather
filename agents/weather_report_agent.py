
import time

from utils.logger import AgentLogger

from groq import Groq

from config.config import GROQ_API_KEY


class WeatherReportAgent:

    def __init__(self):

        self.client = Groq(
            api_key=GROQ_API_KEY
        )

        self.logger = AgentLogger()

        self.logger.connect()

    ##############################################################
    # Generate Weather Report
    ##############################################################

    def generate_report(self, forecast, alerts):



        start_time = time.time()

        prompt = f"""
You are an expert AI Weather Assistant.

Generate a professional weather report.

Forecast:

Temperature: {forecast.get("temperature","N/A")} °C

Humidity: {forecast.get("humidity","N/A")} %

AQI: {forecast.get("aqi","N/A")}

UV Index: {forecast.get("uv_index","N/A")}

Precipitation: {forecast.get("precipitation","N/A")} mm

Wind Speed: {forecast.get("wind_speed","N/A")} km/h

Alerts:

{alerts}

Instructions:

1. Write 1-2 short paragraphs.
2. Explain the expected weather.
3. Mention any important alerts.
4. Keep the report easy to understand.
5. End with a short recommendation for the public.
"""

        response = self.client.chat.completions.create(

            model="openai/gpt-oss-120b",

            messages=[

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.4,

            max_tokens=300

        )

        report = response.choices[0].message.content

    

        self.logger.save_report(
            report
        )

        execution_time = time.time() - start_time

        self.logger.log(

            agent_name="Weather Report",

            status="Success",

            execution_time=round(execution_time, 2),

            message="Generated weather report"

        )

        return report

        


##############################################################
# Run Agent
##############################################################

    def run(self, forecast, alerts):

        return self.generate_report(
            forecast,
            alerts
        )

##############################################################
# Test
##############################################################

if __name__ == "__main__":

    forecast = {

        "temperature": 36,

        "humidity": 82,

        "aqi": 170,

        "uv_index": 9,

        "precipitation": 12,

        "wind_speed": 42

    }

    alerts = [

        "🔥 High Temperature Warning",

        "😷 Poor Air Quality",

        "🌧 Heavy Rain Expected"

    ]

    agent = WeatherReportAgent()

    report = agent.generate_report(
        forecast,
        alerts
    )

    print("\n========== WEATHER REPORT ==========\n")

    print(report)