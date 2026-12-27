# Lab 06 — Pandas & Data Manipulation for AI

## Environment

- Python version: 3.14.7
- Pandas version: 3.1.2
- NumPy version: 2.5.5
- Operating system: Windows
- Code editor: Visual Studio Code
- Commands used to run Python: `py`

## Dataset

- Dataset: Palmer Penguins
- Source: [Palmer Penguins Official Documentation](https://allisonhorst.github.io/palmerpenguins/)
- GitHub repository: https://github.com/allisonhorst/palmerpenguins
- License: CC0
- File: `data/penguins.csv`
- Original dataset size: 344 rows and 8 columns.

Each row represents one penguin observation. The dataset contains information about three penguin species: Adelie, Chinstrap, and Gentoo.

The columns include species, island, bill length, bill depth, flipper length, body mass, sex, and year.

## Concepts Practiced

During this lab, I practiced:

- Creating Pandas Series and DataFrames.
- Reading CSV and JSON files.
- Inspecting datasets using `head()`, `tail()`, `shape`, `columns`, `dtypes`, `info()`, and `describe()`.
- Selecting rows and columns using brackets, `loc`, and `iloc`.
- Filtering records using Boolean conditions.
- Transforming columns and converting data types.
- Handling missing values and identifying duplicate records.
- Using `value_counts()` for frequency tables.
- Using `groupby()` and `agg()` for grouped summaries.
- Creating reusable functions and separate Python modules.
- Exporting and reloading CSV files.

## Tasks Completed

### Task 1 — From Python Collections to Pandas

Created a Pandas Series using model names and accuracy values. Also created a DataFrame containing model names, accuracy, and latency.

Practiced accessing values by labels, calculating the mean, and understanding the difference between a Series and a DataFrame.

### Task 2 — Load and Inspect a Real Dataset

Loaded the Palmer Penguins CSV dataset using `pd.read_csv()`.

Inspected the first and last records, dataset shape, columns, data types, missing values, and descriptive statistics.

Also created a small JSON example and loaded it using `pd.read_json()`.

### Task 3 — Selecting Rows and Columns

Practiced selecting individual columns and multiple columns.

Used `.iloc` for position-based selection and `.loc` for label-based selection.

Also practiced resetting the index after filtering records.

### Task 4 — Filtering Real Records

Filtered penguin records using conditions such as species, island, body mass, and flipper length.

Practiced using `&`, `|`, and `.isin()` for multiple filtering conditions.

Created a separate copy of filtered data and added a Boolean column named `heavy_penguin`.

### Task 5 — Data Types and Column Transformations

Created a small DataFrame containing inconsistent species names and text-based numerical values.

Standardized species names and converted text values into numerical values using `pd.to_numeric()`.

Also created new columns for body mass in kilograms, flipper length in centimeters, and bill ratio.

### Task 6 — Basic Data-Quality Inspection

Inspected missing values, exact duplicates, invalid measurements, and category values.

Created a separate intentionally corrupted DataFrame to test whether the program could identify negative measurements, unexpected species, and duplicate records.

### Task 7 — Aggregation and Grouped Summaries

Calculated overall statistics, frequency tables, and grouped summaries.

Used `groupby()`, `agg()`, `value_counts()`, `.size()`, and `.count()` to summarize the penguin dataset.

### Task 8 — Integrated Penguin Data Inspection & Feature Table

Created a small data-processing pipeline using three separate Python files:

- `quality.py`
- `transform.py`
- `main.py`

The pipeline audits the original dataset, prepares numerical features, summarizes penguins by species, and exports two CSV files.

## Data Quality Findings

The original dataset contained 344 records and 8 columns.

### Missing Values

| Column | Missing Values |
|---|---:|
| species | 0 |
| island | 0 |
| bill_length_mm | 2 |
| bill_depth_mm | 2 |
| flipper_length_mm | 2 |
| body_mass_g | 2 |
| sex | 11 |
| year | 0 |

### Other Quality Findings

- Total records: 344
- Exact duplicate rows: 0
- Missing sex values: 11
- Nonpositive measurement rows: 0
- Species categories: Adelie, Gentoo, Chinstrap
- Island categories: Torgersen, Biscoe, Dream

The original dataset contained two records with missing numerical measurements.

The prepared feature table contains 342 records because rows with missing or nonpositive values in any of the four required numerical measurement columns are excluded.

Records with missing sex values are preserved because sex is not a required numerical measurement for this task.

## Task 7 — Overall and Grouped Results

### Overall Statistics

| Measurement | Result |
|---|---:|
| Total penguin records | 344 |
| Average body mass | 4201.75 g |
| Median body mass | 4050 g |
| Minimum flipper length | 172 mm |
| Maximum flipper length | 231 mm |
| Non-missing body mass records | 342 |

### Species Frequency

| Species | Count |
|---|---:|
| Adelie | 152 |
| Gentoo | 124 |
| Chinstrap | 68 |
| **Total** | **344** |

### Island Frequency

| Island | Count |
|---|---:|
| Biscoe | 168 |
| Dream | 124 |
| Torgersen | 52 |
| **Total** | **344** |

### Sex Frequency

| Sex | Count |
|---|---:|
| Male | 168 |
| Female | 165 |
| Missing | 11 |
| **Total** | **344** |

### Mean Body Mass by Species

| Species | Mean Body Mass |
|---|---:|
| Adelie | 3700.66 g |
| Chinstrap | 3733.09 g |
| Gentoo | 5076.02 g |

Gentoo penguins had the highest average body mass in this dataset.

### Difference Between size() and count()

The `.size()` method counts all records in a group, including records with missing measurements.

The `.count()` method counts only non-missing values in the selected column.

For example, Adelie had 152 records, but only 151 had a recorded body mass. This explains why `.size()` and `.count()` can produce different results.

## Testing and Verification

The following tests were performed using the original dataset and separate test data.

| Test | Input or Condition | Expected Result | Actual Result |
|---|---|---|---|
| Original dataset inspection | Supplied CSV | 344 records | 344 records |
| Missing values | Original dataset | Missing values detected | 2 missing in each measurement column and 11 in sex |
| Exact duplicates | Original dataset | Count duplicates | 0 duplicates |
| Invalid measurement | Introduced negative body mass | Detect invalid value | 1 negative value detected |
| Unexpected category | Species set to UnknownSpecies | Identify unexpected species | UnknownSpecies detected |
| Duplicate test | Added an exact duplicate row | Detect duplicate | 1 duplicate detected |
| Feature preparation | Original dataset | 342 valid records | 342 records |
| Export verification | Reload exported CSV files | Expected columns exist | Both checks returned True |

The deliberately corrupted test data was created separately. The supplied CSV file was not modified.

The original dataset remained 344 × 8 after the quality checks.

## Pipeline Design

The Task 8 pipeline separates different responsibilities into three Python files.

### quality.py

This file contains functions for inspecting the original data.

- `summarize_missing_values(df)` counts missing values in each column.
- `count_exact_duplicates(df)` counts exact duplicate rows.
- `count_invalid_measurements(df)` identifies rows containing nonpositive measurements.

These functions inspect the DataFrame without modifying it.

### transform.py

This file prepares the numerical feature table.

- `prepare_feature_table(df)` creates a separate copy and retains records with complete, positive numerical measurements.
- Adds `body_mass_kg` by converting grams into kilograms.
- Adds `bill_ratio` by dividing bill length by bill depth.
- `summarize_by_species(df)` groups records by species and calculates summary statistics.

### main.py

This file coordinates the complete workflow.

- Loads the original CSV file.
- Displays the quality audit.
- Calls the preparation and summary functions.
- Creates the output folder.
- Exports the feature table and species summary.
- Reloads both CSV files to verify their columns.

### Raw vs Prepared Record Counts

| Dataset | Rows | Columns |
|---|---:|---:|
| Original dataset | 344 | 8 |
| Prepared feature table | 342 | 10 |
| Species summary | 3 | 4 |

### Output Files

The pipeline generates:

1. `outputs/penguins_features.csv`
2. `outputs/species_summary.csv`

Both files are exported using `index=False`.

The original CSV remains unchanged.

## Engineering Questions

### 1. Which fields did your program require and why?

The program required four numerical measurements: bill length, bill depth, flipper length, and body mass.

These fields were required because they are used for numerical analysis and feature calculations. Bill length and bill depth are also needed to calculate the bill ratio.

### 2. Why did you preserve records with a missing sex value?

I preserved these records because sex is not required for the numerical feature calculations in this task. Removing them would unnecessarily reduce the available data.

### 3. Why use functions and separate modules instead of one long script?

Functions make code easier to understand and reuse. Separate modules also keep data inspection, transformation, and workflow coordination organized.

### 4. Why must raw and transformed CSVs remain distinguishable?

The raw CSV contains the original data, while the transformed CSV contains filtered records and additional calculated columns. Keeping them separate helps preserve the original information and makes the workflow reproducible.

### 5. What could go wrong if future code assumes the table contains no missing values at all?

Future code may produce incorrect calculations, errors, or unreliable results if it does not handle missing values properly. Missing measurements should be checked before numerical operations.

### 6. If this data were used to train an ML model in Week 10, which column might be the label, and which columns might be features?

The `species` column could be used as the label because it represents the category the model would predict.

Numerical columns such as bill length, bill depth, flipper length, and body mass could be used as features. Other fields such as island, sex, and year could also be considered depending on the experiment.

## Challenges and Debugging

During this lab, I worked with installing Pandas and checking the Python environment.

I also practiced finding the correct dataset path, handling missing values, using Boolean filters, and understanding the difference between `.loc` and `.iloc`.

One important challenge was understanding why the prepared feature table contained fewer records than the original dataset. I learned that rows with missing required measurements must be excluded for this particular numerical feature table.

## What I Learned

I learned how to use Pandas to read, inspect, filter, transform, and summarize real datasets.

I also learned how to identify missing values, duplicate records, and invalid measurements before using data for further analysis.

The most important learning outcome was understanding how to preserve original data while creating a separate prepared dataset.

## AI Engineering Relevance

Pandas is useful in AI engineering because machine-learning projects require organized and reliable data.

Data inspection helps identify problems before model development. Transformations create useful numerical features, while grouped summaries help understand the dataset.

A reproducible data pipeline also makes it easier to prepare consistent inputs for future machine-learning applications.

## AI Usage Log

### Tool Used

ChatGPT.

### What I Asked

I used AI assistance to understand Pandas concepts, get guidance on completing the lab tasks, interpret errors, and understand the integrated data-processing pipeline.

### What I Used

I used explanations and code guidance for Series, DataFrames, filtering, transformations, data-quality inspection, grouped summaries, and the Task 8 pipeline.

### What I Verified or Changed Myself

I created and ran the Python files in VS Code, checked the terminal outputs, verified the dataset shape and missing values, tested deliberately corrupted data, and confirmed that the two output CSV files were generated successfully.

## How to Run the Project

Run the commands from the repository root:

```powershell
py labs/week06/task01_series_dataframes.py
py labs/week06/task02_read_inspect.py
py labs/week06/task03_select_index.py
py labs/week06/task04_filter.py
py labs/week06/task05_transform.py
py labs/week06/task06_data_quality.py
py labs/week06/task07_grouped_summary.py
py labs/week06/task08_penguin_pipeline/main.py
```

## Conclusion

This lab helped me understand that data inspection and preparation are important steps before building an AI model.

I practiced using Pandas to work with real data, identify quality issues, create numerical features, generate grouped summaries, and export reusable datasets.

The main lesson is that an AI engineer should understand and prepare the data before trying to build a model.