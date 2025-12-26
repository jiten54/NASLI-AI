import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from st_aggrid import AgGrid

st.set_page_config(page_title="NASLI AI", layout="wide")

API = "http://127.0.0.1:8000"

# ===================== GLOBAL UI =====================
st.markdown("""
<style>
body {
    background: #f8fafc;
}
.nav {
    background: linear-gradient(90deg,#020617,#0f172a);
    padding:25px;
    border-radius:18px;
    color:white;
    font-size:28px;
    font-weight:bold;
    text-align:center;
    margin-bottom:20px;
}
.hero {
    background: linear-gradient(120deg,#1e293b,#020617);
    padding:50px;
    border-radius:20px;
    color:white;
    text-align:center;
    margin-bottom:30px;
}
.hero h1 {
    font-size:48px;
}
.hero p {
    font-size:18px;
    color:#cbd5f5;
}
.card {
    background:white;
    padding:25px;
    border-radius:18px;
    box-shadow:0 10px 25px rgba(0,0,0,0.1);
    margin-bottom:20px;
}
.metric-box {
    background:white;
    padding:25px;
    border-radius:16px;
    box-shadow:0 10px 25px rgba(0,0,0,0.08);
    text-align:center;
}
.metric-box h1 {
    font-size:40px;
    color:#0f172a;
}
.metric-box p {
    color:gray;
}
</style>
""", unsafe_allow_html=True)

# ===================== NAVBAR =====================
st.markdown("<div class='nav'>🧠 NASLI – AI Student Intelligence Platform</div>", unsafe_allow_html=True)

menu = st.radio("", ["🏠 Home", "📊 Analytics", "🎯 Student Risk", "🔍 Explainability"], horizontal=True)

# ===================== HOME =====================
if menu == "🏠 Home":

    st.markdown("""
    <div class='hero'>
        <h1>Neuro-Adaptive Student Life Intelligence</h1>
        <p>NASLI uses deep learning to predict, explain, and prevent student dropouts before they happen.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("<div class='metric-box'><h1>🧠</h1><p>LSTM + SHAP AI</p></div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='metric-box'><h1>📊</h1><p>Real-Time Tracking</p></div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='metric-box'><h1>🎯</h1><p>Dropout Prediction</p></div>", unsafe_allow_html=True)

# ===================== ANALYTICS =====================
if menu == "📊 Analytics":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📊 Student Database")

    data = requests.get(f"{API}/analytics").json()

    if data:
        df = pd.DataFrame(data, columns=["Student ID","Attendance","Marks","Stress"])
        AgGrid(df, height=300)

    st.markdown("</div>", unsafe_allow_html=True)

    if data:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("📈 Performance Trends")
        fig = px.bar(df, x="Student ID", y="Marks", color="Stress")
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ===================== STUDENT RISK =====================
if menu == "🎯 Student Risk":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🎯 Individual Student Risk")

    student_id = st.number_input("Student ID",1)

    if st.button("Predict Risk"):
        risk = requests.get(f"{API}/predict/{student_id}").json()
        score = risk["risk"] * 100

        st.progress(score/100)
        st.metric("Dropout Risk", f"{score:.1f}%")

        if score > 70:
            st.error("🚨 High Risk Student")
        elif score > 40:
            st.warning("⚠ Medium Risk")
        else:
            st.success("✅ Low Risk")

    st.markdown("</div>", unsafe_allow_html=True)

# ===================== EXPLAINABILITY =====================
if menu == "🔍 Explainability":
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔍 Why AI made this decision")

    student_id = st.number_input("Student ID",1,key="exp")

    if st.button("Explain"):
        data = requests.get(f"{API}/explain/{student_id}").json()
        if "shap_values" in data:
            shap = pd.DataFrame(data["shap_values"], columns=["Attendance","Marks","Stress"])
            fig = px.bar(shap.mean(), title="Feature Importance")
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)
