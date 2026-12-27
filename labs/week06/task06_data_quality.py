
from pathlib import Path
import pandas as pd

print("TASK 6: BASIC DATA-QUALITY INSPECTION")
print("--------------------------------------")

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]

EXPECTED_SPECIES = ["Adelie", "Chinstrap", "Gentoo"]
EXPECTED_ISLANDS = ["Biscoe", "Dream", "Torgersen"]


# Part A: Audit the Original Data

print("\nPART A: ORIGINAL DATA AUDIT")

print("\n1. Total Number of Records:")
print(len(penguins))

print("\n2. Missing Values Per Column:")
print(penguins.isna().sum())

print("\n3. Exact Duplicate Rows:")
print(penguins.duplicated().sum())

print("\n4. Missing Sex Values:")
print(penguins["sex"].isna().sum())

print("\n5. Nonpositive Measurements:")

for column in MEASUREMENT_COLUMNS:
    nonpositive_count = (penguins[column] <= 0).sum()
    print(column, ":", nonpositive_count)

print("\n6. Species Categories:")
print(penguins["species"].unique())

print("\n7. Island Categories:")
print(penguins["island"].unique())


# Part B: Create Intentionally Corrupted Test Data

print("\nPART B: INTENTIONALLY CORRUPTED TEST DATA")

corrupted_data = penguins.head(5).copy()

# Introduce a negative body mass
corrupted_data.loc[corrupted_data.index[0], "body_mass_g"] = -100

# Introduce an unexpected species
corrupted_data.loc[corrupted_data.index[1], "species"] = "UnknownSpecies"

# Introduce one exact duplicate row
corrupted_data = pd.concat(
    [corrupted_data, corrupted_data.iloc[[2]]],
    ignore_index=True
)

print("\nIntentionally Corrupted Data:")
print(corrupted_data)

print("\nTotal Records in Corrupted Data:")
print(len(corrupted_data))

print("\nNegative Body Mass Count:")
print((corrupted_data["body_mass_g"] < 0).sum())

print("\nUnexpected Species Names:")
unexpected_species = set(corrupted_data["species"].dropna()) - set(EXPECTED_SPECIES)
print(unexpected_species)

print("\nExact Duplicate Row Count:")
print(corrupted_data.duplicated().sum())


# Part C: Check Original Dataset Is Unchanged

print("\nPART C: ORIGINAL DATA PRESERVATION")

original_penguins = pd.read_csv(DATA_PATH)

print("Original Dataset Shape:", original_penguins.shape)
print("Original First Row Body Mass:", original_penguins.iloc[0]["body_mass_g"])
print("Original First Row Species:", original_penguins.iloc[0]["species"])

print("\nThe supplied CSV was not modified.")


# README Concepts

print("\nREADME CONCEPTS")
print("1. An exact duplicate has all column values matching another row.")
print("2. Missing values mean information is unavailable.")
print("3. Negative measurements can be invalid values.")
print("4. Missing sex may not matter when analyzing body measurements.")
