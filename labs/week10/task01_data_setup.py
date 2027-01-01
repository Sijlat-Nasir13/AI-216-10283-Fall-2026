
import pandas as pd
from pathlib import Path

# Load dataset
file_path = Path(__file__).with_name("Lab10_equipment_inspections.csv")
df = pd.read_csv(file_path)

# Separate features and target
X = df.drop(columns=["needs_inspection", "record_id"])
y = df["needs_inspection"]

# Display results
print("Dataset shape:", df.shape)

print("\nFeature data:")
print(X.head())

print("\nTarget data:")
print(y.head())

print("\nFeature shape:", X.shape)
print("Target shape:", y.shape)
