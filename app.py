import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load(open("house_price_model.joblib", "rb"))

st.title("House Price Prediction App")

MedInc = st.number_input("Enter Area (sqft)")
HouseAge = st.number_input("Enter HouseAge")
AveRooms = st.number_input("Enter AveRooms")
Population = st.number_input("Enter Population")
AveOccup = st.number_input("Enter AveOccup")
Latitude = st.number_input("Enter Latitude")

if st.button("Predict"):
    input_data = np.array([[MedInc,HouseAge,AveRooms,Population,AveOccup,Latitude]])
    prediction = model.predict(input_data)
    st.success(f"Predicted Price: {prediction[0]}")
