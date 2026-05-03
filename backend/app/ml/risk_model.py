import numpy as np
from sklearn.ensemble import RandomForestClassifier

def train_demo_model():
    # heart_rate, systolic, diastolic, oxygen, temp, glucose, sleep
    X = np.array([
        [72, 118, 78, 98, 36.7, 95, 7],
        [85, 125, 82, 97, 37.0, 110, 6],
        [110, 145, 95, 95, 37.5, 160, 4],
        [130, 160, 100, 92, 38.5, 210, 3],
        [55, 105, 70, 99, 36.4, 85, 8],
        [118, 150, 92, 93, 38.1, 190, 5],
    ])
    y = np.array([0, 0, 1, 2, 0, 2])  # 0 low, 1 medium, 2 high
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)
    return model

MODEL = train_demo_model()

def predict_risk(vital):
    X = np.array([[
        vital.heart_rate,
        vital.systolic_bp,
        vital.diastolic_bp,
        vital.oxygen,
        vital.temperature,
        vital.glucose,
        vital.sleep_hours
    ]])
    pred = int(MODEL.predict(X)[0])
    proba = MODEL.predict_proba(X)[0].tolist()
    labels = {0: "low", 1: "medium", 2: "high"}
    return {
        "risk_level": labels[pred],
        "probabilities": proba,
        "message": "ML prediction is educational and based on demo training data."
    }
