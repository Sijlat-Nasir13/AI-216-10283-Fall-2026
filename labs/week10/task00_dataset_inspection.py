
import pandas as pd
from pathlib import Path

# Load dataset
file_path = Path(__file__).with_name("Lab10_equipment_inspections.csv")
df = pd.read_csv(file_path)

# Display first five records
print("FIRST FIVE RECORDS")
print(df.head())

# Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isna().sum())

# Check target distribution
print("\nTARGET CLASS DISTRIBUTION")
print(df["needs_inspection"].value_counts())

# Check numeric and categorical columns
print("\nNUMERIC COLUMNS")
print(df.select_dtypes(include="number").columns.tolist())

print("\nCATEGORICAL COLUMNS")
print(df.select_dtypes(include=["str", "object"]).columns.tolist())