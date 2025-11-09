import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("ev_price_model.pkl")

st.set_page_config(page_title="EV Price Predictor", layout="centered")

st.title("🔋 Electric Vehicle Price Prediction App")

st.write("Enter EV details below to predict the **estimated price (₹)**")

# Input fields for user
battery = st.number_input("Battery Capacity (kWh)", min_value=20.0, max_value=150.0, value=60.0)
efficiency = st.number_input("Efficiency (km/kWh)", min_value=3.0, max_value=10.0, value=6.5)
fast_charge = st.text_input("Fast Charge (e.g., Yes/No or Type-C)")
ev_range = st.number_input("Range (km)", min_value=50, max_value=800, value=400)
top_speed = st.number_input("Top Speed (km/h)", min_value=80, max_value=400, value=180)
acceleration = st.number_input("0–100 km/h Acceleration (seconds)", min_value=2.0, max_value=20.0, value=8.0)
car_name = st.text_input("Car Name")
car_name_link = st.text_input("Car Name Link (optional)")

# Prepare input data in same column order as training dataset
input_data = pd.DataFrame({
    'Battery': [battery],
    'Car_name': [car_name],
    'Car_name_link': [car_name_link],
    'Efficiency': [efficiency],
    'Fast_charge': [fast_charge],
    'Range': [ev_range],
    'Top_speed': [top_speed],
    'acceleration__0_100_': [acceleration]
})

# Prediction button
if st.button("🔮 Predict Price"):
    prediction = model.predict(input_data)[0]
    st.success(f"💰 Estimated Price: ₹{prediction:,.2f}")
