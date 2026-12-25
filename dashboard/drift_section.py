import streamlit as st


def render_drift(drift_df):

    st.subheader("🔍 Data Drift Monitoring")

    if drift_df.empty:
        st.warning("No Drift Data Available.")
        return

    total_records = len(drift_df)

    drift_count = drift_df["drift_detected"].sum()

    stable_count = total_records - drift_count

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        total_records
    )

    col2.metric(
        "Drift Detected",
        int(drift_count)
    )

    col3.metric(
        "Stable",
        int(stable_count)
    )

    st.divider()

    display_df = drift_df.copy()

    display_df["Status"] = display_df["drift_detected"].apply(
        lambda x: "🔴 Drift" if x else "🟢 Stable"
    )

    st.dataframe(
        display_df[
            [
                "timestamp",
                "feature",
                "difference",
                "Status"
            ]
        ],
        use_container_width=True
    )