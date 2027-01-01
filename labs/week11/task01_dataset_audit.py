
import pandas as pd

# Load dataset
df = pd.read_csv("labs/week11/data/Lab11_equipment_inspections.csv")

# Display dataset information
print("DATASET SHAPE")
print(df.shape)

print("\nFIRST FIVE RECORDS")
print(df.head())

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

# Target distribution
print("\nTARGET DISTRIBUTION")
print(df["needs_inspection"].value_counts())

print("\nTARGET PERCENTAGES")
print(df["needs_inspection"].value_counts(normalize=True) * 100)

# Separate features and target
X = df.drop(columns=["record_id", "needs_inspection"])
y = df["needs_inspection"]

# Identify numeric and categorical features
numeric_columns = X.select_dtypes(include="number").columns.tolist()
categorical_columns = X.select_dtypes(
    include=["str", "object"]
).columns.tolist()

print("\nNUMERIC COLUMNS")
print(numeric_columns)

print("\nCATEGORICAL COLUMNS")
print(categorical_columns)

# Display features and target
print("\nFEATURES SHAPE")
print(X.shape)

print("\nTARGET SHAPE")
print(y.shape)

print("\nFEATURE COLUMNS")
print(X.columns.tolist())
