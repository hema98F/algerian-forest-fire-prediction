import streamlit as st
import joblib
import pandas as pd
from pathlib import Path

# Load trained model
BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE_DIR / "models" / "random_forest_model.pkl"

model = joblib.load(MODEL_PATH)

# Page configuration
st.set_page_config(
    page_title="Forest Fire Prediction",
    page_icon="🔥"
)

st.title("🔥 Algerian Forest Fire Prediction")
st.write("Predict the Fire Weather Index (FWI) using weather conditions.")

# User inputs
temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 32.0)
rh = st.number_input("Relative Humidity (%)", 0.0, 100.0, 60.0)
ws = st.number_input("Wind Speed (km/h)", 0.0, 100.0, 15.0)
rain = st.number_input("Rain (mm)", 0.0, 100.0, 0.5)

region = st.selectbox(
    "Region",
    ["Bejaia", "Sidi-Bel Abbes"]
)

# Prediction
if st.button("Predict FWI"):

    input_data = pd.DataFrame({
        "Temperature": [temperature],
        "RH": [rh],
        "Ws": [ws],
        "Rain": [rain],
        "Region": [region]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted FWI: {prediction[0]:.2f}")