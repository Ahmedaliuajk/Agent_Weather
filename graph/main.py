from graph.graph import graph


def main():

    initial_state = {

        "forecast": {},

        "alerts": [],

        "report": "",

        "drift": {}

    }

    result = graph.invoke(initial_state)

    print("\n==============================")
    print("FINAL RESULTS")
    print("==============================")

    print("\nForecast")
    print(result["forecast"])

    print("\nAlerts")
    for alert in result["alerts"]:
        print(alert)

    print("\nWeather Report")
    print(result["report"])

    print("\nDrift")
    print(result["drift"])


if __name__ == "__main__":
    main()