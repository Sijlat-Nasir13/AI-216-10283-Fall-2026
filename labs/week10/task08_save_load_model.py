
import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression

# Project folder
folder = Path(__file__).parent

# Load training dataset
df = pd.read_csv(folder / "Lab10_equipment_inspections.csv")

# Separate features and target
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]

# Define features
numeric_features = [
    "temperature_c",
    "vibration_mm_s",
    "runtime_hours",
    "days_since_service"
]

categorical_features = ["site", "machine_type"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Numeric preprocessing
numeric_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

# Create complete model pipeline
model_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model_pipeline.fit(X_train, y_train)

# Make predictions before saving
original_predictions = model_pipeline.predict(X_test)

# Create models folder
models_folder = folder / "models"
models_folder.mkdir(exist_ok=True)

# Save complete pipeline
model_path = models_folder / "equipment_model.joblib"
joblib.dump(model_pipeline, model_path)

print("Model saved successfully!")

# Load saved model
loaded_model = joblib.load(model_path)

print("Model loaded successfully!")

# Make predictions using loaded model
loaded_predictions = loaded_model.predict(X_test)

# Compare predictions
print("\nOriginal predictions:")
print(original_predictions)

print("\nLoaded model predictions:")
print(loaded_predictions)

print("\nPredictions match:",
      (original_predictions == loaded_predictions).all())
