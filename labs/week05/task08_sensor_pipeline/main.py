
import numpy as np

from sensor_utils import (
    clean_sensor_rows,
    summarize_features,
    minmax_scale,
    flag_for_review
)


raw_sensor_data = np.array([
    [21.0, 42.0, 0.30],
    [24.0, 51.0, 0.55],
    [-10.0, 40.0, 0.45],
    [26.0, 68.0, 0.80],
    [32.0, 110.0, 0.95],
    [28.0, 59.0, 0.72],
    [23.0, 48.0, -0.20],
    [30.0, 74.0, 1.00]
], dtype=float)


print("SENSOR FEATURE PREPARATION PIPELINE")
print("-----------------------------------")

cleaned_data = clean_sensor_rows(raw_sensor_data)

print("\nPart A: Data Cleaning")
print("Raw Sensor Data:")
print(raw_sensor_data)

print("Input Shape:", raw_sensor_data.shape)
print("Cleaned Data Shape:", cleaned_data.shape)

print("\nCleaned Sensor Data:")
print(cleaned_data)


print("\nPart B: Feature Summary")

summary = summarize_features(cleaned_data)

print("Feature Means:", summary["mean"])
print("Feature Minimums:", summary["minimum"])
print("Feature Maximums:", summary["maximum"])


print("\nPart C: Feature Scaling")

scaled_data = minmax_scale(cleaned_data)

print("Scaled Sensor Data:")
print(scaled_data)

print("Scaled Data Shape:", scaled_data.shape)
print("All Scaled Values Are Finite:",
      np.all(np.isfinite(scaled_data)))


print("\nPart D: Review Flags")

review_flags = flag_for_review(cleaned_data)

print("Review Flags:", review_flags)
print("Number of Rows Flagged:", np.sum(review_flags))


print("\nFINAL PIPELINE SUMMARY")
print("----------------------")

total_readings = raw_sensor_data.shape[0]
valid_readings = cleaned_data.shape[0]
invalid_readings = total_readings - valid_readings
flagged_readings = np.sum(review_flags)

print("Total Readings:", total_readings)
print("Valid Readings:", valid_readings)
print("Invalid Readings:", invalid_readings)
print("Rows Flagged for Review:", flagged_readings)

print("Mean Temperature:", summary["mean"][0])
print("Mean Humidity:", summary["mean"][1])
print("Mean Vibration:", summary["mean"][2])

print("\nPipeline Completed Successfully.")
