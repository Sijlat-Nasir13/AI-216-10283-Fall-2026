# AI-216 Programming for Artificial Intelligence
## Lab 11 — Model Evaluation and Cross-Validation

### 1. Introduction

The purpose of this lab is to understand how machine learning models are evaluated and how their performance can be compared.

In this lab, an equipment inspection dataset is used to predict whether equipment needs inspection.

The selected tasks cover:

1. Dataset Audit
2. Evaluation Metrics
3. Baseline Model
4. Data Preprocessing
5. Model Evaluation and Cross-Validation

### 2. Dataset Description

The dataset contains equipment information and inspection labels.

**Dataset file:** `Lab11_equipment_inspections.csv`

- Total records: 240
- Total columns: 8
- Target column: `needs_inspection`
- Class 0: No inspection required
- Class 1: Inspection required

**Target distribution:**

| Class | Records | Percentage |
|---|---:|---:|
| 0 | 159 | 66.25% |
| 1 | 81 | 33.75% |

The dataset contains missing values in some numeric and categorical columns.

### 3. Task 1 — Dataset Audit

**File:** `task01_dataset_audit.py`

In this task, the dataset was loaded using Pandas and examined.

The following operations were performed:

- Displayed dataset shape and first five records.
- Checked column names and data types.
- Identified missing values.
- Examined target distribution and percentages.
- Separated numeric and categorical features.
- Separated input features (X) and target (y).

**Missing values:**

| Column | Missing values |
|---|---:|
| site | 4 |
| machine_type | 5 |
| temperature_c | 12 |
| vibration_mm_s | 10 |
| runtime_hours | 0 |
| days_since_service | 8 |
| record_id | 0 |
| needs_inspection | 0 |

**Final results:**

- Features shape: `(240, 6)`
- Target shape: `(240,)`
- Numeric features: 4
- Categorical features: 2

The `record_id` column was excluded because it is only an identifier. The `needs_inspection` column was used as the prediction target.

### 4. Task 2 — Evaluation Metrics

**File:** `task02_evaluation_metrics.py`

This task focused on regression evaluation metrics using actual and predicted repair hours.

**Actual values:**

`[4, 8, 10, 14, 18]`

**Predicted values:**

`[5, 7, 13, 10, 20]`

The following metrics were calculated:

| Metric | Result |
|---|---:|
| MAE | 2.20 |
| MSE | 6.20 |
| RMSE | 2.49 |
| R² Score | 0.735 |

**Explanation:**

- MAE measures the average absolute prediction error.
- MSE calculates the average squared error.
- RMSE is the square root of MSE and expresses error in the original unit.
- R² measures how well the predictions explain variation in actual values.

The MAE shows that the average absolute prediction error is 2.2 hours.

### 5. Task 3 — Baseline Model

**File:** `task03_baseline_model.py`

A Dummy Classifier was created using:

`DummyClassifier(strategy="most_frequent")`

The baseline model always predicts the most frequent class.

In this dataset, class 0 is the most frequent class, with 159 records.

Five-fold stratified cross-validation was used to evaluate the baseline.

**Results:**

| Metric | Mean Score |
|---|---:|
| Recall | 0.00 |
| Precision | 0.00 |
| F1-score | 0.00 |
| Balanced Accuracy | 0.50 |
| ROC-AUC | 0.50 |

**Explanation:**

The baseline model always predicts class 0. Therefore, it fails to identify any equipment that actually requires inspection.

Its recall, precision, and F1-score for the positive class are zero.

This baseline provides a starting point for comparing more advanced models.

### 6. Task 4 — Data Preprocessing

**File:** `task04_preprocessing.py`

In this task, missing values were handled and features were prepared for machine learning.

The following preprocessing techniques were applied:

**Numeric features:**
- Missing values were filled using the median.
- StandardScaler was used to scale numeric values.

**Categorical features:**
- Missing values were filled using the most frequent value.
- OneHotEncoder converted categorical values into numeric representations.

A ColumnTransformer combined both preprocessing workflows.

The dataset was divided into training and testing sets using an 80/20 split.

**Results:**

| Dataset | Shape |
|---|---|
| Training data | (192, 6) |
| Testing data | (48, 6) |
| Processed training data | (192, 10) |
| Processed testing data | (48, 10) |

The number of features increased from 6 to 10 because categorical features were converted into multiple encoded columns.

### 7. Task 5 — Model Evaluation and Cross-Validation

**File:** `task05_model_evaluation_cv.py`

In this task, four classification models were compared using five-fold stratified cross-validation.

**Models used:**

1. Dummy Classifier
2. Logistic Regression
3. Decision Tree
4. Random Forest

The following evaluation metrics were used:

- Precision
- Recall
- F1-score
- Balanced Accuracy
- ROC-AUC

The same five-fold cross-validation strategy was used for all models.

Preprocessing was included inside each model's Pipeline to prevent data leakage between training and validation folds.

**Final Model Comparison:**

| Model | Recall | Precision | F1-score | Balanced Accuracy | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Baseline | 0.0000 | 0.0000 | 0.0000 | 0.5000 | 0.5000 |
| Logistic Regression | 0.5559 | 0.7355 | 0.6309 | 0.7274 | 0.8250 |
| Decision Tree | 0.5206 | 0.6867 | 0.5713 | 0.6976 | 0.7777 |
| Random Forest | 0.4934 | 0.6443 | 0.5479 | 0.6775 | 0.8059 |

**Training and Validation Recall:**

| Model | Training Recall | Validation Recall |
|---|---:|---:|
| Baseline | 0.0000 | 0.0000 |
| Logistic Regression | 0.5834 | 0.5559 |
| Decision Tree | 0.6570 | 0.5206 |
| Random Forest | 0.8241 | 0.4934 |

**Explanation:**

The results show that Logistic Regression achieved the highest average scores across all five evaluation metrics.

Random Forest had a larger difference between training and validation recall, which suggests possible overfitting.

Logistic Regression showed a smaller difference between training and validation recall, indicating more consistent performance.

### 8. Conclusion

In this lab, dataset inspection, evaluation metrics, baseline modelling, preprocessing, and cross-validation were performed.

Four classification models were evaluated and compared using five-fold stratified cross-validation.

Logistic Regression achieved the best overall validation results, with an average recall of 0.5559, F1-score of 0.6309, and ROC-AUC of 0.8250.

The experiment demonstrated why using multiple evaluation metrics is important. Accuracy alone may not show whether a model successfully identifies the positive class.

Cross-validation also helped compare model performance across different data folds.

### 9. Python Files

The Week 11 folder contains the following files:

```text
week11/
│
├── data/
│   └── Lab11_equipment_inspections.csv
│
├── task01_dataset_audit.py
├── task02_evaluation_metrics.py
├── task03_baseline_model.py
├── task04_preprocessing.py
├── task05_model_evaluation_cv.py
│
└── README.md
```

### 10. How to Run the Programs

Run the following commands from the repository root directory:

```powershell
py .\labs\week11\task01_dataset_audit.py

py .\labs\week11\task02_evaluation_metrics.py

py .\labs\week11\task03_baseline_model.py

py .\labs\week11\task04_preprocessing.py

py .\labs\week11\task05_model_evaluation_cv.py
```

**Note:** The dataset must be available in the `labs/week11/data/` folder before running the programs.