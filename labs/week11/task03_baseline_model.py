
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import make_scorer, precision_score

# Load dataset
df = pd.read_csv("labs/week11/data/Lab11_equipment_inspections.csv")

# Separate features and target
X = df.drop(columns=["record_id", "needs_inspection"])
y = df["needs_inspection"]

# Create baseline model
model = DummyClassifier(strategy="most_frequent")

# Create five-fold cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Evaluation metrics
scoring = {
    "recall": "recall",
    "precision": make_scorer(precision_score, zero_division=0),
    "f1": "f1",
    "balanced_accuracy": "balanced_accuracy",
    "roc_auc": "roc_auc"
}

# Evaluate baseline model
results = cross_validate(
    model,
    X,
    y,
    cv=cv,
    scoring=scoring
)

# Display results
print("BASELINE MODEL EVALUATION")

print("\nMOST FREQUENT CLASS")
print(y.mode()[0])

print("\nCROSS-VALIDATION RESULTS")

for metric in scoring:
    scores = results["test_" + metric]

    print("\n", metric.upper())
    print("Fold Scores:", scores)
    print("Mean:", scores.mean())
    print("Standard Deviation:", scores.std())
