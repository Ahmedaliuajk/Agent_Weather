import streamlit as st


def render_logs(loader):

    st.markdown("---")

    st.subheader("🤖 Agent Execution Logs")

    logs = loader.agent_logs()

    if logs.empty:

        st.warning("No logs available.")

        return

    logs = logs.sort_values(
        "timestamp",
        ascending=False
    )

    st.dataframe(

        logs,

        use_container_width=True,

        hide_index=True

    )