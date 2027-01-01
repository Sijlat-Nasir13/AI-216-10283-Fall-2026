
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
file_path = Path(__file__).with_name("Lab10_equipment_inspections.csv")
df = pd.read_csv(file_path)

# Separate features and target
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]

# Select numeric features
numeric_features = [
    "temperature_c",
    "vibration_mm_s",
    "runtime_hours",
    "days_since_service"
]

X_numeric = X[numeric_features]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X_numeric,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create numeric pipeline
numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

# Train model
numeric_pipeline.fit(X_train, y_train)

# Make predictions
predictions = numeric_pipeline.predict(X_test)

# Evaluate model
print("Numeric Logistic Regression Accuracy:",
      accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))
