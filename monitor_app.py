import streamlit as st
import joblib
import numpy as np

# Load the model
model = joblib.load('env_model.pkl')

# Streamlit UI
st.title("🌍 AI for Environmental Monitoring")
st.markdown("Enter the sensor data to check the environmental condition.")

# Input fields
temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=100.0, step=0.1)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.1)
co2 = st.number_input("CO₂ Level (ppm)", min_value=0, max_value=5000, step=1)
aqi = st.number_input("Air Quality Index (AQI)", min_value=0, max_value=500, step=1)

# Predict button
if st.button("Predict"):
    features = np.array([[temp, humidity, co2, aqi]])
    prediction = model.predict(features)[0]
    if prediction == 0:
        st.success("✅ Environment is Safe")
    else:
        st.error("⚠️ Environment is Polluted")