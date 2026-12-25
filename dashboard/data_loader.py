import os
import sys

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


import hopsworks

from config.config import (

    FORECAST_FEATURE_GROUP,
    FORECAST_VERSION,

    DRIFT_FEATURE_GROUP,
    DRIFT_VERSION,

    AGENT_LOGS_FEATURE_GROUP,
    AGENT_LOGS_VERSION,

    ALERTS_FEATURE_GROUP,
    ALERTS_VERSION,

    REPORTS_FEATURE_GROUP,
    REPORTS_VERSION

)


class DashboardDataLoader:

    def __init__(self):

        self.project = None

        self.fs = None


###########################################################
# Connect
###########################################################

    def connect(self):

        if self.project is None:

            print("Connecting Dashboard to Hopsworks...")

            self.project = hopsworks.login()

            self.fs = self.project.get_feature_store()

            print("Dashboard Connected.")

###########################################################
# Forecast Feature Group
###########################################################

    def forecast_fg(self):

        return self.fs.get_feature_group(

            name=FORECAST_FEATURE_GROUP,

            version=FORECAST_VERSION

        )

###########################################################
# Drift Feature Group
###########################################################

    def drift_fg(self):

        return self.fs.get_feature_group(

            name=DRIFT_FEATURE_GROUP,

            version=DRIFT_VERSION

        )


###########################################################
# Agent Logs Feature Group
###########################################################

    def logs_fg(self):

        return self.fs.get_feature_group(

            name=AGENT_LOGS_FEATURE_GROUP,

            version=AGENT_LOGS_VERSION

        )

###########################################################
# Alerts Feature Group
###########################################################

    def alerts_fg(self):

        return self.fs.get_feature_group(

            name=ALERTS_FEATURE_GROUP,

            version=ALERTS_VERSION

        )

###########################################################
# Reports Feature Group
###########################################################

    def reports_fg(self):

        return self.fs.get_feature_group(

            name=REPORTS_FEATURE_GROUP,

            version=REPORTS_VERSION

        )
###########################################################
# Latest Forecast
###########################################################

    def latest_forecast(self):

        df = self.forecast_fg().read()

        latest = (
            df.sort_values("timestamp")
            .groupby("metric", as_index=False)
            .last()
        )

        return latest


###########################################################
# Load All Forecasts
###########################################################

    def load_forecasts(self):

        df = self.forecast_fg().read()

        df = df.sort_values("timestamp")

        return df


###########################################################
# Load Drift Data
###########################################################

    def load_drift(self):

        df = self.drift_fg().read()

        df = df.sort_values("timestamp")

        return df


###########################################################
# Load Agent Logs
###########################################################

    def load_logs(self):

        df = self.logs_fg().read()

        df = df.sort_values("timestamp")

        return df
###########################################################
# Drift History
###########################################################

    def drift_history(self):

        df = self.drift_fg().read()

        df = df.sort_values("timestamp")

        return df

###########################################################
# Agent Logs
###########################################################

    def agent_logs(self):

        df = self.logs_fg().read()

        df = df.sort_values("timestamp")

        return df
###########################################################
# Latest Alerts
###########################################################

    def latest_alerts(self):

        df = self.alerts_fg().read()

        df = df.sort_values("timestamp")

        return df

###########################################################
# Latest Weather Report
###########################################################

    def latest_report(self):

        df = self.reports_fg().read()

        df = df.sort_values("timestamp")

        return df.tail(1)

###########################################################
# Test
###########################################################

if __name__ == "__main__":

    loader = DashboardDataLoader()

    loader.connect()

    print("\nForecast")
    print(loader.latest_forecast())

    print("\nDrift")
    print(loader.drift_history().tail())

    print("\nAlerts")
    print(loader.latest_alerts().tail())

    print("\nReport")
    print(loader.latest_report())

    print("\nLogs")
    print(loader.agent_logs().tail())

    # loader = DashboardDataLoader()
    # loader.connect()

    # forecast_fg = loader.forecast_fg()

    # df = forecast_fg.read()

    # print(df)

    # print("\nUnique Metrics:")
    # print(df["metric"].unique())

    # loader = DashboardDataLoader()

    # loader.connect()

    # df = loader.forecast_fg().read()

    # print("\nForecast Feature Group\n")

    # print(df)

    # print("\nUnique Metrics:\n")

    # print(df["metric"].unique())