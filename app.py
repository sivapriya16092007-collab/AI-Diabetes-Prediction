
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="AI Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("diabetes_risk_pipeline.joblib")

model = load_model()

# Language translations
translations = {
    "English": {
        "title": "AI Diabetes Risk Prediction",
        "subtitle": "Machine Learning Based Educational Application",
        "details": "Enter Your Details",
        "preg": "Pregnancies",
        "glucose": "Glucose",
        "bp": "Blood Pressure",
        "skin": "Skin Thickness",
        "insulin": "Insulin",
        "bmi": "BMI",
        "dpf": "Diabetes Pedigree Function",
        "age": "Age",
        "predict": "Predict",
        "result": "Prediction Result",
        "positive": "Model predicts: Positive Class (Class 1)",
        "negative": "Model predicts: Negative Class (Class 0)",
        "probability": "Estimated positive-class probability",
        "disclaimer": "This is an educational model output, not a medical diagnosis.",
        "warning": "Do not use this application for medical decisions.",
        "privacy": "This application does not include a database or a feature to save your entered health details."
    },
    "தமிழ்": {
        "title": "AI நீரிழிவு ஆபத்து கணிப்பு",
        "subtitle": "இயந்திரக் கற்றல் அடிப்படையிலான கல்விச் செயலி",
        "details": "உங்கள் விவரங்களை உள்ளிடவும்",
        "preg": "கர்ப்ப எண்ணிக்கை",
        "glucose": "குளுக்கோஸ் அளவு",
        "bp": "இரத்த அழுத்தம்",
        "skin": "தோல் தடிமன்",
        "insulin": "இன்சுலின்",
        "bmi": "BMI",
        "dpf": "நீரிழிவு குடும்ப வரலாற்றுக் காரணி",
        "age": "வயது",
        "predict": "கணிக்கவும்",
        "result": "கணிப்பு முடிவு",
        "positive": "மாதிரி கணிப்பு: நேர்மறை வகுப்பு (Class 1)",
        "negative": "மாதிரி கணிப்பு: எதிர்மறை வகுப்பு (Class 0)",
        "probability": "நேர்மறை வகுப்பிற்கான மதிப்பிடப்பட்ட நிகழ்தகவு",
        "disclaimer": "இது கல்வி நோக்கத்திற்கான மாதிரி முடிவு மட்டுமே; மருத்துவ நோயறிதல் அல்ல.",
        "warning": "மருத்துவ முடிவுகளுக்கு இந்தச் செயலியைப் பயன்படுத்த வேண்டாம்.",
        "privacy": "இந்தச் செயலியில் உங்கள் உடல்நல விவரங்களைச் சேமிக்கும் தரவுத்தளம் இல்லை."
    },
    "हिन्दी": {
        "title": "AI मधुमेह जोखिम पूर्वानुमान",
        "subtitle": "मशीन लर्निंग आधारित शैक्षिक एप्लिकेशन",
        "details": "अपना विवरण दर्ज करें",
        "preg": "गर्भधारण की संख्या",
        "glucose": "ग्लूकोज",
        "bp": "रक्तचाप",
        "skin": "त्वचा की मोटाई",
        "insulin": "इंसुलिन",
        "bmi": "BMI",
        "dpf": "मधुमेह पारिवारिक कारक",
        "age": "आयु",
        "predict": "पूर्वानुमान करें",
        "result": "पूर्वानुमान परिणाम",
        "positive": "मॉडल का अनुमान: सकारात्मक वर्ग (Class 1)",
        "negative": "मॉडल का अनुमान: नकारात्मक वर्ग (Class 0)",
        "probability": "सकारात्मक वर्ग की अनुमानित संभावना",
        "disclaimer": "यह केवल शैक्षिक मॉडल परिणाम है, चिकित्सा निदान नहीं।",
        "warning": "चिकित्सा संबंधी निर्णयों के लिए इस एप्लिकेशन का उपयोग न करें।",
        "privacy": "इस एप्लिकेशन में आपके स्वास्थ्य विवरण सहेजने के लिए डेटाबेस नहीं है।"
    }
}

# Language selection
language = st.selectbox(
    "🌐 Select Language / மொழியைத் தேர்ந்தெடுக்கவும்",
    ["English", "தமிழ்", "हिन्दी"]
)

t = translations[language]

# Header
st.title("🩺 " + t["title"])
st.write(t["subtitle"])
st.divider()

st.subheader(t["details"])

# Input form
with st.form("diabetes_form"):

    col1, col2 = st.columns(2)

    with col1:
        pregnancies = st.number_input(t["preg"], 0, 20, 0)
        glucose = st.number_input(t["glucose"], 0, 300, 100)
        bp = st.number_input(t["bp"], 0, 200, 70)
        skin = st.number_input(t["skin"], 0, 100, 20)

    with col2:
        insulin = st.number_input(t["insulin"], 0, 1000, 80)
        bmi = st.number_input(t["bmi"], 0.0, 70.0, 25.0)
        dpf = st.number_input(t["dpf"], 0.0, 3.0, 0.5)
        age = st.number_input(t["age"], 1, 120, 30)

    submitted = st.form_submit_button(
        "🔍 " + t["predict"],
        use_container_width=True
    )

# Prediction
if submitted:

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

    try:
        prediction = model.predict(data)[0]
        probabilities = model.predict_proba(data)[0]

        classes = list(model.classes_)

        positive_index = next(
            (i for i, c in enumerate(classes) if str(c) == "1"),
            None
        )

        if positive_index is None and len(classes) == 2:
            positive_index = 1

        if positive_index is None:
            st.error("Unable to identify the positive model class.")
        else:
            probability = probabilities[positive_index] * 100

            st.divider()
            st.subheader("📊 " + t["result"])

            if str(prediction) == "1":
                st.error("⚠️ " + t["positive"])
            elif str(prediction) == "0":
                st.success("✓ " + t["negative"])
            else:
                st.info("Model predicted class: " + str(prediction))

            st.metric(
                t["probability"],
                f"{probability:.2f}%"
            )

            st.progress(float(probability / 100))

            st.info("ℹ️ " + t["disclaimer"])

    except Exception as e:
        st.error("Prediction error: " + str(e))

st.divider()

st.warning("⚕️ " + t["warning"])
st.caption("🔒 " + t["privacy"])
