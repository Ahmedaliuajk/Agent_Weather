import streamlit as st


def render_report(loader):

    st.markdown("---")

    st.subheader("📝 AI Weather Report")

    report_df = loader.latest_report()

    if report_df.empty:

        st.warning("No weather report available.")

        return

    report = report_df.iloc[0]["report"]

    st.info(report)

if __name__ == "__main__":

    from dashboard.data_loader import DashboardDataLoader

    loader = DashboardDataLoader()

    loader.connect()

    print(loader.latest_report())