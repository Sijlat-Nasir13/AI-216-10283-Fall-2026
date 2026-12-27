
from pathlib import Path
import pandas as pd

print("TASK 3: SELECTING ROWS AND COLUMNS")
print("-----------------------------------")

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)


# Part A: Column Selection

print("\nPART A: COLUMN SELECTION")

species_series = penguins["species"]

print("\n1. Species as a Series:")
print(species_series.head())

print("Shape:", species_series.shape)
print("Type:", type(species_series))

selected_columns = penguins[["species", "island", "body_mass_g"]]

print("\n2. Multiple Columns as a DataFrame:")
print(selected_columns.head())

print("Shape:", selected_columns.shape)
print("Type:", type(selected_columns))


# Part B: iloc Versus loc

print("\nPART B: ILOC VERSUS LOC")

print("\n1. First Five Rows Using iloc:")
print(penguins.iloc[:5])

print("\n2. First Three Rows and First Two Columns:")
print(penguins.iloc[:3, :2])

print("\n3. Gentoo Penguins Using loc:")

gentoo_penguins = penguins.loc[
    penguins["species"] == "Gentoo",
    ["species", "island", "body_mass_g"]
]

print(gentoo_penguins.head())

print("\n4. Index Labels of Filtered Data:")
print(gentoo_penguins.index[:10])

print("\nAre the index labels automatically 0, 1, 2...?")

expected_index = list(range(len(gentoo_penguins)))
print(gentoo_penguins.index.equals(pd.RangeIndex(len(gentoo_penguins))))


print("\n5. First Record Using Position:")
print(gentoo_penguins.iloc[0])

first_index_label = gentoo_penguins.index[0]

print("\nFirst Record Using Actual Index Label:")
print(gentoo_penguins.loc[first_index_label])


print("\n6. Reset Index Copy:")

reset_gentoo = gentoo_penguins.reset_index(drop=True)

print(reset_gentoo.head())

print("\nOriginal Filtered Index:")
print(gentoo_penguins.index[:5])

print("\nReset Index:")
print(reset_gentoo.index[:5])


# README Questions

print("\nREADME QUESTIONS")
print("----------------")
print("1. loc uses index labels, while iloc uses row positions.")
print("2. Filtering keeps the original index labels.")
print("3. An index is a label for identifying rows, not always a row number.")
