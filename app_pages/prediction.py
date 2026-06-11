import streamlit as st
import pandas as pd

from utils.model_loader import (
    diabetes_model,
    heart_model,
    cancer_model
)

from utils.prediction_db import (
    save_prediction
)

from utils.report_generator import (
    create_report
)


def get_risk(confidence):

    if confidence >= 90:
        return "High"

    elif confidence >= 75:
        return "Medium"

    return "Low"


def show_prediction():

    st.title("🩺 Disease Prediction")

    patient_name = st.text_input(
        "Patient Name"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

    disease = st.selectbox(
        "Select Disease",
        [
            "Diabetes",
            "Heart Disease",
            "Breast Cancer"
        ]
    )

    st.divider()

    # ==================================
    # DIABETES PREDICTION
    # ==================================

    if disease == "Diabetes":
        

        gender = st.selectbox(
            "Gender",
            [
                "Male",
                "Female",
                "Other"
            ]
        )

        hypertension = st.selectbox(
            "Hypertension",
            [0, 1]
        )

        heart_disease = st.selectbox(
            "Heart Disease",
            [0, 1]
        )

        smoking_history = st.selectbox(
            "Smoking History",
            [
                "never",
                "former",
                "current",
                "not current",
                "ever",
                "No Info"
            ]
        )

        bmi = st.number_input(
            "BMI",
            value=25.0
        )

        hba1c = st.number_input(
            "HbA1c Level",
            value=5.5
        )

        glucose = st.number_input(
            "Blood Glucose Level",
            value=120
        )

        if st.button(
            "🔍 Predict Diabetes",
            use_container_width=True
        ):

            data = pd.DataFrame([{
                "gender": gender,
                "age": age,
                "hypertension": hypertension,
                "heart_disease": heart_disease,
                "smoking_history": smoking_history,
                "bmi": bmi,
                "HbA1c_level": hba1c,
                "blood_glucose_level": glucose
            }])

            pred = diabetes_model.predict(
                data
            )[0]

            prob = diabetes_model.predict_proba(
                data
            )[0]

            confidence = round(
                max(prob) * 100,
                2
            )

            result = (
                "Positive"
                if pred == 1
                else "Negative"
            )

            risk = get_risk(
                confidence
            )

            save_prediction(
                st.session_state.user[2],
                patient_name,
                age,
                disease,
                result,
                confidence,
                risk
            )

            st.success(
                f"Prediction Result: {result}"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Confidence",
                    f"{confidence}%"
                )

            with col2:
                st.metric(
                    "Risk Level",
                    risk
                )

            report_file = "medical_report.pdf"

            create_report(
                report_file,
                patient_name,
                disease,
                result,
                confidence,
                risk
            )

            with open(
                report_file,
                "rb"
            ) as pdf:

                st.download_button(
                    "📄 Download PDF Report",
                    pdf,
                    file_name="Diabetes_Report.pdf",
                    mime="application/pdf"
                )

    # ==================================
    # HEART DISEASE PREDICTION
    # ==================================

    elif disease == "Heart Disease":

        sex = st.selectbox(
            "Sex",
            [0, 1]
        )

        cp = st.number_input(
            "Chest Pain Type",
            value=0
        )

        trestbps = st.number_input(
            "Resting Blood Pressure",
            value=120
        )

        chol = st.number_input(
            "Cholesterol",
            value=200
        )

        fbs = st.number_input(
            "Fasting Blood Sugar",
            value=0
        )

        restecg = st.number_input(
            "Rest ECG",
            value=0
        )

        thalach = st.number_input(
            "Maximum Heart Rate",
            value=150
        )

        exang = st.number_input(
            "Exercise Induced Angina",
            value=0
        )

        oldpeak = st.number_input(
            "Old Peak",
            value=1.0
        )

        slope = st.number_input(
            "Slope",
            value=1
        )

        ca = st.number_input(
            "CA",
            value=0
        )

        thal = st.number_input(
            "Thal",
            value=2
        )

        if st.button(
            "❤️ Predict Heart Disease",
            use_container_width=True
        ):

            data = pd.DataFrame([[
                age,
                sex,
                cp,
                trestbps,
                chol,
                fbs,
                restecg,
                thalach,
                exang,
                oldpeak,
                slope,
                ca,
                thal
            ]])

            pred = heart_model.predict(
                data
            )[0]

            prob = heart_model.predict_proba(
                data
            )[0]

            confidence = round(
                max(prob) * 100,
                2
            )

            result = (
                "Positive"
                if pred == 1
                else "Negative"
            )

            risk = get_risk(
                confidence
            )

            save_prediction(
                st.session_state.user[2],
                patient_name,
                age,
                disease,
                result,
                confidence,
                risk
            )

            st.success(
                f"Prediction Result: {result}"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Confidence",
                    f"{confidence}%"
                )

            with col2:
                st.metric(
                    "Risk Level",
                    risk
                )

            report_file = "medical_report.pdf"

            create_report(
                report_file,
                patient_name,
                disease,
                result,
                confidence,
                risk
            )

            with open(
                report_file,
                "rb"
            ) as pdf:

                st.download_button(
                    "📄 Download PDF Report",
                    pdf,
                    file_name="Heart_Report.pdf",
                    mime="application/pdf"
                )

    # ==================================
    # BREAST CANCER
    # ==================================

    elif disease == "Breast Cancer":

     st.subheader("🧬 Breast Cancer Prediction Form")

    radius_mean = st.number_input("Radius Mean", value=0.0)
    texture_mean = st.number_input("Texture Mean", value=0.0)
    perimeter_mean = st.number_input("Perimeter Mean", value=0.0)
    area_mean = st.number_input("Area Mean", value=0.0)
    smoothness_mean = st.number_input("Smoothness Mean", value=0.0)

    # (baaki 25 features tum isi pattern me add kar sakti ho)

    if st.button("🔬 Predict Breast Cancer", use_container_width=True):

        data = pd.DataFrame([[
            radius_mean,
            texture_mean,
            perimeter_mean,
            area_mean,
            smoothness_mean
        ]])

        pred = cancer_model.predict(data)[0]
        prob = cancer_model.predict_proba(data)[0]

        confidence = round(max(prob) * 100, 2)

        result = "Positive" if pred == 1 else "Negative"

        risk = get_risk(confidence)

        save_prediction(
            st.session_state.user[2],
            patient_name,
            age,
            disease,
            result,
            confidence,
            risk
        )

        st.success(f"Prediction Result: {result}")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Confidence", f"{confidence}%")

        with col2:
            st.metric("Risk Level", risk)