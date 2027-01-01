# Lab 10 — Dataset Notes

## 1. Dataset Overview

- **Dataset:** Equipment Inspection Records
- **Total rows:** 240
- **Total columns:** 8
- **Target column:** `needs_inspection`

This dataset contains equipment information such as site, machine type, temperature, vibration, runtime hours, and days since service.

The target column tells whether equipment needs inspection:
- `0` = No inspection needed
- `1` = Inspection needed

## 2. Numeric and Categorical Columns

### Numeric Columns
- `temperature_c`
- `vibration_mm_s`
- `runtime_hours`
- `days_since_service`

### Categorical Columns
- `site`
- `machine_type`

`record_id` is an identifier, so it is not used as a model feature.

## 3. Missing Values

| Column | Missing Values |
|---|---:|
| site | 4 |
| machine_type | 5 |
| temperature_c | 12 |
| vibration_mm_s | 10 |
| runtime_hours | 0 |
| days_since_service | 8 |
| record_id | 0 |
| needs_inspection | 0 |

There are 39 missing values in total.

## 4. Target Class Distribution

| Target Class | Number of Records |
|---|---:|
| 0 | 159 |
| 1 | 81 |
| Total | 240 |

The dataset contains more records labelled 0 than records labelled 1.

## 5. Answers to Dataset Questions

**Q1. How many rows and columns are present?**

The dataset contains 240 rows and 8 columns.

**Q2. Which column represents the target?**

The target column is `needs_inspection`.

**Q3. Which columns are numeric and which are categorical?**

Numeric columns are `temperature_c`, `vibration_mm_s`, `runtime_hours`, and `days_since_service`.

Categorical columns are `site` and `machine_type`.

**Q4. Which columns contain missing values?**

The columns containing missing values are `site`, `machine_type`, `temperature_c`, `vibration_mm_s`, and `days_since_service`.

**Q5. How many records belong to each target class?**

There are 159 records in class 0 and 81 records in class 1.

**Q6. Why should `record_id` normally be excluded from the model features?**

`record_id` is only used to identify each record. It does not provide meaningful information about the machine's condition, so it is excluded from the model features.

## 6. Conclusion

The dataset was successfully inspected using Pandas. Its shape, data types, missing values, and target class distribution were identified.

The dataset is ready for the supervised machine-learning workflow. Missing values will be handled using preprocessing techniques during model training.