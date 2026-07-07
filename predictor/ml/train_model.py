from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from preprocess import preprocess_data


# Current folder
BASE_DIR = Path(__file__).resolve().parent

# Dataset path
csv_path = BASE_DIR.parent / "datasets" / "weather.csv"

# Load data
X, y = preprocess_data(csv_path)

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy : {accuracy*100:.2f}%")

# Save model
joblib.dump(model, BASE_DIR / "weather_model.pkl")

print("Model Saved Successfully!")