
import pandas as pd

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]


def prepare_feature_table(df):

    prepared_df = df.copy()

    valid_measurements = (
        prepared_df[MEASUREMENT_COLUMNS].notna().all(axis=1) &
        (prepared_df[MEASUREMENT_COLUMNS] > 0).all(axis=1)
    )

    prepared_df = prepared_df.loc[valid_measurements].copy()

    prepared_df["body_mass_kg"] = (
        prepared_df["body_mass_g"] / 1000
    )

    prepared_df["bill_ratio"] = (
        prepared_df["bill_length_mm"] /
        prepared_df["bill_depth_mm"]
    )

    return prepared_df


def summarize_by_species(df):

    species_summary = df.groupby("species").agg(
        penguin_count=("species", "size"),
        mean_body_mass_kg=("body_mass_kg", "mean"),
        mean_flipper_length_mm=("flipper_length_mm", "mean")
    ).reset_index()

    species_summary = species_summary.sort_values(
        by="species"
    )

    return species_summary
