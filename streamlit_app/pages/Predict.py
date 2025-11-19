import streamlit as st
import pandas as pd
import joblib

st.title("🧪 Predict Water Safety")

# Load the model
model = joblib.load("random_forest_model.pkl")

st.write("Enter the required water test parameters below:")

# User inputs
ph = st.number_input("pH (0 - 14)", min_value=0.0, max_value=14.0, value=7.0)
hardness = st.number_input("Water Hardness (mg/L)", 0.0, 1000.0, 200.0)
solids = st.number_input("Total Dissolved Solids (mg/L)", 0.0, 60000.0, 20000.0)
chloramines = st.number_input("Chloramines (mg/L)", 0.0, 15.0, 7.0)
sulfate = st.number_input("Sulfate (mg/L)", 0.0, 500.0, 300.0)
conductivity = st.number_input("Conductivity (μS/cm)", 0.0, 1000.0, 400.0)
organic_carbon = st.number_input("Organic Carbon (mg/L)", 0.0, 30.0, 15.0)
trihalo = st.number_input("Trihalomethanes (μg/L)", 0.0, 200.0, 70.0)
turbidity = st.number_input("Turbidity (NTU)", 0.0, 10.0, 4.0)

if st.button("Predict Water Potability"):
    input_data = pd.DataFrame([{
        "ph": ph,
        "Hardness": hardness,
        "Solids": solids,
        "Chloramines": chloramines,
        "Sulfate": sulfate,
        "Conductivity": conductivity,
        "Organic_carbon": organic_carbon,
        "Trihalomethanes": trihalo,
        "Turbidity": turbidity
    }])

    result = model.predict(input_data)[0]

    if result == 1:
        st.success("💧 The water is SAFE for drinking.")
    else:
        st.error("⚠️ The water is NOT safe for drinking.")
