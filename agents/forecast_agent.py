import time

from utils.logger import AgentLogger

import os
import joblib
import hopsworks
import pandas as pd
import tensorflow as tf

from config.config import (
    FEATURE_GROUP_NAME,
    FEATURE_GROUP_VERSION,
    FORECAST_FEATURE_GROUP,
    FORECAST_VERSION
)

###########################################################
# Model Configuration
###########################################################

MODELS = {

    "temperature": {
        "column": "temperature",
        "model": "temperature_lstm.keras",
        "scaler": "temperature_lstm_scaler.pkl"
    },

    "humidity": {
        "column": "humidity",
        "model": "humidity_lstm.keras",
        "scaler": "humidity_lstm_scaler.pkl"
    },

    "aqi": {
        "column": "aqi",
        "model": "aqi_lstm.keras",
        "scaler": "aqi_lstm_scaler.pkl"
    },

    "precipitation": {
        "column": "precipitation",
        "model": "precipitation_lstm.keras",
        "scaler": "precipitation_lstm_scaler.pkl"
    },

    "uv_index": {
        "column": "uv_index",
        "model": "uv_index_lstm.keras",
        "scaler": "uv_index_lstm_scaler.pkl"
    },

    "wind_speed": {
        "column": "wind_speed",
        "model": "wind_speed_lstm.keras",
        "scaler": "wind_speed_lstm_scaler.pkl"
    }

}

###########################################################
# Forecast Agent
###########################################################

class ForecastAgent:

    def __init__(self):

        self.project = None
        self.fs = None

        self.models = {}
        self.scalers = {}
        self.logger = AgentLogger()

###########################################################
# Connect to Hopsworks
###########################################################

    def connect(self):

        print("Connecting to Hopsworks...")

        self.project = hopsworks.login()

        self.fs = self.project.get_feature_store()
        self.logger.connect()

        print("Connected Successfully.")

###########################################################
# Load Latest Features
###########################################################

    def load_latest_features(self):

        feature_group = self.fs.get_feature_group(

            name=FEATURE_GROUP_NAME,

            version=FEATURE_GROUP_VERSION

        )

        df = feature_group.read()

        df = df.sort_values("timestamp")

        latest = df.tail(24)

        print("\nLatest Weather Data Loaded.")

        return latest

###########################################################
# Forecast Ledger
###########################################################

    def get_forecast_feature_group(self):

        forecast_fg = self.fs.get_feature_group(

            name=FORECAST_FEATURE_GROUP,

            version=FORECAST_VERSION

        )

        return forecast_fg

###########################################################
# Save Forecasts
###########################################################

    def save_forecast(self, forecast):

        forecast_fg = self.get_forecast_feature_group()

        current_time = pd.Timestamp.utcnow()

        print("\nForecast dictionary received:")
        print(forecast)

        rows = []

    

        for metric, prediction in forecast.items():

            rows.append({

                "timestamp": current_time,

                "metric": metric,

                "prediction": float(prediction),

                "model": "LSTM"

            })

        forecast_df = pd.DataFrame(rows)

        print("\nForecast DataFrame:")
        print(forecast_df)

        print("\nUploading Forecasts...")

        forecast_fg.insert(forecast_df)

        print("Forecasts saved successfully.")

###########################################################
# Load All Models and Scalers
###########################################################

    def load_models(self):

        print("\nLoading Models...\n")

        for metric, info in MODELS.items():

            model_path = os.path.join(
                "model_registry",
                info["model"]
            )

            scaler_path = os.path.join(
                "model_registry",
                info["scaler"]
            )

            self.models[metric] = tf.keras.models.load_model(
                model_path
            )

            self.scalers[metric] = joblib.load(
                scaler_path
            )

            print(f"✅ {metric} model loaded.")

###########################################################
# Predict One Metric
###########################################################

    def predict_metric(self, metric, latest_df):

        # Get feature column
        column = MODELS[metric]["column"]

        # Last 24 values
        values = latest_df[column].values.reshape(-1, 1)

        # Scale values
        scaler = self.scalers[metric]

        values_scaled = scaler.transform(values)

        # Create sequence
        X = values_scaled.reshape(1, 24, 1)

        # Predict
        prediction = self.models[metric].predict(
            X,
            verbose=0
        )

        # Convert back to original scale
        prediction = scaler.inverse_transform(prediction)

        return float(prediction[0][0])

###########################################################
# Run Forecast Agent
###########################################################

    def run(self):

        start_time = time.time()

        print("\nLoading latest weather data...")

        latest_data = self.load_latest_features()

        self.load_models()

        forecast = {}

        print("\nGenerating Forecasts...\n")

        for metric in MODELS.keys():

            prediction = self.predict_metric(
                metric,
                latest_data
            )

            forecast[metric] = prediction

            print(f"{metric:15} : {prediction:.2f}")

        print("\nSaving Forecasts...")

        self.save_forecast(forecast)

        print("\nForecast completed.")

        execution_time = time.time() - start_time


        self.logger.log(

        agent_name="Forecast",

        status="Success",

        execution_time=round(execution_time, 2),

        message=f"Predicted {len(forecast)} metrics"

    )

        return forecast
###########################################################
# Main
###########################################################

if __name__ == "__main__":

    agent = ForecastAgent()

    agent.connect()

    forecast = agent.run()

    print("\nForecast Dictionary")

    print(forecast)
