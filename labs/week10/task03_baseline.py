
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
file_path = Path(__file__).with_name("Lab10_equipment_inspections.csv")
df = pd.read_csv(file_path)

# Separate features and target
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create baseline model
baseline = DummyClassifier(strategy="most_frequent")

# Train model
baseline.fit(X_train, y_train)

# Make predictions
predictions = baseline.predict(X_test)

# Evaluate model
print("Baseline Accuracy:", accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))
