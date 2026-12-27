
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

print("TASK 6 — EXPLORATORY DATA ANALYSIS WITH VISUALIZATIONS")

BASE_FOLDER = Path(__file__).resolve().parent
DATA_PATH = BASE_FOLDER / "outputs" / "statistics_observations.csv"
PLOT_FOLDER = BASE_FOLDER / "outputs" / "plots"

PLOT_FOLDER.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# PLOT 1 — DISTRIBUTION OF OCCUPANCY

print("\nPLOT 1 — OCCUPANCY DISTRIBUTION")

fig, ax = plt.subplots(figsize=(8, 5))

ax.hist(
    df["occupancy_ratio"].dropna(),
    bins=8,
    edgecolor="black"
)

ax.set_title("Distribution of Study Space Occupancy")
ax.set_xlabel("Occupancy Ratio (0 to 1)")
ax.set_ylabel("Number of Observations")
ax.grid(axis="y", alpha=0.3)

fig.tight_layout()
fig.savefig(PLOT_FOLDER / "occupancy_ratio_histogram.png")
plt.close(fig)

print("Histogram saved.")
print("Occupancy observations:", df["occupancy_ratio"].count())

# PLOT 2 — NOISE BY SPACE TYPE

print("\nPLOT 2 — NOISE BY SPACE TYPE")

space_types = sorted(df["space_type"].dropna().unique())

noise_data = [
    df.loc[df["space_type"] == space_type, "noise_db"].dropna()
    for space_type in space_types
]

for space_type, values in zip(space_types, noise_data):
    print(space_type, "noise observations:", len(values))

fig, ax = plt.subplots(figsize=(8, 5))

ax.boxplot(
    noise_data,
    tick_labels=space_types
)

ax.set_title("Noise Levels by Study Space Type")
ax.set_xlabel("Space Type")
ax.set_ylabel("Noise Level (dB)")
ax.grid(axis="y", alpha=0.3)

fig.tight_layout()
fig.savefig(PLOT_FOLDER / "noise_by_space_type_boxplot.png")
plt.close(fig)

print("Noise boxplot saved.")

# PLOT 3 — TEMPERATURE VS OCCUPANCY

print("\nPLOT 3 — TEMPERATURE AND OCCUPANCY")

scatter_data = df.dropna(
    subset=["temperature_c", "occupancy_ratio"]
)

fig, ax = plt.subplots(figsize=(8, 5))

for space_type in space_types:
    group_data = scatter_data[
        scatter_data["space_type"] == space_type
    ]

    ax.scatter(
        group_data["temperature_c"],
        group_data["occupancy_ratio"],
        label=space_type,
        alpha=0.7
    )

ax.set_title("Temperature vs Study Space Occupancy")
ax.set_xlabel("Temperature (°C)")
ax.set_ylabel("Occupancy Ratio (0 to 1)")
ax.legend(title="Space Type")
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(PLOT_FOLDER / "temperature_vs_occupancy_scatter.png")
plt.close(fig)

print("Scatter plot saved.")
print("Observations included in scatter plot:", len(scatter_data))
print(
    "Observations excluded due to missing temperature:",
    df["temperature_c"].isna().sum()
)

print("\nALL PLOTS SAVED IN:")
print(PLOT_FOLDER)

print("\nTASK 6 COMPLETED")
