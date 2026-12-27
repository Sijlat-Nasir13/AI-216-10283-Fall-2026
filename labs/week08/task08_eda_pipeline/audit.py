
import pandas as pd


def load_source(data_path):
    df = pd.read_csv(
        data_path,
        dtype={
            "observation_id": "string",
            "space_id": "string",
            "space_type": "string",
            "observed_date": "string"
        }
    )

    # CSV row number, including the header as row 1
    df.insert(0, "source_row", range(2, len(df) + 2))

    return df


def create_missingness_report(df):
    report = pd.DataFrame({
        "column": df.columns,
        "missing_count": df.isna().sum().values,
        "missing_percentage": (
            df.isna().mean().values * 100
        ).round(2)
    })

    return report


def inspect_categories(df):
    return df["space_type"].value_counts(
        dropna=False
    ).rename_axis("raw_category").reset_index(
        name="count"
    )


def identify_duplicates(df):
    source_columns = [
        column for column in df.columns
        if column != "source_row"
    ]

    exact_mask = df.duplicated(
        subset=source_columns,
        keep="first"
    )

    exact_duplicates = df.loc[exact_mask].copy()

    distinct_rows = df.drop_duplicates(
        subset=source_columns,
        keep="first"
    ).copy()

    conflict_mask = distinct_rows.duplicated(
        subset=["observation_id"],
        keep="first"
    )

    conflicting_rows = distinct_rows.loc[
        conflict_mask
    ].copy()

    return exact_duplicates, conflicting_rows, distinct_rows


def create_quality_summary(
    df,
    missingness_report,
    category_report,
    exact_duplicates,
    conflicting_rows
):
    return {
        "source_rows": int(len(df)),
        "source_columns": int(len(df.columns) - 1),
        "exact_duplicate_rows": int(len(exact_duplicates)),
        "conflicting_id_rows": int(len(conflicting_rows)),
        "unique_observation_ids_before_reconciliation": int(
            df["observation_id"].nunique()
        ),
        "raw_category_variants": category_report.to_dict(
            orient="records"
        ),
        "missingness": missingness_report.to_dict(
            orient="records"
        )
    }
