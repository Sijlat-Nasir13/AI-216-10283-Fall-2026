
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"

df = pd.read_csv(
    DATA_PATH,
    dtype={
        "observation_id": "string",
        "space_id": "string"
    }
)

print("INITIAL DATA QUALITY AUDIT")

# Part A — Load and Observe

print("\n1. DATASET SHAPE")
print("Rows and columns:", df.shape)

print("\n2. COLUMN NAMES")
print(df.columns.tolist())

print("\n3. DATA TYPES")
print(df.dtypes)

print("\n4. FIRST FIVE ROWS")
print(df.head())

print("\n5. LAST FIVE ROWS")
print(df.tail())

print("\n6. MISSING VALUES")
missing_count = df.isna().sum()
missing_percentage = (df.isna().mean() * 100).round(2)

missing_report = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percentage
})

print(missing_report)

print("\n7. UNIQUE SPACE IDs")
print(df["space_id"].unique())
print("Number of unique spaces:", df["space_id"].nunique())

print("\n8. RAW SPACE TYPE FREQUENCIES")
print(df["space_type"].value_counts(dropna=False))

# Part B — Distinguish Types of Problems

print("\n9. EXACT DUPLICATE ROWS")
exact_duplicates = df.duplicated().sum()
print("Duplicate rows:", exact_duplicates)

print("\n10. REPEATED OBSERVATION IDs")
repeated_ids = df.duplicated(subset=["observation_id"]).sum()
print("Rows with previously appeared observation_id:", repeated_ids)

print("\n11. MISSING REQUIRED MEASUREMENTS")
required_measurements = ["occupied_seats", "seat_capacity"]

missing_required_rows = df[required_measurements].isna().any(axis=1).sum()
missing_required_cells = df[required_measurements].isna().sum().sum()

print("Rows with missing required measurements:", missing_required_rows)
print("Total missing required measurement cells:", missing_required_cells)

print("\n12. MISSING OPTIONAL MEASUREMENTS")
optional_measurements = ["noise_db", "temperature_c"]

missing_optional_rows = df[optional_measurements].isna().any(axis=1).sum()
missing_optional_cells = df[optional_measurements].isna().sum().sum()

print("Rows with missing optional measurements:", missing_optional_rows)
print("Total missing optional measurement cells:", missing_optional_cells)

print("\nAUDIT COMPLETED")
print("Original dataset remains unchanged.")
