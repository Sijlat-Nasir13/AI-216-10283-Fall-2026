# Lab 08 — Data Preprocessing & Exploratory Data Analysis

## 1. Environment and Setup

- Language: Python
- Libraries: Pandas, NumPy, Matplotlib
- Editor: Visual Studio Code
- Operating System: Windows
- Python execution command: `py`

To run an individual task:

```powershell
py labs/week08/task01_audit.py
```

To run the integrated pipeline:

```powershell
py labs/week08/task08_eda_pipeline/main.py
```

## 2. Dataset and Provenance

The dataset was supplied as an instructor-provided synthetic teaching dataset.

- Source file: `data/study_space_observations.csv`
- Original observations: 46
- Original columns: 9

The dataset contains study-space observations, including:

- observation_id
- space_id
- space_type
- observed_date
- hour
- occupied_seats
- seat_capacity
- noise_db
- temperature_c

The source CSV was kept unchanged.

## 3. Tasks Completed

- Task 1: Audited the source dataset.
- Task 2: Examined missing values and their importance.
- Task 3: Identified exact duplicates and conflicting IDs.
- Task 4: Validated records and standardized categories.
- Task 5: Calculated occupancy ratios, descriptive statistics, and possible outliers.
- Task 6: Created three exploratory visualizations.
- Task 7: Demonstrated feature encoding and numerical scaling.
- Task 8: Integrated the work into a modular EDA pipeline.

## 4. Initial Data Quality Findings

The source dataset contained:

- 46 rows and 9 original columns.
- 1 missing occupied_seats value.
- 4 missing noise_db values.
- 3 missing temperature_c values.
- 1 exact duplicate row.
- 1 conflicting observation ID.
- Several variations in category spelling and capitalization.
- One unrecognized category: `event`.

## 5. Cleaning and Validation Policy

The following categories were standardized:

| Original category | Standardized category |
|---|---|
| quiet, Quiet, QUIET, Quiet Zone | quiet |
| group, Group, GROUP, Group Study | group |
| computer, Computer, COMPUTER, Computer Lab | computer |

The unknown category `event` was not converted into an approved category.

The first occurrence of a conflicting observation ID was retained.

Records were checked for missing required fields, invalid numeric values, incorrect dates, and values outside the permitted ranges.

## 6. Before/After Reconciliation

| Processing stage | Rows |
|---|---:|
| Original source | 46 |
| After exact duplicate removal | 45 |
| After conflicting ID resolution | 44 |
| Invalid unique observations excluded | 8 |
| Final valid observations | 36 |

A total of 10 source rows were excluded:

- 1 exact duplicate
- 1 conflicting ID row
- 8 invalid unique observations

## 7. Missing Values and Outliers

Missing optional noise and temperature readings were preserved in the valid dataset.

The following missing values remained:

- noise_db: 4
- temperature_c: 3

The occupancy ratio was calculated using:

`occupancy_ratio = occupied_seats / seat_capacity`

OBS-022 had a noise reading of 94 dB. It was flagged as a possible outlier using the IQR method but retained because it was within the allowed validation range.

## 8. Descriptive Statistics and Plots

The final valid dataset contained 36 observations.

| Feature | Mean | Median | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Occupied seats | 10.19 | 9.50 | 3 | 22 |
| Occupancy ratio | 0.57 | 0.58 | 0.15 | 0.94 |
| Noise (dB) | 51.84 | 50.10 | 35.20 | 94 |
| Temperature (°C) | 23.94 | 23.60 | 21 | 37 |

### Grouped Summary

| Space type | Observations | Mean occupancy ratio | Median noise |
|---|---:|---:|---:|
| Computer | 9 | 0.58 | 57.45 |
| Group | 9 | 0.58 | 55.15 |
| Quiet | 18 | 0.55 | 45.75 |

### Visualizations

The following plots were generated:

1. `outputs/plots/occupancy_ratio_histogram.png`
2. `outputs/plots/noise_by_space_type_boxplot.png`
3. `outputs/plots/temperature_vs_occupancy_scatter.png`

### Main Observations

1. Quiet spaces had a lower median noise level than group and computer spaces.
2. Computer and group spaces had a mean occupancy ratio of approximately 0.58.
3. OBS-022 showed an unusually high noise reading compared with the other observations.

These findings describe this synthetic dataset and should not be treated as measurements of a real campus.

## 9. Feature Transformations

Task 7 demonstrated:

- One-hot encoding for categorical space types.
- Min-max scaling.
- Standardization.
- Missingness indicators for optional measurements.
- Median imputation in a separate demonstration table.
- Protection against division by zero for constant columns.

The original missing values were preserved in the separate original-missingness output.

## 10. Tests and Verification

The integrated pipeline included sanity checks for:

- Expected source row count.
- Exact duplicate count.
- Conflicting ID count.
- Valid and excluded observation counts.
- Unique observation IDs.
- Occupancy ratio between 0 and 1.
- Valid occupied-seat and capacity relationships.
- Approved category labels.
- Retention of OBS-022 and OBS-027.

All sanity checks passed.

The integrated pipeline was executed twice. Both runs produced the same logical results and record counts.

## 11. Challenges and Debugging

During development, the final pipeline initially failed because one assertion incorrectly checked whether every valid observation was either OBS-022 or OBS-027.

The assertion was corrected to check whether both observations were present in the valid dataset.

The pipeline then ran successfully, and all sanity checks passed.

## 12. AI Engineering Relevance

This lab demonstrates why data quality is important before machine-learning development.

Auditing, validation, missing-value handling, feature transformation, and reproducibility help make future machine-learning pipelines more reliable and easier to evaluate.

## 13. AI Usage Log

### Tool Used
ChatGPT

### What I Asked
I used AI assistance to understand Python, Pandas, data validation, duplicate handling, statistics, visualization, and modular pipeline development.

### What I Used
I used explanations and debugging guidance to help develop and understand the Week 08 tasks.

### What I Verified or Changed Myself
I ran the Python scripts, checked the outputs, corrected the final assertion, and executed the integrated pipeline twice to verify reproducibility.

---

**Conclusion:** Lab 08 integrated data auditing, preprocessing, validation, descriptive statistics, feature engineering, visualization, and reproducibility into a modular EDA workflow.