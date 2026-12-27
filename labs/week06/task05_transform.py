
from pathlib import Path
import pandas as pd

print("TASK 5: DATA TYPES AND COLUMN TRANSFORMATIONS")
print("------------------------------------------------")


# Part A: Numeric Text Is Not Always Numeric

print("\nPART A: MESSY DATA")

raw_records = pd.DataFrame({
    "species": [" adelie ", "GENTOO", "Adelie", "Chinstrap"],
    "mass_text": ["3750", "4200", "not recorded", None]
})

print("\nOriginal DataFrame:")
print(raw_records)

print("\nOriginal Data Types:")
print(raw_records.dtypes)

print("\nOriginal Missing Values:")
print(raw_records.isnull().sum())

cleaned_records = raw_records.copy()

cleaned_records["species"] = (
    cleaned_records["species"].str.strip().str.capitalize()
)

cleaned_records["mass_text"] = pd.to_numeric(
    cleaned_records["mass_text"],
    errors="coerce"
)

print("\nTransformed DataFrame:")
print(cleaned_records)

print("\nTransformed Data Types:")
print(cleaned_records.dtypes)

print("\nTransformed Missing Values:")
print(cleaned_records.isnull().sum())

print("\nEntries Converted to Missing:")
print("The text 'not recorded' became NaN because it is not numeric.")
print("The original None value also remains missing.")


# Part B: Feature Columns on Real Dataset

print("\nPART B: PENGUIN FEATURE TRANSFORMATIONS")

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)

transformed_penguins = penguins.copy()

transformed_penguins["body_mass_kg"] = (
    transformed_penguins["body_mass_g"] / 1000
)

transformed_penguins["flipper_length_cm"] = (
    transformed_penguins["flipper_length_mm"] / 10
)

valid_bill_depth = transformed_penguins["bill_depth_mm"].gt(0)

transformed_penguins["bill_ratio"] = (
    transformed_penguins["bill_length_mm"]
    .div(transformed_penguins["bill_depth_mm"].where(valid_bill_depth))
)

print("\nNew Feature Columns:")
print(
    transformed_penguins[
        [
            "body_mass_kg",
            "flipper_length_cm",
            "bill_ratio"
        ]
    ].head()
)

print("\nNew Column Data Types:")
print(
    transformed_penguins[
        [
            "body_mass_kg",
            "flipper_length_cm",
            "bill_ratio"
        ]
    ].dtypes
)


# Part C: Clear Transformation Using assign()

print("\nPART C: USING ASSIGN()")

assigned_penguins = penguins.copy().assign(
    body_mass_kg=lambda df: df["body_mass_g"] / 1000,
    flipper_length_cm=lambda df: df["flipper_length_mm"] / 10
)

print(assigned_penguins[
    ["species", "body_mass_kg", "flipper_length_cm"]
].head())


# Original Data Check

print("\nORIGINAL DATA CHECK")
print("Original dataset shape:", penguins.shape)
print("Transformed dataset shape:", transformed_penguins.shape)
print("New columns in original dataset:")
print(
    "body_mass_kg" in penguins.columns,
    "flipper_length_cm" in penguins.columns,
    "bill_ratio" in penguins.columns
)


# README Concepts

print("\nREADME CONCEPTS")
print("1. These transformations use vectorized Pandas operations.")
print("2. Named columns make converted units clear and readable.")
print("3. Copying protects the original raw dataset.")
