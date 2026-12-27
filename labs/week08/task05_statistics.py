
from pathlib import Path
import pandas as pd

print("TASK 5 — DESCRIPTIVE STATISTICS AND OUTLIER AWARENESS")

BASE_FOLDER = Path(__file__).resolve().parent
DATA_PATH = BASE_FOLDER / "outputs" / "valid_observations.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs"

df = pd.read_csv(DATA_PATH)

# PART A — CREATE OCCUPANCY RATIO

print("\nPART A — OCCUPANCY RATIO")

df["occupancy_ratio"] = (
    df["occupied_seats"] / df["seat_capacity"]
)

print(df[[
    "observation_id",
    "occupied_seats",
    "seat_capacity",
    "occupancy_ratio"
]].head())

print("Minimum occupancy ratio:", df["occupancy_ratio"].min())
print("Maximum occupancy ratio:", df["occupancy_ratio"].max())

# PART B — DESCRIPTIVE STATISTICS

print("\nPART B — DESCRIPTIVE STATISTICS")

numerical_columns = [
    "occupied_seats",
    "occupancy_ratio",
    "noise_db",
    "temperature_c"
]

print("\nBasic describe() summary:")
print(df[numerical_columns].describe())

statistics = []

for column in numerical_columns:
    values = df[column].dropna()

    q1 = values.quantile(0.25)
    median = values.quantile(0.50)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    statistics.append({
        "feature": column,
        "observed_values": values.count(),
        "mean": values.mean(),
        "median": median,
        "minimum": values.min(),
        "maximum": values.max(),
        "standard_deviation": values.std(),
        "25th_percentile": q1,
        "50th_percentile": median,
        "75th_percentile": q3,
        "IQR": iqr
    })

statistics_table = pd.DataFrame(statistics)

print("\nDetailed numerical statistics:")
print(statistics_table.round(2).to_string(index=False))

print("\nWHY THE MEDIAN CAN BE MORE INFORMATIVE")
print(
    "The median is less affected by unusually high or low values. "
    "For example, a high noise reading can increase the mean, "
    "while the median better represents the middle observation."
)

# PART C — GROUPED SUMMARY

print("\nPART C — GROUPED SUMMARY BY SPACE TYPE")

grouped_summary = (
    df.groupby("space_type", sort=True)
    .agg(
        observations=("observation_id", "size"),
        mean_occupancy_ratio=("occupancy_ratio", "mean"),
        median_occupancy_ratio=("occupancy_ratio", "median"),
        median_noise_db=("noise_db", "median"),
        mean_temperature_c=("temperature_c", "mean")
    )
    .reset_index()
)

print(grouped_summary.round(2).to_string(index=False))

print("\nNOTE ABOUT SIZE AND COUNT")
print("size counts all rows in each group.")
print("count counts only non-missing values in a column.")

# PART D — IQR OUTLIER DETECTION

print("\nPART D — POSSIBLE OUTLIERS IN NOISE")

noise_values = df["noise_db"].dropna()

q1 = noise_values.quantile(0.25)
q3 = noise_values.quantile(0.75)
iqr = q3 - q1

lower_limit = q1 - (1.5 * iqr)
upper_limit = q3 + (1.5 * iqr)

print("Noise Q1:", q1)
print("Noise Q3:", q3)
print("Noise IQR:", iqr)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)

possible_outliers = df[
    (df["noise_db"] < lower_limit) |
    (df["noise_db"] > upper_limit)
]

print("\nFlagged observation IDs:")
if possible_outliers.empty:
    print("No possible outliers found.")
else:
    print(
        possible_outliers[
            ["observation_id", "space_type", "noise_db"]
        ].to_string(index=False)
    )

print("\nOUTLIER EXPLANATION")
print(
    "An IQR flag only identifies a value that is far from the "
    "middle 50 percent of the data. It does not prove that the "
    "value is incorrect. Unusual readings may be real observations."
)
print("No valid observations were deleted.")

# SAVE DERIVED DATA

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_FOLDER / "statistics_observations.csv"
df.to_csv(output_path, index=False)

print("\nDerived dataset saved to:", output_path)
print("TASK 5 COMPLETED")
