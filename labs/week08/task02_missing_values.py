
from pathlib import Path
import pandas as pd

print("TASK 2 — MISSING VALUES AND DEFENSIBLE TREATMENT")

# Part A — Small Teaching Example

example = pd.DataFrame({
    "room": ["Q101", "Q102", "G201", "C301"],
    "noise_db": [38.0, None, 55.0, 90.0],
    "occupied_seats": [8, 10, None, 15]
})

print("\n1. ORIGINAL TABLE")
print(example)
print("Original rows:", len(example))

# Drop rows with missing occupied_seats
occupied_complete = example.dropna(
    subset=["occupied_seats"]
)

print("\n2. TABLE AFTER DROPPING MISSING OCCUPANCY")
print(occupied_complete)
print("Rows remaining:", len(occupied_complete))

# Create a separate copy
noise_filled = example.copy()

# Record which noise values were originally missing
noise_filled["noise_was_missing"] = noise_filled["noise_db"].isna()

# Fill missing noise with the median
noise_median = noise_filled["noise_db"].median()

noise_filled["noise_db"] = noise_filled["noise_db"].fillna(
    noise_median
)

print("\n3. TABLE AFTER MEDIAN IMPUTATION")
print(noise_filled)
print("Rows remaining:", len(noise_filled))
print("Noise median:", noise_median)

# Part B — Provided Dataset

DATA_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "study_space_observations.csv"
)

df = pd.read_csv(
    DATA_PATH,
    dtype={
        "observation_id": "string",
        "space_id": "string"
    }
)

print("\n4. ORIGINAL DATASET")
print("Shape:", df.shape)

measurement_columns = [
    "occupied_seats",
    "noise_db",
    "temperature_c"
]

print("\n5. MISSING VALUE COUNTS")
print(df[measurement_columns].isna().sum())

print("\n6. MISSING VALUE PERCENTAGES")
print(
    (df[measurement_columns].isna().mean() * 100).round(2)
)

print("\n7. ROWS WITH MISSING VALUES IN EACH FIELD")
for column in measurement_columns:
    print(
        column,
        ":",
        df[column].isna().sum(),
        "rows"
    )

print("\n8. ROWS WITH MISSING OCCUPANCY")
print(df[df["occupied_seats"].isna()])

print("\n9. ROWS WITH MISSING NOISE")
print(df[df["noise_db"].isna()])

print("\n10. ROWS WITH MISSING TEMPERATURE")
print(df[df["temperature_c"].isna()])

# Part C — Missing Value Policy

print("\n11. MISSING VALUE POLICY")
print("Required fields must be present for valid observations.")
print("Missing occupied_seats makes occupancy calculation impossible.")
print("Missing noise_db and temperature_c can initially remain missing.")
print("Optional measurements will not be filled in the raw dataset.")
print("Later, median imputation may be used after data validation.")
print("Missingness flags will preserve which values were originally absent.")

print("\nTASK 2 COMPLETED")
print("Original dataset was not modified.")
