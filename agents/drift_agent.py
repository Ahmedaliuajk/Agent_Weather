import time

from utils.logger import AgentLogger


import hopsworks
import pandas as pd

from config.config import (
    FEATURE_GROUP_NAME,
    FEATURE_GROUP_VERSION,
    DRIFT_FEATURE_GROUP,
    DRIFT_VERSION
)

# Features to monitor for drift
FEATURES = [
    "temperature",
    "humidity",
    "pressure",
    "wind_speed",
    "aqi"
]


class DriftAgent:

    def __init__(self):
        self.project = None
        self.fs = None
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
# Drift Feature Group
###########################################################

    def get_drift_feature_group(self):

        drift_fg = self.fs.get_feature_group(

        name=DRIFT_FEATURE_GROUP,

        version=DRIFT_VERSION

    )

        return drift_fg

    ###########################################################
    # Load Historical Data
    ###########################################################

    def load_reference_data(self):

        feature_group = self.fs.get_feature_group(
            name=FEATURE_GROUP_NAME,
            version=FEATURE_GROUP_VERSION
        )

        df = feature_group.read()

        print("\nHistorical Data Loaded")
        print(df.head())

        return df

    ###########################################################
    # Load Current Data
    ###########################################################

    def load_current_data(self):

        feature_group = self.fs.get_feature_group(
            name=FEATURE_GROUP_NAME,
            version=FEATURE_GROUP_VERSION
        )

        df = feature_group.read()

        df = df.sort_values("timestamp")

        current = df.tail(24)

        print("\nCurrent Data Loaded")
        print(current)

        return current

    ###########################################################
    # Calculate Statistics
    ###########################################################

    def calculate_statistics(self, df):

        stats = {}

        for feature in FEATURES:

            stats[feature] = {
                "mean": df[feature].mean(),
                "std": df[feature].std()
            }

        return stats

    ###########################################################
    # Detect Drift
    ###########################################################

    def detect_drift(self, reference_stats, current_stats):

        threshold = 2.0

        drift = {}

        for feature in FEATURES:

            difference = abs(
                current_stats[feature]["mean"]
                - reference_stats[feature]["mean"]
            )

            drift[feature] = {
                "difference": difference,
                "drift": difference > threshold
            }

        return drift

    ###########################################################
    # Print Drift Report
    ###########################################################

    def print_report(self, drift):

        print("\n===================================")
        print("        DRIFT REPORT")
        print("===================================\n")

        for feature, result in drift.items():

            status = "⚠ Drift Detected" if result["drift"] else "✅ Stable"

            print(
                f"{feature:<15}"
                f"Difference: {result['difference']:.2f}"
                f"   {status}"
            )
###########################################################
# Save Drift Results
###########################################################

    def save_drift_results(self, drift):

        drift_fg = self.get_drift_feature_group()

        rows = []

        current_time = pd.Timestamp.utcnow()

        for feature, result in drift.items():

            rows.append({

            "timestamp": current_time,

            "feature": feature,

            "difference": float(result["difference"]),

            "drift_detected": bool(result["drift"])

        })

        drift_df = pd.DataFrame(rows)

        drift_fg.insert(drift_df)

        print("Drift results saved successfully.")

###########################################################
# Run Agent
###########################################################

    def run(self):

        start_time = time.time()

        print("\nLoading historical data...")

        reference = self.load_reference_data()

        print("\nLoading current data...")

        current = self.load_current_data()

        reference_stats = self.calculate_statistics(reference)

        current_stats = self.calculate_statistics(current)

        drift = self.detect_drift(

        reference_stats,

        current_stats

    )

        self.print_report(drift)

        print("\nSaving drift results...")

        self.save_drift_results(drift)

        execution_time = time.time() - start_time

        drift_count = sum(

            1

            for result in drift.values()

            if result["drift"]

        )

        self.logger.log(

            agent_name="Drift",

            status="Success",

            execution_time=round(execution_time, 2),

            message=f"Checked {len(drift)} features, detected {drift_count} drift(s)"

        )

        return drift

###########################################################
# Main
###########################################################

if __name__ == "__main__":

    agent = DriftAgent()

    agent.connect()

    drift = agent.run()

    print("\nDrift Detection Complete.")





