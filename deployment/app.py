
import streamlit as st
import pandas as pd
import joblib

model = joblib.load("tourism_model.pkl")

st.title("Tourism Package Prediction")

age = st.number_input("Age", min_value=18, max_value=100, value=30)
monthly_income = st.number_input("Monthly Income", value=30000)

if st.button("Predict"):

    sample = pd.DataFrame({
        "Age":[age],
        "MonthlyIncome":[monthly_income]
    })

    st.success("Prediction Generated")
