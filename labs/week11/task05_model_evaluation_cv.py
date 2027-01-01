
import pandas as pd

from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import make_scorer, precision_score

# Load dataset
df = pd.read_csv("labs/week11/data/Lab11_equipment_inspections.csv")

# Separate features and target
X = df.drop(columns=["record_id", "needs_inspection"])
y = df["needs_inspection"]

# Identify numeric and categorical features
numeric_features = X.select_dtypes(include="number").columns.tolist()
categorical_features = X.select_dtypes(
    include=["str", "object"]
).columns.tolist()

# Numeric preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("numeric", numeric_transformer, numeric_features),
    ("categorical", categorical_transformer, categorical_features)
])

# Create models
models = {
    "Baseline": DummyClassifier(strategy="most_frequent"),

    "Logistic Regression": LogisticRegression(max_iter=1000),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        min_samples_leaf=3,
        random_state=42
    )
}

# Five-fold stratified cross-validation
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

# Store model results
all_results = []

# Evaluate each model
for name, model in models.items():

    pipeline = Pipeline(steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ])

    results = cross_validate(
        pipeline,
        X,
        y,
        cv=cv,
        scoring=scoring,
        return_train_score=True
    )

    print("\nMODEL:", name)

    row = {"Model": name}

    for metric in scoring:

        test_scores = results["test_" + metric]
        train_scores = results["train_" + metric]

        row[metric + "_mean"] = test_scores.mean()
        row[metric + "_std"] = test_scores.std()

        print("\n", metric.upper())
        print("Validation Scores:", test_scores)
        print("Mean:", test_scores.mean())
        print("Standard Deviation:", test_scores.std())

        if metric == "recall":
            print("Training Recall Mean:", train_scores.mean())
            print("Validation Recall Mean:", test_scores.mean())

    all_results.append(row)

# Display final comparison
comparison = pd.DataFrame(all_results)

print("\nFINAL MODEL COMPARISON")
print(comparison.round(4).to_string(index=False))
