import streamlit as st
import plotly.express as px
from analyzer import *
from ml_detector import *

st.set_page_config(
    page_title="AI SOC Threat Detection",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ AI SOC Cybersecurity Dashboard")

st.markdown("Real-time log monitoring and threat detection")

# رفع ملف logs
uploaded_file = st.file_uploader("Upload Security Log File", type=["csv"])

if uploaded_file:
    df = load_logs(uploaded_file)
else:
    df = load_logs("data/security_logs.csv")

# مؤشرات رئيسية
col1, col2, col3 = st.columns(3)

col1.metric("Total Logs", len(df))
col2.metric("Failed Attempts", len(df[df["status"] == "failed"]))
col3.metric("Unique IPs", df["ip_address"].nunique())

st.divider()

# Login attempts
st.subheader("Login Attempts per IP")

login_counts = detect_suspicious_login(df)

fig_bar = px.bar(
    x=login_counts.index,
    y=login_counts.values,
    labels={"x": "IP Address", "y": "Attempts"},
    template="plotly_dark"
)

st.plotly_chart(fig_bar, use_container_width=True)

# توزيع الأنشطة
st.subheader("System Activity Distribution")

activity = detect_unusual_activity(df)

fig_pie = px.pie(
    values=activity.values,
    names=activity.index,
    template="plotly_dark"
)

st.plotly_chart(fig_pie, use_container_width=True)

st.divider()

# كشف brute force
st.subheader("Brute Force Detection")

brute = detect_bruteforce(df)

if len(brute) > 0:
    st.error("⚠️ Possible Brute Force Attack Detected")
    st.write(brute)
else:
    st.success("No brute force attack detected")

# كشف الذكاء الاصطناعي
st.subheader("AI Anomaly Detection")

anomalies = detect_anomalies(df)

if len(anomalies) > 0:
    st.error("⚠️ AI detected suspicious behavior")
    st.write(anomalies)
else:
    st.success("No anomalies detected")

st.divider()

# عرض البيانات
st.subheader("Raw Log Data")

st.dataframe(df)