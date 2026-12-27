
from pathlib import Path
import pandas as pd

print("TASK 7 — ENCODING, SCALING AND REPRODUCIBILITY")

BASE_FOLDER = Path(__file__).resolve().parent
DATA_PATH = BASE_FOLDER / "outputs" / "valid_observations.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# PART A — ONE-HOT ENCODING

print("\nPART A — CATEGORICAL INDICATORS")

original_rows = len(df)

expected_categories = ["computer", "group", "quiet"]

print("Original categories:")
print(sorted(df["space_type"].dropna().unique()))

encoded_columns = pd.get_dummies(
    df["space_type"],
    prefix="space_type",
    dtype=int
)

encoded_df = pd.concat(
    [df.copy(), encoded_columns],
    axis=1
)

print("\nEncoded columns:")
print(encoded_columns.head())

print("\nExpected categories:", expected_categories)
print("Actual categories:", sorted(df["space_type"].dropna().unique()))
print("Original rows:", original_rows)
print("Rows after encoding:", len(encoded_df))
print("Original space_type column preserved:", "space_type" in encoded_df.columns)

# PART B — PRESERVE MISSINGNESS

print("\nPART B — MISSINGNESS INDICATORS")

features_df = encoded_df.copy()

features_df["noise_was_missing"] = features_df["noise_db"].isna()
features_df["temperature_was_missing"] = features_df["temperature_c"].isna()

print("Missing noise values:", features_df["noise_was_missing"].sum())
print("Missing temperature values:", features_df["temperature_was_missing"].sum())

# Keep a table with original missing values unchanged
original_missingness = features_df.copy()

print("\nOriginal missing values are preserved:")
print(original_missingness[[
    "observation_id",
    "noise_db",
    "noise_was_missing",
    "temperature_c",
    "temperature_was_missing"
]].head())

# Create a separate demonstration copy for median imputation
imputed_df = features_df.copy()

# Use overall column medians, not category-specific medians
noise_median = imputed_df["noise_db"].median()
temperature_median = imputed_df["temperature_c"].median()

if pd.notna(noise_median):
    imputed_df["noise_db"] = imputed_df["noise_db"].fillna(noise_median)

if pd.notna(temperature_median):
    imputed_df["temperature_c"] = imputed_df["temperature_c"].fillna(
        temperature_median
    )

print("\nOverall noise median:", noise_median)
print("Overall temperature median:", temperature_median)

print("Missing noise after imputation:", imputed_df["noise_db"].isna().sum())
print(
    "Missing temperature after imputation:",
    imputed_df["temperature_c"].isna().sum()
)

print("Missingness flags are retained in the imputed table.")

# PART C — NUMERICAL SCALING

print("\nPART C — MIN-MAX SCALING AND STANDARDIZATION")

scaling_column = "noise_db"

values = features_df[scaling_column].dropna()

if len(values) == 0:
    print("No observed noise values are available for scaling.")

else:
    minimum = values.min()
    maximum = values.max()

    mean = values.mean()
    standard_deviation = values.std(ddof=0)

    # Min-max scaling
    if maximum == minimum:
        features_df["noise_minmax_scaled"] = features_df[
            scaling_column
        ].apply(lambda value: 0 if pd.notna(value) else float("nan"))
    else:
        features_df["noise_minmax_scaled"] = (
            features_df[scaling_column] - minimum
        ) / (maximum - minimum)

    # Standardization
    if standard_deviation == 0:
        features_df["noise_standardized"] = features_df[
            scaling_column
        ].apply(lambda value: 0 if pd.notna(value) else float("nan"))
    else:
        features_df["noise_standardized"] = (
            features_df[scaling_column] - mean
        ) / standard_deviation

    print("Minimum noise:", minimum)
    print("Maximum noise:", maximum)
    print("Mean noise:", mean)
    print("Standard deviation:", standard_deviation)

    print("\nScaled values:")
    print(features_df[[
        "observation_id",
        "noise_db",
        "noise_minmax_scaled",
        "noise_standardized"
    ]].head())

    print("\nMin-max scaling range:")
    print(
        features_df["noise_minmax_scaled"].min(),
        "to",
        features_df["noise_minmax_scaled"].max()
    )

# PART D — SAVE OUTPUTS

original_path = OUTPUT_FOLDER / "features_original_missingness.csv"
imputed_path = OUTPUT_FOLDER / "features_imputed_demo.csv"

original_missingness.to_csv(original_path, index=False)
imputed_df.to_csv(imputed_path, index=False)

# Save encoding and scaling results separately
features_path = OUTPUT_FOLDER / "features_encoded_scaled.csv"
features_df.to_csv(features_path, index=False)

print("\nOUTPUT FILES SAVED:")
print(original_path)
print(imputed_path)
print(features_path)

print("\nREPRODUCIBILITY NOTES")
print("Median imputation uses the overall observed column median.")
print("If a column has no observed values, it remains missing.")
print("Scaling uses observed noise values only.")
print("Missing noise values remain missing after scaling.")
print("A constant column is assigned zero for observed scaled values.")
print("No original valid observations were deleted.")

print("\nTASK 7 COMPLETED")
