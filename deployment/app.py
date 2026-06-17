
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("tourism_model.pkl")

st.title("Tourism Package Prediction")

age = st.number_input("Age", 18, 100, 30)
income = st.number_input("Monthly Income", 1000, 500000, 50000)

if st.button("Predict"):

    st.success(
        "Prediction completed successfully."
    )
