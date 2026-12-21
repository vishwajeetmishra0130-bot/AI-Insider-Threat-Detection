
import streamlit as st
import pandas as pd
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="AI Insider Threat Detection",
    page_icon="🛡️",
    layout="wide"
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
ALERTS_FILE = BASE_DIR / "results" / "alerts.csv"
SCORED_FILE = BASE_DIR / "results" / "scored_activity.csv"

# Custom styling
st.markdown("""
<style>
.main-title {
    font-size: 32px;
    font-weight: bold;
    color: #38BDF8;
}
.subtitle {
    color: #94A3B8;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">🛡️ AI Insider Threat Detection System</div>',
            unsafe_allow_html=True)
st.markdown('<div class="subtitle">Machine Learning Based Security Monitoring Dashboard</div>',
            unsafe_allow_html=True)

st.divider()

if ALERTS_FILE.exists():
    df = pd.read_csv(ALERTS_FILE)

    # Risk counts
    high = len(df[df["risk_level"] == "High"])
    medium = len(df[df["risk_level"] == "Medium"])
    low = len(df[df["risk_level"] == "Low"])
    total = len(df)

    st.subheader("📊 Security Overview")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Alerts", total)
    col2.metric("🔴 High Risk", high)
    col3.metric("🟠 Medium Risk", medium)
    col4.metric("🟢 Low Risk", low)

    st.divider()

    # Charts
    left, right = st.columns(2)

    with left:
        st.subheader("Risk Distribution")
        risk_data = pd.DataFrame({
            "Risk Level": ["High", "Medium", "Low"],
            "Alerts": [high, medium, low]
        })
        st.bar_chart(risk_data.set_index("Risk Level"))

    with right:
        st.subheader("Alert Summary")
        if total > 0:
            st.write(f"High risk alerts: {high}")
            st.progress(high / total)
            st.write(f"Medium risk alerts: {medium}")
            st.progress(medium / total)
            st.write(f"Low risk alerts: {low}")
            st.progress(low / total)
        else:
            st.info("No alerts available.")

    st.divider()

    # Alert table
    st.subheader("🚨 Detected Security Alerts")
    if total > 0:
        st.dataframe(df, use_container_width=True)
    else:
        st.success("No security alerts detected.")

    # Download
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download Security Alerts",
        data=csv_data,
        file_name="security_alerts.csv",
        mime="text/csv"
    )

else:
    st.warning("Alerts file not found. Please run main.py first.")

st.divider()
st.caption("AI Insider Threat Detection | MCA Mini Project")
