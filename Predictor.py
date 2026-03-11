import joblib
import numpy as np

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

def predict_transaction(features):
    features = np.array(features).reshape(1, -1)
    features = scaler.transform(features)
    prediction = model.predict(features)
    probability = model.predict_proba(features)[0][1]

    return {
        "prediction": int(prediction[0]),
        "fraud_probability": float(probability)
    }

# تست
if __name__ == "__main__":
    sample = [0.1] * 30  # مثال
    print(predict_transaction(sample))