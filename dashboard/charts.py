import streamlit as st
import plotly.express as px


def render_charts(forecast):

    st.subheader("📊 Forecast Visualization")

    if forecast.empty:
        st.warning("No Forecast Data Available.")
        return

    fig = px.bar(
        forecast,
        x="metric",
        y="prediction",
        color="metric",
        text="prediction",
        title="Latest Weather Forecast"
    )

    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    fig.update_layout(

        xaxis_title="Weather Metric",

        yaxis_title="Predicted Value",

        showlegend=False,

        height=500

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )