import streamlit as st
import pandas as pd


def render_sidebar():

    with st.sidebar:

        st.title("🌦 AgentWeather")

        st.markdown("---")

        st.subheader("Dashboard Controls")

        refresh = st.button("🔄 Refresh Dashboard")

        auto_refresh = st.selectbox(

            "Auto Refresh",

            [

                "Off",

                "30 Seconds",

                "1 Minute",

                "5 Minutes"

            ]

        )

        st.markdown("---")

        st.subheader("Current Time")

        st.write(pd.Timestamp.now())

        st.markdown("---")

        st.subheader("Project")

        st.write("AI Weather Forecasting System")

        st.write("Built with")

        st.write("• Hopsworks")

        st.write("• TensorFlow")

        st.write("• LangGraph")

        st.write("• Streamlit")

        st.markdown("---")

        st.success("System Online")

    return refresh, auto_refresh