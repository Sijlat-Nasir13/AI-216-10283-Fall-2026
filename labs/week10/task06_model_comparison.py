
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Load dataset
file_path = Path(__file__).with_name("Lab10_equipment_inspections.csv")
df = pd.read_csv(file_path)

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

# Baseline model
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)

# Numeric Logistic Regression
numeric_model = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000))
])

numeric_model.fit(X_train[numeric_features], y_train)
numeric_predictions = numeric_model.predict(X_test[numeric_features])

# Combined Logistic Regression
combined_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])

combined_model.fit(X_train, y_train)
combined_predictions = combined_model.predict(X_test)

# Decision Tree
decision_tree = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", DecisionTreeClassifier(max_depth=4, random_state=42))
])

decision_tree.fit(X_train, y_train)
tree_predictions = decision_tree.predict(X_test)

# Function to calculate metrics
def evaluate_model(name, actual, predicted):
    return {
        "Model": name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision": precision_score(actual, predicted, zero_division=0),
        "Recall": recall_score(actual, predicted, zero_division=0),
        "F1 Score": f1_score(actual, predicted, zero_division=0)
    }

# Compare all models
results = [
    evaluate_model("Baseline", y_test, baseline_predictions),
    evaluate_model("Numeric Logistic Regression", y_test, numeric_predictions),
    evaluate_model("Combined Logistic Regression", y_test, combined_predictions),
    evaluate_model("Decision Tree", y_test, tree_predictions)
]

comparison = pd.DataFrame(results)

print("MODEL COMPARISON")
print(comparison.to_string(index=False))
