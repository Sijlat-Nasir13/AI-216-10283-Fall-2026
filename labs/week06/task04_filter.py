
from pathlib import Path
import pandas as pd

print("TASK 4: FILTERING REAL RECORDS")
print("--------------------------------")

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)


# Part A: Single Conditions

print("\nPART A: SINGLE CONDITIONS")

# 1. Penguins from Biscoe island
biscoe_penguins = penguins[penguins["island"] == "Biscoe"]

print("\n1. Penguins from Biscoe Island:")
print("Number of records:", len(biscoe_penguins))
print(biscoe_penguins.head())


# 2. Penguins with body mass >= 4500
heavy_penguins = penguins[penguins["body_mass_g"] >= 4500]

print("\n2. Penguins with Body Mass >= 4500:")
print("Number of records:", len(heavy_penguins))
print(heavy_penguins.head())


# 3. Adelie penguins
adelie_penguins = penguins[penguins["species"] == "Adelie"]

print("\n3. Adelie Penguins:")
print("Number of records:", len(adelie_penguins))
print(adelie_penguins.head())


# Part B: Compound Conditions

print("\nPART B: COMPOUND CONDITIONS")

# 1. Gentoo penguins with body mass >= 5000
gentoo_heavy = penguins[
    (penguins["species"] == "Gentoo") &
    (penguins["body_mass_g"] >= 5000)
]

print("\n1. Gentoo Penguins with Body Mass >= 5000:")
print("Number of records:", len(gentoo_heavy))
print(gentoo_heavy.head())


# 2. Penguins from Dream or Biscoe island
dream_biscoe = penguins[
    penguins["island"].isin(["Dream", "Biscoe"])
]

print("\n2. Penguins from Dream or Biscoe:")
print("Number of records:", len(dream_biscoe))
print(dream_biscoe.head())


# 3. Flipper length >= 200 and body mass < 4500
long_flipper_light = penguins[
    (penguins["flipper_length_mm"] >= 200) &
    (penguins["body_mass_g"] < 4500)
]

print("\n3. Flipper Length >= 200 and Body Mass < 4500:")
print("Number of records:", len(long_flipper_light))
print(long_flipper_light.head())


# Part C: Safe Subset

print("\nPART C: SAFE SUBSET")

HEAVY_MASS_G = 4500

safe_subset = heavy_penguins.copy()

safe_subset["heavy_penguin"] = (
    safe_subset["body_mass_g"] >= HEAVY_MASS_G
)

print("\nFiltered DataFrame with New Column:")
print(safe_subset[["species", "body_mass_g", "heavy_penguin"]].head())

print("\nDoes Original DataFrame Have heavy_penguin Column?")
print("heavy_penguin" in penguins.columns)

print("\nDoes Safe Subset Have heavy_penguin Column?")
print("heavy_penguin" in safe_subset.columns)


# Thinking Questions

print("\nTHINKING QUESTIONS")
print("-------------------")
print("1. & and | perform row-wise comparisons on Boolean masks.")
print("2. A comparison with a missing value produces False in the")
print("   filtering mask, so that row is not selected.")
