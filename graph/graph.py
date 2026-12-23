from langgraph.graph import StateGraph, END

from graph.state import AgentState

from agents.forecast_agent import ForecastAgent

from agents.alert_agent import AlertAgent

from agents.weather_report_agent import WeatherReportAgent

from agents.drift_agent import DriftAgent


forecast_agent = ForecastAgent()

alert_agent = AlertAgent()

report_agent = WeatherReportAgent()

drift_agent = DriftAgent()





def forecast_node(state):

    print("\n========== Forecast Agent ==========")

    forecast_agent.connect()

    forecast = forecast_agent.run()

    state["forecast"] = forecast

    return state



def alert_node(state):

    print("\n========== Alert Agent ==========")

    forecast = state["forecast"]

    alerts = alert_agent.run(forecast)

    state["alerts"] = alerts

    return state


def weather_report_node(state):

    print("\n========== Weather Report Agent ==========")

    forecast = state["forecast"]

    alerts = state["alerts"]

    report = report_agent.run(

        forecast,

        alerts

    )

    state["report"] = report

    return state


def drift_node(state):

    print("\n========== Drift Agent ==========")

    drift_agent.connect()

    drift = drift_agent.run()

    state["drift"] = drift

    return state

###########################################################
# Create Workflow
###########################################################

workflow = StateGraph(AgentState)

###########################################################
# Add Nodes
###########################################################

workflow.add_node(
    "forecast",
    forecast_node
)

workflow.add_node(
    "alert",
    alert_node
)

workflow.add_node(
    "weather_report",
    weather_report_node
)

workflow.add_node(
    "drift",
    drift_node
)

###########################################################
# Entry Point
###########################################################

workflow.set_entry_point("forecast")


###########################################################
# Connect Nodes
###########################################################

workflow.add_edge(
    "forecast",
    "alert"
)

workflow.add_edge(
    "alert",
    "weather_report"
)

workflow.add_edge(
    "weather_report",
    "drift"
)

workflow.add_edge(
    "drift",
    END
)

###########################################################
# Compile Graph
###########################################################

graph = workflow.compile()