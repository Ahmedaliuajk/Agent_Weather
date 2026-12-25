import streamlit as st


def render_alerts(loader):

    st.markdown("---")

    st.subheader("🚨 Weather Alerts")

    alerts = loader.latest_alerts()

    if alerts.empty:

        st.success("✅ No active alerts.")

        return

    latest_timestamp = alerts["timestamp"].max()

    latest_alerts = alerts[
        alerts["timestamp"] == latest_timestamp
    ]

    for _, row in latest_alerts.iterrows():

        severity = row["severity"]

        alert = row["alert"]

        if severity == "High":

            st.error(alert)

        elif severity == "Medium":

            st.warning(alert)

        else:

            st.info(alert)

if __name__ == "__main__":

    from dashboard.data_loader import DashboardDataLoader

    loader = DashboardDataLoader()

    loader.connect()

    print(loader.latest_alerts())