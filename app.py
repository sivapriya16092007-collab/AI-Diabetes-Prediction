
import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="DiabetesCare AI",
    page_icon="🩺",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():
    return joblib.load("diabetes_risk_pipeline.joblib")

model = load_model()

# ---------------- LANGUAGE SETTINGS ----------------

translations = {
    "English": {
        "title": "DiabetesCare AI",
        "subtitle": "AI-Powered Diabetes Risk Awareness Platform",
        "home": "Dashboard",
        "assessment": "Risk Assessment",
        "education": "Diabetes Awareness",
        "language": "Choose Language",
        "details": "Enter Your Details",
        "preg": "Pregnancies",
        "glucose": "Glucose",
        "bp": "Blood Pressure",
        "skin": "Skin Thickness",
        "insulin": "Insulin",
        "bmi": "BMI",
        "dpf": "Diabetes Pedigree Function",
        "age": "Age",
        "predict": "Analyze My Details",
        "result": "AI Assessment Result",
        "positive": "Model Positive Class",
        "negative": "Model Negative Class",
        "probability": "Estimated Positive-Class Probability",
        "disclaimer": "This educational tool is not a medical diagnosis."
    },
    "Tamil": {
        "title": "DiabetesCare AI",
        "subtitle": "செயற்கை நுண்ணறிவு நீரிழிவு விழிப்புணர்வு தளம்",
        "home": "முகப்பு",
        "assessment": "மதிப்பீடு",
        "education": "நீரிழிவு விழிப்புணர்வு",
        "language": "மொழியை தேர்ந்தெடுக்கவும்",
        "details": "உங்கள் விவரங்களை உள்ளிடவும்",
        "preg": "கர்ப்ப எண்ணிக்கை",
        "glucose": "குளுக்கோஸ்",
        "bp": "இரத்த அழுத்தம்",
        "skin": "தோல் தடிமன்",
        "insulin": "இன்சுலின்",
        "bmi": "BMI",
        "dpf": "குடும்ப வரலாறு குறியீடு",
        "age": "வயது",
        "predict": "விவரங்களை பகுப்பாய்வு செய்",
        "result": "AI மதிப்பீட்டு முடிவு",
        "positive": "மாதிரியின் நேர்மறை வகுப்பு",
        "negative": "மாதிரியின் எதிர்மறை வகுப்பு",
        "probability": "நேர்மறை வகுப்பிற்கான மதிப்பிடப்பட்ட நிகழ்தகவு",
        "disclaimer": "இது கல்வி நோக்கத்திற்கான கருவி மட்டுமே; மருத்துவ நோயறிதல் அல்ல."
    },
    "Hindi": {
        "title": "DiabetesCare AI",
        "subtitle": "AI आधारित मधुमेह जागरूकता मंच",
        "home": "डैशबोर्ड",
        "assessment": "जोखिम मूल्यांकन",
        "education": "मधुमेह जागरूकता",
        "language": "भाषा चुनें",
        "details": "अपना विवरण दर्ज करें",
        "preg": "गर्भधारण की संख्या",
        "glucose": "ग्लूकोज",
        "bp": "रक्तचाप",
        "skin": "त्वचा की मोटाई",
        "insulin": "इंसुलिन",
        "bmi": "BMI",
        "dpf": "डायबिटीज पेडिग्री फंक्शन",
        "age": "आयु",
        "predict": "विश्लेषण करें",
        "result": "AI मूल्यांकन परिणाम",
        "positive": "मॉडल सकारात्मक वर्ग",
        "negative": "मॉडल नकारात्मक वर्ग",
        "probability": "अनुमानित सकारात्मक वर्ग संभावना",
        "disclaimer": "यह केवल शैक्षिक उपकरण है, चिकित्सा निदान नहीं।"
    }
}

# ---------------- SIDEBAR ----------------

st.sidebar.title("🩺 DiabetesCare AI")

language = st.sidebar.selectbox(
    "Language / மொழி / भाषा",
    ["English", "Tamil", "Hindi"]
)

t = translations[language]

page = st.sidebar.radio(
    "Navigation",
    [t["home"], t["assessment"], t["education"]]
)

font_size = st.sidebar.select_slider(
    "Text Size",
    options=["Small", "Medium", "Large"],
    value="Medium"
)

font_sizes = {"Small": "14px", "Medium": "17px", "Large": "20px"}

st.markdown(
    f"""
    <style>
    html, body, [class*="css"] {{
        font-size: {font_sizes[font_size]};
    }}
    .main-title {{
        font-size: 38px;
        font-weight: 800;
        color: #176B87;
    }}
    .subtitle {{
        color: #64748b;
        font-size: 17px;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------

st.markdown(
    f'<div class="main-title">{t["title"]}</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="subtitle">{t["subtitle"]}</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- DASHBOARD ----------------

if page == t["home"]:

    st.subheader(t["home"])

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Platform", "AI Powered")

    with col2:
        st.metric("Languages", "3")

    with col3:
        st.metric("Mode", "Educational")

    st.info(
        "Welcome! This platform helps users understand "
        "an educational machine-learning model and learn "
        "about diabetes awareness."
    )

    st.subheader("Platform Features")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### 🧠 AI Assessment")
        st.write("Explore an educational model estimate.")

        st.markdown("### 🌐 Multiple Languages")
        st.write("Switch between English, Tamil and Hindi.")

    with c2:
        st.markdown("### 📊 Visual Insights")
        st.write("View entered values in a simple chart.")

        st.markdown("### ♿ Accessibility")
        st.write("Adjust the text size.")

# ---------------- RISK ASSESSMENT ----------------

elif page == t["assessment"]:

    st.subheader(t["details"])

    st.write(
        "Enter sample or authorized data for educational exploration."
    )

    with st.form("assessment_form"):

        c1, c2 = st.columns(2)

        with c1:
            pregnancies = st.number_input(
                t["preg"], 0, 20, 0
            )
            glucose = st.number_input(
                t["glucose"], 0, 300, 100
            )
            bp = st.number_input(
                t["bp"], 0, 200, 70
            )
            skin = st.number_input(
                t["skin"], 0, 100, 20
            )

        with c2:
            insulin = st.number_input(
                t["insulin"], 0, 1000, 80
            )
            bmi = st.number_input(
                t["bmi"], 0.0, 70.0, 25.0
            )
            dpf = st.number_input(
                t["dpf"], 0.0, 3.0, 0.5
            )
            age = st.number_input(
                t["age"], 1, 120, 30
            )

        submitted = st.form_submit_button(
            t["predict"],
            use_container_width=True
        )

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
                1 if len(classes) > 1 else 0
            )

            probability = float(probabilities[positive_index])

            st.divider()
            st.subheader(t["result"])

            if str(prediction) == "1":
                st.warning(t["positive"])
            else:
                st.success(t["negative"])

            st.metric(
                t["probability"],
                f"{probability * 100:.2f}%"
            )

            st.progress(probability)

            st.caption(
                "This percentage is the model's estimated probability "
                "for its positive class, not a confirmed medical risk."
            )

            st.subheader("Input Data Visualization")

            chart_data = pd.DataFrame({
                "Parameter": [
                    "Glucose", "Blood Pressure",
                    "Skin Thickness", "Insulin", "BMI", "Age"
                ],
                "Value": [
                    glucose, bp, skin, insulin, bmi, age
                ]
            })

            st.bar_chart(
                chart_data.set_index("Parameter")
            )

            st.info(t["disclaimer"])

        except Exception as e:
            st.error("Prediction could not be completed.")
            st.caption(str(e))

# ---------------- EDUCATION ----------------

elif page == t["education"]:

    st.subheader(t["education"])

    st.markdown("### What is Diabetes?")
    st.write(
        "Diabetes is a long-term health condition that affects "
        "how the body regulates blood glucose."
    )

    st.markdown("### Common Topics to Understand")

    with st.expander("What is blood glucose?"):
        st.write(
            "Blood glucose is the amount of sugar present in the blood."
        )

    with st.expander("Why is regular health awareness important?"):
        st.write(
            "Understanding health information and consulting "
            "qualified healthcare professionals can support "
            "informed health decisions."
        )

    with st.expander("Can an AI model diagnose diabetes?"):
        st.write(
            "No. This project is an educational machine-learning "
            "demonstration. Diagnosis requires qualified medical "
            "assessment and appropriate tests."
        )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "DiabetesCare AI | Educational Machine Learning Project | "
    "Not a substitute for professional medical advice."
)
