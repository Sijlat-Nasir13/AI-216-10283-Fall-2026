
import pandas as pd

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]


def summarize_missing_values(df):
    return df.isna().sum()


def count_exact_duplicates(df):
    return df.duplicated().sum()


def count_invalid_measurements(df):
    invalid_rows = (df[MEASUREMENT_COLUMNS] <= 0).any(axis=1)
    return invalid_rows.sum()
