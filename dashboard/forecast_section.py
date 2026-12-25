import streamlit as st


def render_forecast(forecast):

    st.subheader("📈 Latest Weather Forecast")

    if forecast.empty:
        st.warning("No Forecast Available.")
        return

    cols = st.columns(len(forecast))

    for col, (_, row) in zip(cols, forecast.iterrows()):

        col.metric(

            label=row["metric"].replace("_", " ").title(),

            value=f"{row['prediction']:.2f}"

        )