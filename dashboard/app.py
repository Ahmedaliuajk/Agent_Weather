import streamlit as st

from sidebar import render_sidebar
from data_loader import DashboardDataLoader

from forecast_section import render_forecast
from charts import render_charts
from drift_section import render_drift

from alert_section import render_alerts
from report_section import render_report
from logs_section import render_logs


# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="AgentWeather Dashboard",
    page_icon="🌦",
    layout="wide"
)

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

render_sidebar()

# ----------------------------------------------------
# Title
# ----------------------------------------------------

st.title("🌦 AgentWeather Dashboard")

# ----------------------------------------------------
# Connect
# ----------------------------------------------------

loader = DashboardDataLoader()

loader.connect()

# ----------------------------------------------------
# Load Data
# ----------------------------------------------------

forecast_df = loader.latest_forecast()

drift_df = loader.drift_history()

# ----------------------------------------------------
# Dashboard
# ----------------------------------------------------

render_forecast(forecast_df)

render_charts(forecast_df)

render_drift(drift_df)

render_alerts(loader)

render_report(loader)

render_logs(loader)