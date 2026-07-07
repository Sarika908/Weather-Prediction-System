from pathlib import Path
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
import joblib


def preprocess_data(csv_path):
    # Load dataset
    df = pd.read_csv(csv_path)

    # Features
    X = df.drop("WeatherCondition", axis=1)

    # Target
    y = df["WeatherCondition"]

    # Encode labels
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(y)

    # Scale features
    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    # Save encoder and scaler
    BASE_DIR = Path(__file__).resolve().parent

    joblib.dump(label_encoder, BASE_DIR / "label_encoder.pkl")
    joblib.dump(scaler, BASE_DIR / "scaler.pkl")

    return X, y