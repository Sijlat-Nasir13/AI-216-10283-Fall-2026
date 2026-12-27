
import numpy as np


def clean_sensor_rows(readings):
    readings = np.asarray(readings, dtype=float)

    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("Sensor data must have exactly 3 columns.")

    temperature_valid = (
        (readings[:, 0] >= 0) & (readings[:, 0] <= 50)
    )

    humidity_valid = (
        (readings[:, 1] >= 0) & (readings[:, 1] <= 100)
    )

    vibration_valid = (
        (readings[:, 2] >= 0) & (readings[:, 2] <= 1)
    )

    valid_mask = (
        temperature_valid &
        humidity_valid &
        vibration_valid
    )

    return readings[valid_mask].copy()


def summarize_features(readings):
    readings = np.asarray(readings, dtype=float)

    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("Sensor data must have exactly 3 columns.")

    if readings.shape[0] == 0:
        raise ValueError("Cannot summarize an empty dataset.")

    return {
        "mean": np.mean(readings, axis=0),
        "minimum": np.min(readings, axis=0),
        "maximum": np.max(readings, axis=0)
    }


def minmax_scale(readings):
    readings = np.asarray(readings, dtype=float)

    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("Sensor data must have exactly 3 columns.")

    if readings.shape[0] == 0:
        raise ValueError("Cannot scale an empty dataset.")

    column_min = np.min(readings, axis=0)
    column_max = np.max(readings, axis=0)

    column_span = column_max - column_min

    safe_span = np.where(column_span == 0, 1, column_span)

    scaled_readings = (readings - column_min) / safe_span

    return scaled_readings


def flag_for_review(readings):
    readings = np.asarray(readings, dtype=float)

    if readings.ndim != 2 or readings.shape[1] != 3:
        raise ValueError("Sensor data must have exactly 3 columns.")

    review_flags = (
        (readings[:, 0] > 27) |
        (readings[:, 2] >= 0.70)
    )

    return review_flags
