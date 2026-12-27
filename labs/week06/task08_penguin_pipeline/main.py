
from pathlib import Path
import pandas as pd

from quality import (
    summarize_missing_values,
    count_exact_duplicates,
    count_invalid_measurements
)

from transform import (
    prepare_feature_table,
    summarize_by_species
)


# Locate the week06 folder

WEEK06_FOLDER = Path(__file__).resolve().parents[1]

DATA_PATH = WEEK06_FOLDER / "data" / "penguins.csv"

OUTPUT_FOLDER = WEEK06_FOLDER / "outputs"


# Load original dataset

penguins = pd.read_csv(DATA_PATH)

print("PENGUIN DATA INSPECTION PIPELINE")

print("\nORIGINAL DATASET")
print("Shape:", penguins.shape)
print("Total records:", len(penguins))


# Quality audit

print("\nQUALITY AUDIT")

print("\nMissing values in each column:")
print(summarize_missing_values(penguins))

print("\nExact duplicate rows:")
print(count_exact_duplicates(penguins))

print("\nRows with nonpositive measurements:")
print(count_invalid_measurements(penguins))


# Prepare feature table

print("\nPREPARING FEATURE TABLE")

features = prepare_feature_table(penguins)

print("Original shape:", penguins.shape)
print("Prepared shape:", features.shape)

print("Prepared rows are not greater than original rows:",
      len(features) <= len(penguins))


# Summarize by species

print("\nSPECIES SUMMARY")

species_summary = summarize_by_species(features)

print(species_summary)


# Create output folder

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


# Export CSV files

features_path = OUTPUT_FOLDER / "penguins_features.csv"

summary_path = OUTPUT_FOLDER / "species_summary.csv"

features.to_csv(features_path, index=False)

species_summary.to_csv(summary_path, index=False)

print("\nCSV FILES EXPORTED SUCCESSFULLY")


# Read exported files again

saved_features = pd.read_csv(features_path)

saved_summary = pd.read_csv(summary_path)


# Verify expected columns

expected_feature_columns = [
    "species",
    "island",
    "sex",
    "year",
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
    "body_mass_kg",
    "bill_ratio"
]

expected_summary_columns = [
    "species",
    "penguin_count",
    "mean_body_mass_kg",
    "mean_flipper_length_mm"
]

print("\nEXPORT VERIFICATION")

print("Feature columns exist:",
      all(column in saved_features.columns
          for column in expected_feature_columns))

print("Summary columns exist:",
      all(column in saved_summary.columns
          for column in expected_summary_columns))

print("Saved feature table shape:", saved_features.shape)

print("Saved summary shape:", saved_summary.shape)

print("\nPIPELINE COMPLETED")
