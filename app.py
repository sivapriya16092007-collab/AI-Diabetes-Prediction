
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="AI Diabetes Prediction", page_icon="🩺")

model = joblib.load("diabetes_risk_pipeline.joblib")

st.title("AI Diabetes Risk Prediction")
st.write("Machine Learning Based Educational Project")

st.subheader("Enter Your Details")

pregnancies = st.number_input("Pregnancies", 0, 20, 0)
glucose = st.number_input("Glucose", 0, 300, 100)
bp = st.number_input("Blood Pressure", 0, 200, 70)
skin = st.number_input("Skin Thickness", 0, 100, 20)
insulin = st.number_input("Insulin", 0, 1000, 80)
bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
age = st.number_input("Age", 1, 120, 30)

if st.button("Predict"):
    data = pd.DataFrame([{
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": bp,
        "SkinThickness": skin,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": dpf,
        "Age": age
    }])

    probability = model.predict_proba(data)[0][1]

    st.subheader("Prediction Result")
    st.write("Model-estimated probability:", round(probability * 100, 2), "%")

    st.info("Educational model output only. Not a medical diagnosis.")

st.warning("Do not use this application for medical decisions.")
