
import streamlit as st
import joblib
import numpy as np
import base64

# Load the model
model = joblib.load('env_model.pkl')

# Set page config
st.set_page_config(page_title="AI for Environmental Monitoring", page_icon="🌿", layout="centered")

# Custom background color
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f0f9ff;
        font-family: 'Segoe UI', sans-serif;
    }
    .title {
        color: #0b3d91;
        font-size: 2.5em;
        text-align: center;
    }
    .subtitle {
        color: #155fa0;
        font-size: 1.2em;
        text-align: center;
        margin-bottom: 30px;
    }
    .stButton button {
        background-color: #0b3d91;
        color: white;
        border-radius: 10px;
        font-size: 16px;
        padding: 10px 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# App title and description
st.markdown('<div class="title">🌍 AI for Environmental Monitoring</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Analyze environmental conditions with smart AI insights</div>', unsafe_allow_html=True)

# Input fields in columns
col1, col2 = st.columns(2)
with col1:
    temp = st.number_input("🌡️ Temperature (°C)", min_value=0.0, max_value=100.0, step=0.1)
    co2 = st.number_input("🧪 CO₂ Level (ppm)", min_value=0, max_value=5000, step=1)
with col2:
    humidity = st.number_input("💧 Humidity (%)", min_value=0.0, max_value=100.0, step=0.1)
    aqi = st.number_input("🌫️ Air Quality Index (AQI)", min_value=0, max_value=500, step=1)

# Predict button with enhanced layout
if st.button("🔍 Analyze Environment"):
    features = np.array([[temp, humidity, co2, aqi]])
    prediction = model.predict(features)[0]

    st.markdown("---")
    if prediction == 0:
        st.success("✅ Environment Status: Safe and Healthy!")
        st.balloons()
    else:
        st.error("🚨 Environment Status: Polluted! Take Precautionary Measures")
        st.markdown("Try reducing emissions or improving ventilation.")

# Footer
st.markdown("---")
st.markdown("<center><sub>Developed as part of an AI project for sustainability 🌱</sub></center>", unsafe_allow_html=True)
