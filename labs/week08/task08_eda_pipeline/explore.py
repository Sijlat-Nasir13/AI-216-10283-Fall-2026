
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


def calculate_statistics(df):
    columns = [
        "occupied_seats",
        "occupancy_ratio",
        "noise_db",
        "temperature_c"
    ]

    statistics = []

    for column in columns:
        values = df[column].dropna()

        q1 = values.quantile(0.25)
        median = values.median()
        q3 = values.quantile(0.75)

        statistics.append({
            "feature": column,
            "observed_values": values.count(),
            "mean": values.mean(),
            "median": median,
            "minimum": values.min(),
            "maximum": values.max(),
            "standard_deviation": values.std(),
            "25th_percentile": q1,
            "50th_percentile": median,
            "75th_percentile": q3,
            "IQR": q3 - q1
        })

    return pd.DataFrame(statistics)


def calculate_grouped_summary(df):
    summary = (
        df.groupby("space_type", sort=True)
        .agg(
            observations=("observation_id", "size"),
            mean_occupancy_ratio=("occupancy_ratio", "mean"),
            median_occupancy_ratio=("occupancy_ratio", "median"),
            median_noise_db=("noise_db", "median"),
            mean_temperature_c=("temperature_c", "mean")
        )
        .reset_index()
    )

    return summary


def detect_noise_outliers(df):
    noise = df["noise_db"].dropna()

    q1 = noise.quantile(0.25)
    q3 = noise.quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outliers = df[
        (df["noise_db"] < lower_limit)
        | (df["noise_db"] > upper_limit)
    ].copy()

    limits = {
        "noise_q1": float(q1),
        "noise_q3": float(q3),
        "noise_iqr": float(iqr),
        "noise_lower_limit": float(lower_limit),
        "noise_upper_limit": float(upper_limit)
    }

    return outliers, limits


def create_plots(df, output_folder):
    plot_folder = Path(output_folder) / "plots"
    plot_folder.mkdir(parents=True, exist_ok=True)

    # PLOT 1 — OCCUPANCY HISTOGRAM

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
    fig.savefig(plot_folder / "occupancy_ratio_histogram.png")
    plt.close(fig)

    # PLOT 2 — NOISE BOXPLOT

    space_types = sorted(df["space_type"].dropna().unique())

    noise_data = [
        df.loc[
            df["space_type"] == category,
            "noise_db"
        ].dropna()
        for category in space_types
    ]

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
    fig.savefig(plot_folder / "noise_by_space_type_boxplot.png")
    plt.close(fig)

    # PLOT 3 — TEMPERATURE VS OCCUPANCY

    scatter_data = df.dropna(
        subset=["temperature_c", "occupancy_ratio"]
    )

    fig, ax = plt.subplots(figsize=(8, 5))

    for category in space_types:
        group = scatter_data[
            scatter_data["space_type"] == category
        ]

        ax.scatter(
            group["temperature_c"],
            group["occupancy_ratio"],
            label=category,
            alpha=0.7
        )

    ax.set_title("Temperature vs Study Space Occupancy")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Occupancy Ratio (0 to 1)")
    ax.legend(title="Space Type")
    ax.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(
        plot_folder / "temperature_vs_occupancy_scatter.png"
    )
    plt.close(fig)

    return {
        "scatter_observations": int(len(scatter_data)),
        "scatter_missing_temperature": int(
            df["temperature_c"].isna().sum()
        ),
        "noise_observations_by_category": {
            category: int(values.count())
            for category, values in zip(space_types, noise_data)
        }
    }


def run_exploration(df, output_folder):
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)

    statistics = calculate_statistics(df)
    grouped_summary = calculate_grouped_summary(df)

    outliers, outlier_limits = detect_noise_outliers(df)

    plot_information = create_plots(df, output_folder)

    statistics.to_csv(
        output_folder / "overall_statistics.csv",
        index=False
    )

    grouped_summary.to_csv(
        output_folder / "summary_by_space_type.csv",
        index=False
    )

    outliers.to_csv(
        output_folder / "potential_noise_outliers.csv",
        index=False
    )

    print("\nOVERALL STATISTICS")
    print(statistics.round(2).to_string(index=False))

    print("\nSUMMARY BY SPACE TYPE")
    print(grouped_summary.round(2).to_string(index=False))

    print("\nPOSSIBLE NOISE OUTLIERS")
    if outliers.empty:
        print("No possible outliers found.")
    else:
        print(
            outliers[
                ["observation_id", "space_type", "noise_db"]
            ].to_string(index=False)
        )

    print("\nPLOT INFORMATION")
    print(plot_information)

    return {
        "outlier_count": int(len(outliers)),
        "outlier_limits": outlier_limits,
        "plot_information": plot_information
    }
