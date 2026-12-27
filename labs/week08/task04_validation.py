
from pathlib import Path
import pandas as pd

print("TASK 4 — CATEGORIES, TYPES AND DOMAIN VALIDATION")

BASE_FOLDER = Path(__file__).resolve().parent
DATA_PATH = BASE_FOLDER / "data" / "study_space_observations.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs"

# Load all columns as text to preserve original values
df = pd.read_csv(
    DATA_PATH,
    dtype="string"
)

# Preserve original source row numbers (header is row 1)
df.insert(0, "source_row", range(2, len(df) + 2))

# --------------------------------------------------
# STEP 1 — DUPLICATE HANDLING FROM TASK 3
# --------------------------------------------------

print("\n1. DUPLICATE HANDLING")

source_columns = [
    column for column in df.columns
    if column != "source_row"
]

distinct_rows = df.drop_duplicates(
    subset=source_columns,
    keep="first"
).copy()

unique_observations = distinct_rows.drop_duplicates(
    subset=["observation_id"],
    keep="first"
).copy()

print("Original rows:", len(df))
print("After exact duplicate removal:", len(distinct_rows))
print("After conflicting ID handling:", len(unique_observations))

# --------------------------------------------------
# STEP 2 — CATEGORY NORMALIZATION
# --------------------------------------------------

print("\n2. CATEGORY NORMALIZATION")

print("Categories before normalization:")
print(unique_observations["space_type"].value_counts(dropna=False))

valid_data = unique_observations.copy()

valid_data["space_type"] = (
    valid_data["space_type"].str.strip().str.lower()
)

approved_aliases = {
    "quiet": "quiet",
    "quiet zone": "quiet",
    "group": "group",
    "group study": "group",
    "computer": "computer",
    "computer lab": "computer"
}

original_categories = valid_data["space_type"].copy()

valid_data["space_type"] = valid_data["space_type"].map(
    approved_aliases
)

changed_categories = (
    original_categories != valid_data["space_type"]
) & valid_data["space_type"].notna()

print("\nCategories after normalization:")
print(valid_data["space_type"].value_counts(dropna=False))

print("\nRows affected by category normalization:")
print(changed_categories.sum())

unknown_categories = valid_data[
    valid_data["space_type"].isna()
]

print("\nUnrecognized or missing categories:")
print(unknown_categories[["source_row", "observation_id"]])

# --------------------------------------------------
# STEP 3 — NUMERIC CONVERSION
# --------------------------------------------------

print("\n3. NUMERIC CONVERSION")

numeric_columns = [
    "hour",
    "occupied_seats",
    "seat_capacity",
    "noise_db",
    "temperature_c"
]

original_numeric = {}

for column in numeric_columns:
    original_numeric[column] = valid_data[column].copy()

    valid_data[column] = pd.to_numeric(
        valid_data[column],
        errors="coerce"
    )

print(valid_data[numeric_columns].dtypes)

# --------------------------------------------------
# STEP 4 — VALIDATION RULES
# --------------------------------------------------

print("\n4. VALIDATION RULES")

reasons = pd.Series(
    "",
    index=valid_data.index,
    dtype="string"
)


def add_reason(mask, reason):
    global reasons
    reasons.loc[mask] = reasons.loc[mask].apply(
        lambda current: (
            current + "; " + reason if current else reason
        )
    )


# Required text fields
required_text = [
    "observation_id",
    "space_id"
]

for column in required_text:
    missing_text = (
        valid_data[column].isna() |
        valid_data[column].str.strip().eq("")
    )
    add_reason(missing_text, "missing_" + column)

# Category validation
add_reason(
    valid_data["space_type"].isna(),
    "unrecognized_or_missing_space_type"
)

# Date validation
date_values = pd.to_datetime(
    valid_data["observed_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

add_reason(
    date_values.isna(),
    "invalid_or_missing_observed_date"
)

# Required numeric fields
required_numeric = [
    "hour",
    "occupied_seats",
    "seat_capacity"
]

for column in required_numeric:
    original = original_numeric[column]
    converted = valid_data[column]

    add_reason(
        original.isna(),
        "missing_" + column
    )

    add_reason(
        original.notna() & converted.isna(),
        "invalid_numeric_" + column
    )

# Optional numeric fields
optional_numeric = [
    "noise_db",
    "temperature_c"
]

for column in optional_numeric:
    original = original_numeric[column]
    converted = valid_data[column]

    add_reason(
        original.notna() & converted.isna(),
        "invalid_numeric_" + column
    )

# Whole-number checks
integer_columns = [
    "hour",
    "occupied_seats",
    "seat_capacity"
]

for column in integer_columns:
    non_integer = (
        valid_data[column].notna() &
        (valid_data[column] % 1 != 0)
    )
    add_reason(non_integer, "not_whole_number_" + column)

# Hour range: 0 to 23
add_reason(
    valid_data["hour"].notna() &
    ~valid_data["hour"].between(0, 23),
    "hour_out_of_range"
)

# Seat capacity must be positive
add_reason(
    valid_data["seat_capacity"].notna() &
    (valid_data["seat_capacity"] <= 0),
    "seat_capacity_not_positive"
)

# Occupied seats must be between zero and capacity
add_reason(
    valid_data["occupied_seats"].notna() &
    (valid_data["occupied_seats"] < 0),
    "occupied_seats_negative"
)

add_reason(
    valid_data["occupied_seats"].notna() &
    valid_data["seat_capacity"].notna() &
    (valid_data["occupied_seats"] > valid_data["seat_capacity"]),
    "occupied_seats_exceeds_capacity"
)

# Optional noise range: 20 to 100
add_reason(
    valid_data["noise_db"].notna() &
    ~valid_data["noise_db"].between(20, 100),
    "noise_db_out_of_range"
)

# Optional temperature range: 15 to 40
add_reason(
    valid_data["temperature_c"].notna() &
    ~valid_data["temperature_c"].between(15, 40),
    "temperature_c_out_of_range"
)

# --------------------------------------------------
# STEP 5 — VALID AND REJECTED TABLES
# --------------------------------------------------

print("\n5. VALID AND REJECTED OBSERVATIONS")

rejected_mask = reasons.ne("")

rejected = valid_data.loc[
    rejected_mask,
    ["source_row", "observation_id"]
].copy()

rejected["reason"] = reasons.loc[rejected_mask]

valid = valid_data.loc[~rejected_mask].copy()

print("Unique observations:", len(valid_data))
print("Invalid unique observations:", len(rejected))
print("Valid unique observations:", len(valid))

print("\nREJECTED OBSERVATIONS")
print(rejected.to_string(index=False))

print("\nVALID OBSERVATIONS")
print(valid.head())

# --------------------------------------------------
# STEP 6 — CHECK UNUSUAL BUT ALLOWABLE VALUES
# --------------------------------------------------

print("\n6. HIGH BUT ALLOWABLE VALUES")

print("OBS-022:")
print(
    valid_data.loc[
        valid_data["observation_id"] == "OBS-022",
        ["observation_id", "noise_db"]
    ]
)

print("\nOBS-027:")
print(
    valid_data.loc[
        valid_data["observation_id"] == "OBS-027",
        ["observation_id", "temperature_c"]
    ]
)

# --------------------------------------------------
# STEP 7 — SAVE OUTPUTS
# --------------------------------------------------

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

valid.to_csv(
    OUTPUT_FOLDER / "valid_observations.csv",
    index=False
)

rejected.to_csv(
    OUTPUT_FOLDER / "rejected_observations.csv",
    index=False
)

print("\nOUTPUT FILES SAVED")
print("valid_observations.csv")
print("rejected_observations.csv")

# --------------------------------------------------
# STEP 8 — BOUNDARY TESTING
# --------------------------------------------------

print("\n7. BOUNDARY TESTING")


def check_boundary(occupied, capacity, noise, category="quiet"):
    category_valid = category in approved_aliases.values()

    occupancy_valid = (
        occupied is not None and
        capacity is not None and
        capacity > 0 and
        0 <= occupied <= capacity
    )

    noise_valid = (
        noise is None or
        20 <= noise <= 100
    )

    return category_valid and occupancy_valid and noise_valid


boundary_tests = [
    ("Zero occupied seats", 0, 20, 35, "quiet", True),
    ("Full capacity", 20, 20, 35, "quiet", True),
    ("Negative occupied seats", -2, 20, 35, "quiet", False),
    ("Above capacity", 25, 20, 35, "quiet", False),
    ("Missing optional noise", 8, 20, None, "quiet", True),
    ("Noise below 20", 8, 20, 10, "quiet", False),
    ("Unknown category", 8, 20, 35, "event", False)
]

for name, occupied, capacity, noise, category, expected in boundary_tests:
    result = check_boundary(
        occupied,
        capacity,
        noise,
        category
    )

    print(
        name,
        "| Expected:", expected,
        "| Actual:", result,
        "| PASS" if result == expected else "| FAIL"
    )

print("\nTASK 4 COMPLETED")
