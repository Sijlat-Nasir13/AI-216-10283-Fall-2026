
from pathlib import Path
import json

from audit import (
    load_source,
    create_missingness_report,
    inspect_categories,
    identify_duplicates,
    create_quality_summary
)

from preprocess import preprocess_data

from explore import run_exploration


BASE_FOLDER = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_FOLDER / "data" / "study_space_observations.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs"


def main():

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    print("WEEK 08 — INTEGRATED EDA PIPELINE")

    # STEP 1 — LOAD SOURCE

    df = load_source(DATA_PATH)

    print("\nSOURCE DATA")
    print("Rows:", len(df))
    print("Columns:", len(df.columns) - 1)

    # STEP 2 — AUDIT SOURCE

    missingness = create_missingness_report(df)
    categories = inspect_categories(df)

    print("\nMISSINGNESS REPORT")
    print(missingness.to_string(index=False))

    print("\nRAW CATEGORY VARIANTS")
    print(categories.to_string(index=False))

    # STEP 3 — IDENTIFY DUPLICATES

    exact_duplicates, conflicting_rows, distinct_rows = (
        identify_duplicates(df)
    )

    print("\nDUPLICATE REPORT")
    print("Exact duplicate rows:", len(exact_duplicates))
    print("Conflicting ID rows:", len(conflicting_rows))

    # STEP 4 — CREATE QUALITY SUMMARY

    quality_report = create_quality_summary(
        df,
        missingness,
        categories,
        exact_duplicates,
        conflicting_rows
    )

    # STEP 5 — PREPROCESS DATA

    valid, excluded = preprocess_data(
        df,
        exact_duplicates,
        conflicting_rows,
        distinct_rows
    )

    print("\nPREPROCESSING RESULTS")
    print("Valid unique observations:", len(valid))
    print("Excluded source rows:", len(excluded))

    # STEP 6 — SAVE VALID AND EXCLUDED DATA

    valid.to_csv(
        OUTPUT_FOLDER / "valid_observations.csv",
        index=False
    )

    excluded.to_csv(
        OUTPUT_FOLDER / "excluded_rows.csv",
        index=False
    )

    # STEP 7 — RUN EXPLORATION

    exploration_results = run_exploration(
        valid,
        OUTPUT_FOLDER
    )

    # STEP 8 — COMPLETE QUALITY REPORT

    quality_report.update({
        "source_rows": int(len(df)),
        "source_columns": int(len(df.columns) - 1),
        "exact_duplicate_rows": int(len(exact_duplicates)),
        "conflicting_id_rows": int(len(conflicting_rows)),
        "invalid_unique_rows": int(
            (excluded["exclusion_type"] == "invalid_observation").sum()
        ),
        "valid_unique_rows": int(len(valid)),
        "excluded_source_rows": int(len(excluded)),
        "missing_noise_valid_before_fill": int(
            valid["noise_db"].isna().sum()
        ),
        "missing_temperature_valid_before_fill": int(
            valid["temperature_c"].isna().sum()
        ),
        "canonical_space_types": sorted(
            valid["space_type"].unique().tolist()
        ),
        "noise_outliers": exploration_results["outlier_count"],
        "outlier_limits": exploration_results["outlier_limits"],
        "plot_information": exploration_results["plot_information"],
        "policy_notes": [
            "Original source CSV is never modified.",
            "First occurrence wins for duplicate observation IDs.",
            "Exact duplicates and conflicting IDs are recorded separately.",
            "Only documented category aliases are normalized.",
            "Invalid observations are excluded with recorded reasons.",
            "Missing optional measurements remain missing.",
            "Occupancy ratio is calculated using occupied seats divided by capacity.",
            "IQR outliers are flagged but never automatically deleted.",
            "All output files are regenerated on every run."
        ]
    })

    # STEP 9 — SAVE QUALITY REPORT

    report_path = OUTPUT_FOLDER / "quality_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(
            quality_report,
            file,
            indent=4,
            allow_nan=False
        )

    # STEP 10 — FINAL SANITY CHECKS

    assert len(df) == 46
    assert len(exact_duplicates) == 1
    assert len(conflicting_rows) == 1
    assert quality_report["invalid_unique_rows"] == 8
    assert len(valid) == 36
    assert len(excluded) == 10

    assert valid["observation_id"].is_unique

    assert (
        valid["occupied_seats"] >= 0
    ).all()

    assert (
        valid["occupied_seats"] <= valid["seat_capacity"]
    ).all()

    assert valid["occupancy_ratio"].between(0, 1).all()

    assert set(valid["space_type"].unique()) == {
        "quiet", "group", "computer"
    }

    assert {"OBS-022", "OBS-027"}.issubset(
    set(valid["observation_id"])
)
    print("\nALL SANITY CHECKS PASSED")

    print("\nOUTPUT FILES")
    print("valid_observations.csv")
    print("excluded_rows.csv")
    print("summary_by_space_type.csv")
    print("quality_report.json")
    print("plots/")

    print("\nPIPELINE COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
