
from pathlib import Path
import pandas as pd

print("TASK 3 — DUPLICATES AND CONFLICTING IDENTIFIERS")

BASE_FOLDER = Path(__file__).resolve().parent
DATA_PATH = BASE_FOLDER / "data" / "study_space_observations.csv"
OUTPUT_FOLDER = BASE_FOLDER / "outputs"

df = pd.read_csv(
    DATA_PATH,
    dtype={
        "observation_id": "string",
        "space_id": "string"
    }
)

# Preserve original source row numbers
df.insert(0, "source_row", range(2, len(df) + 2))

print("\nPART A — EXACT DUPLICATE RECORDS")

exact_duplicate_mask = df.drop(columns=["source_row"]).duplicated()

exact_duplicates = df.loc[exact_duplicate_mask].copy()

print("Original rows:", len(df))
print("Exact duplicate rows:", len(exact_duplicates))

print("\nExact duplicate observation IDs:")
print(exact_duplicates["observation_id"].tolist())

# Remove exact duplicates and keep the first occurrence
distinct_rows = df.drop_duplicates(
    subset=df.columns.drop("source_row").tolist(),
    keep="first"
).copy()

print("\nRows after exact-row deduplication:", len(distinct_rows))

print("\nPART B — CONFLICTING OBSERVATION IDs")

repeated_id_mask = distinct_rows.duplicated(
    subset=["observation_id"],
    keep="first"
)

conflicting_rows = distinct_rows.loc[repeated_id_mask].copy()

print("Repeated observation ID rows:", len(conflicting_rows))

for observation_id in conflicting_rows["observation_id"].drop_duplicates():
    print("\nConflicting ID:", observation_id)

    matching_rows = distinct_rows[
        distinct_rows["observation_id"] == observation_id
    ]

    print(matching_rows.to_string(index=False))

# Create an audit of excluded records
exact_audit = exact_duplicates.copy()
exact_audit["exclusion_reason"] = "exact_duplicate"

conflict_audit = conflicting_rows.copy()
conflict_audit["exclusion_reason"] = "conflicting_observation_id"

audit = pd.concat(
    [exact_audit, conflict_audit],
    ignore_index=True
)

audit = audit.sort_values(
    by="source_row"
).reset_index(drop=True)

# Keep the first occurrence of each observation ID
cleaned = distinct_rows.drop_duplicates(
    subset=["observation_id"],
    keep="first"
).copy()

print("\nRows after resolving conflicting IDs:", len(cleaned))

print("\nDUPLICATE AUDIT")
print(
    audit[["source_row", "observation_id", "exclusion_reason"]]
)

# Part C — Repeated space IDs

print("\nPART C — REPEATED SPACE IDs")

space_counts = cleaned["space_id"].value_counts()

repeated_spaces = space_counts[space_counts > 1]

print("Spaces with multiple observations:")
print(repeated_spaces)

if not repeated_spaces.empty:
    selected_space = repeated_spaces.index[0]

    print("\nExample space:", selected_space)

    print(
        cleaned[cleaned["space_id"] == selected_space]
        [["source_row", "observation_id", "space_id",
          "observed_date", "hour"]]
        .to_string(index=False)
    )

# Save audit output
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

audit_path = OUTPUT_FOLDER / "duplicate_audit.csv"
audit.to_csv(audit_path, index=False)

print("\nREQUIRED CHECKS")
print("Original dataset:", len(df))
print("After exact deduplication:", len(distinct_rows))
print("After resolving conflicting IDs:", len(cleaned))

print("\nAUDIT SAVED:", audit_path)
print("TASK 3 COMPLETED")
