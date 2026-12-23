from typing import TypedDict


class AgentState(TypedDict):

    forecast: dict

    alerts: list

    report: str

    drift: dict