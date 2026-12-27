
import pandas as pd


def preprocess_data(
    df,
    exact_duplicates,
    conflicting_rows,
    distinct_rows
):
    # STEP 1 — KEEP FIRST OCCURRENCE OF EACH OBSERVATION ID

    unique_observations = distinct_rows.drop_duplicates(
        subset=["observation_id"],
        keep="first"
    ).copy()

    excluded_parts = []

    # STEP 2 — RECORD EXACT DUPLICATES

    exact_excluded = exact_duplicates.copy()
    exact_excluded["exclusion_type"] = "exact_duplicate"
    exact_excluded["reason"] = "Exact duplicate of an earlier source row"

    excluded_parts.append(exact_excluded)

    # STEP 3 — RECORD CONFLICTING IDS

    conflict_excluded = conflicting_rows.copy()
    conflict_excluded["exclusion_type"] = "conflicting_id"
    conflict_excluded["reason"] = (
        "Observation ID already appeared with different content; "
        "first occurrence retained"
    )

    excluded_parts.append(conflict_excluded)

    # STEP 4 — NORMALIZE CATEGORIES

    valid_data = unique_observations.copy()

    approved_aliases = {
        "quiet": "quiet",
        "quiet zone": "quiet",
        "group": "group",
        "group study": "group",
        "computer": "computer",
        "computer lab": "computer"
    }

    valid_data["space_type"] = (
        valid_data["space_type"]
        .str.strip()
        .str.lower()
        .map(approved_aliases)
    )

    # STEP 5 — CONVERT NUMERIC COLUMNS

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

    # STEP 6 — VALIDATE RECORDS

    reasons = pd.Series(
        "",
        index=valid_data.index,
        dtype="string"
    )

    def add_reason(mask, reason):
        reasons.loc[mask] = reasons.loc[mask].apply(
            lambda current:
                current + "; " + reason if current else reason
        )

    # Required text fields

    for column in ["observation_id", "space_id"]:
        missing = (
            valid_data[column].isna()
            | valid_data[column].str.strip().eq("")
        )

        add_reason(missing, "missing_" + column)

    # Category validation

    add_reason(
        valid_data["space_type"].isna(),
        "unrecognized_or_missing_space_type"
    )

    # Date validation

    dates = pd.to_datetime(
        valid_data["observed_date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    add_reason(
        dates.isna(),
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

    optional_numeric = ["noise_db", "temperature_c"]

    for column in optional_numeric:
        original = original_numeric[column]
        converted = valid_data[column]

        add_reason(
            original.notna() & converted.isna(),
            "invalid_numeric_" + column
        )

    # Whole-number validation

    for column in [
        "hour",
        "occupied_seats",
        "seat_capacity"
    ]:
        non_integer = (
            valid_data[column].notna()
            & (valid_data[column] % 1 != 0)
        )

        add_reason(
            non_integer,
            "not_whole_number_" + column
        )

    # Domain validation

    add_reason(
        valid_data["hour"].notna()
        & ~valid_data["hour"].between(0, 23),
        "hour_out_of_range"
    )

    add_reason(
        valid_data["seat_capacity"].notna()
        & (valid_data["seat_capacity"] <= 0),
        "seat_capacity_not_positive"
    )

    add_reason(
        valid_data["occupied_seats"].notna()
        & (valid_data["occupied_seats"] < 0),
        "occupied_seats_negative"
    )

    add_reason(
        valid_data["occupied_seats"].notna()
        & valid_data["seat_capacity"].notna()
        & (
            valid_data["occupied_seats"]
            > valid_data["seat_capacity"]
        ),
        "occupied_seats_exceeds_capacity"
    )

    add_reason(
        valid_data["noise_db"].notna()
        & ~valid_data["noise_db"].between(20, 100),
        "noise_db_out_of_range"
    )

    add_reason(
        valid_data["temperature_c"].notna()
        & ~valid_data["temperature_c"].between(15, 40),
        "temperature_c_out_of_range"
    )

    # STEP 7 — SEPARATE VALID AND INVALID OBSERVATIONS

    invalid_mask = reasons.ne("")

    invalid_rows = valid_data.loc[invalid_mask].copy()

    invalid_rows["exclusion_type"] = "invalid_observation"
    invalid_rows["reason"] = reasons.loc[invalid_mask]

    excluded_parts.append(invalid_rows)

    valid = valid_data.loc[~invalid_mask].copy()

    # STEP 8 — CREATE DERIVED FEATURES

    valid["occupancy_ratio"] = (
        valid["occupied_seats"] / valid["seat_capacity"]
    )

    valid["noise_was_missing"] = valid["noise_db"].isna()
    valid["temperature_was_missing"] = (
        valid["temperature_c"].isna()
    )

    # STEP 9 — COMBINE ALL EXCLUDED ROWS

    excluded = pd.concat(
        excluded_parts,
        ignore_index=True
    )

    excluded = excluded.sort_values(
        "source_row"
    ).reset_index(drop=True)

    # STEP 10 — RETURN RESULTS

    return valid, excluded
