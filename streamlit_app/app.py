"""
app.py
Streamlit web app for water potability prediction.
"""

import streamlit as st
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------
# LOAD TRAINED MODEL
# ---------------------------------------------------
model = joblib.load("random_forest_model.pkl")

# ---------------------------------------------------
# STREAMLIT UI
# ---------------------------------------------------
st.title("💧 Water Potability Prediction")
st.write("""
This application predicts whether water is **safe** for drinking based on chemical and physical characteristics.
""")

# ---------------------------------------------------
# USER INPUT FIELDS
# ---------------------------------------------------
pH = st.number_input("pH Level", min_value=0.0, max_value=14.0, value=7.0)
hardness = st.number_input("Hardness (mg/L)", min_value=0.0, value=150.0)
solids = st.number_input("Solids (ppm)", min_value=0.0, value=5000.0)
chloramines = st.number_input("Chloramines (ppm)", min_value=0.0, value=7.0)
sulfate = st.number_input("Sulfate (mg/L)", min_value=0.0, value=300.0)
conductivity = st.number_input("Conductivity (µS/cm)", min_value=0.0, value=450.0)
organic_carbon = st.number_input("Organic Carbon (mg/L)", min_value=0.0, value=12.0)
trihalomethanes = st.number_input("Trihalomethanes (µg/L)", min_value=0.0, value=70.0)
turbidity = st.number_input("Turbidity (NTU)", min_value=0.0, value=4.0)

# ---------------------------------------------------
# PREDICTION
# ---------------------------------------------------
if st.button("Predict Water Safety"):

    # Create DataFrame from user input
    input_data = pd.DataFrame([[
        pH, hardness, solids, chloramines, sulfate,
        conductivity, organic_carbon, trihalomethanes, turbidity
    ]], columns=[
        "pH", "Hardness", "Solids", "Chloramines", "Sulfate",
        "Conductivity", "Organic_carbon", "Trihalomethanes", "Turbidity"
    ])

    # Predict
    prediction = model.predict(input_data)[0]

    # Display Results
    if prediction == 1:
        st.success("✔ The water is **SAFE** for drinking.")
    else:
        st.error("✖ The water is **NOT SAFE** for drinking.")
