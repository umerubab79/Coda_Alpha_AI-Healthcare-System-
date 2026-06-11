import joblib


diabetes_model = joblib.load(
    "models/diabetes.pkl"
)

heart_model = joblib.load(
    "models/heart.pkl"
)

cancer_model = joblib.load(
    "models/cancer.pkl"
)