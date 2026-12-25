import hopsworks
import pandas as pd

from config.config import (

    AGENT_LOGS_FEATURE_GROUP,

    AGENT_LOGS_VERSION,

    ALERTS_FEATURE_GROUP,
    ALERTS_VERSION,

    REPORTS_FEATURE_GROUP,
    REPORTS_VERSION

)
class AgentLogger:

    def __init__(self):

        self.project = None

        self.fs = None

###########################################################
# Connect
###########################################################

    def connect(self):

        self.project = hopsworks.login()

        self.fs = self.project.get_feature_store()

        print("Logger Connected.")

###########################################################
# Get Feature Group
###########################################################

    def get_feature_group(self):

        return self.fs.get_feature_group(

            name=AGENT_LOGS_FEATURE_GROUP,

            version=AGENT_LOGS_VERSION

        )


############################################################
# Report Feature Group
############################################################

    def report_fg(self):

        return self.fs.get_feature_group(

            name=REPORTS_FEATURE_GROUP,

            version=REPORTS_VERSION

        )

############################################################
# Alert Feature Group
############################################################

    def alert_fg(self):

        return self.fs.get_feature_group(

            name=ALERTS_FEATURE_GROUP,

            version=ALERTS_VERSION

        )

###########################################################
# Log Agent Execution
###########################################################

    def log(

        self,

        agent_name,

        status,

        execution_time,

        message

    ):

        feature_group = self.get_feature_group()

        log_df = pd.DataFrame({

            "timestamp": [pd.Timestamp.utcnow()],

            "agent_name": [agent_name],

            "status": [status],

            "execution_time": [execution_time],

            "message": [message]

        })

        feature_group.insert(log_df)

        print(f"{agent_name} log saved successfully.")

############################################################
# Save Alerts
############################################################

    def save_alerts(self, alerts):

        if len(alerts) == 0:

            print("No alerts generated.")

            return

        timestamp = pd.Timestamp.utcnow()

        rows = []

        for alert in alerts:

            severity = "Medium"

            if "High" in alert or "Strong" in alert:

                severity = "High"

            elif "Low" in alert:

                severity = "Low"

            rows.append({

                "timestamp": timestamp,

                "alert": alert,

                "severity": severity

            })

        df = pd.DataFrame(rows)

        self.alert_fg().insert(df)

        print("Alerts saved successfully.")

############################################################
# Save Weather Report
############################################################

    def save_report(self, report):

        df = pd.DataFrame({

            "timestamp": [pd.Timestamp.utcnow()],

            "report": [report]

        })

        self.report_fg().insert(df)

        print("Weather report saved successfully.")
        


if __name__ == "__main__":

    logger = AgentLogger()

    logger.connect()

    logger.save_alerts([

        "🔥 High Temperature Warning",

        "😷 Poor Air Quality",

        "💧 High Humidity"

    ])

    logger.save_report(

        """
        Today's weather will be warm with moderate humidity.
        Air quality is unhealthy for sensitive groups.
        Residents should avoid prolonged outdoor activities.
        """

    )

    logger.log(

        agent_name="Test",

        status="Success",

        execution_time=0.10,

        message="Logger is working."

    )