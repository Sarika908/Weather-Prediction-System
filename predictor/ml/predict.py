from pathlib import Path
import numpy as np
import joblib

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(BASE_DIR / "weather_model.pkl")
scaler = joblib.load(BASE_DIR / "scaler.pkl")
label_encoder = joblib.load(BASE_DIR / "label_encoder.pkl")


def predict_weather(
    temperature,
    humidity,
    windspeed,
    pressure,
    cloudcover,
    visibility,
    rainfall,
):
    data = np.array([[
        temperature,
        humidity,
        windspeed,
        pressure,
        cloudcover,
        visibility,
        rainfall
    ]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    return label_encoder.inverse_transform(prediction)[0]