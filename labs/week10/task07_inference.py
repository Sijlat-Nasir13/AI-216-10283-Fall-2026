
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression

# Load training dataset
folder = Path(__file__).parent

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

# Create and train model
model_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

model_pipeline.fit(X_train, y_train)

# Load new equipment readings
new_file = folder / "Lab10_new_equipment_readings.csv"
new_data = pd.read_csv(new_file)

# Remove record_id if it exists
new_features = new_data.drop(columns=["record_id"], errors="ignore")

# Make predictions
predictions = model_pipeline.predict(new_features)

# Display predictions
results = new_data.copy()
results["predicted_needs_inspection"] = predictions

print("New Equipment Predictions:")
print(results.to_string(index=False))
