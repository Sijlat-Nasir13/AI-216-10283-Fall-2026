
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)

print("ORIGINAL DATASET")
print("Shape:", penguins.shape)

# Part A — Overall Summaries

print("\nPART A — OVERALL SUMMARIES")

print("Total penguin records:", len(penguins))

print("Average body mass:", penguins["body_mass_g"].mean())

print("Median body mass:", penguins["body_mass_g"].median())

print("Minimum flipper length:", penguins["flipper_length_mm"].min())

print("Maximum flipper length:", penguins["flipper_length_mm"].max())

print("Non-missing body mass records:", penguins["body_mass_g"].count())


# Part B — Frequency Tables

print("\nPART B — FREQUENCY TABLES")

print("\nPenguins by species:")
print(penguins["species"].value_counts())

print("\nObservations by island:")
print(penguins["island"].value_counts())

print("\nObservations by sex, including missing values:")
print(penguins["sex"].value_counts(dropna=False))


# Part C — Grouped Summaries

print("\nPART C — GROUPED SUMMARIES")

# 1. Summary by species

species_summary = penguins.groupby("species").agg(
    record_count=("species", "size"),
    mean_body_mass_g=("body_mass_g", "mean"),
    mean_flipper_length_mm=("flipper_length_mm", "mean")
).reset_index()

print("\nSummary by species:")
print(species_summary)


# 2. Summary by island

island_summary = penguins.groupby("island").agg(
    observation_count=("island", "size"),
    mean_body_mass_g=("body_mass_g", "mean")
).reset_index()

print("\nSummary by island:")
print(island_summary)


# 3. Summary by species and island

species_island_summary = penguins.groupby(
    ["species", "island"]
).agg(
    record_count=("species", "size"),
    mean_body_mass_g=("body_mass_g", "mean")
).reset_index()

print("\nSummary by species and island:")
print(species_island_summary)


# Sort species report by mean body mass

sorted_species_summary = species_summary.sort_values(
    by="mean_body_mass_g",
    ascending=False
)

print("\nSpecies sorted by mean body mass (descending):")
print(sorted_species_summary)


# Important Distinction — size() and count()

print("\nSIZE AND COUNT COMPARISON")

size_comparison = penguins.groupby("species").size()

count_comparison = penguins.groupby("species")["body_mass_g"].count()

print("\nGroup size (all rows):")
print(size_comparison)

print("\nNon-missing body mass count:")
print(count_comparison)
