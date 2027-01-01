# Lab 10 - Machine Learning Workflows

**Course:** AI-216 - Programming for Artificial Intelligence  
**Semester:** Fall 2026  
**Topic:** Supervised Machine Learning

## 1. Introduction

This lab focuses on building a supervised machine-learning workflow using Python, Pandas, and Scikit-learn.

The project uses a synthetic equipment inspection dataset to predict whether a machine needs inspection.

- 0 = No inspection needed
- 1 = Inspection needed

This is an educational project, not a real equipment safety system.

## 2. Technologies Used

- Python 3.14.7
- Pandas 3.1.2
- Scikit-learn 1.10.0
- Joblib 1.6.0
- Visual Studio Code

## 3. Dataset Information

The dataset contains:

- 240 records
- 8 columns
- 159 records labelled 0
- 81 records labelled 1

The input features include site, machine type, temperature, vibration, runtime hours, and days since service.

The `record_id` column is excluded from model training.

## 4. Project Structure

```text
week10/
    models/
        equipment_model.joblib
    Lab10_Dataset_Notes.md
    Lab10_equipment_inspections.csv
    Lab10_new_equipment_readings.csv
    task00_dataset_inspection.py
    task01_data_setup.py
    task02_train_test_split.py
    task03_baseline.py
    task04_numeric_model.py
    task05_combined_preprocessing.py
    task06_model_comparison.py
    task07_inference.py
    task08_save_load_model.py
    README.md
```

## 5. Tasks Completed

1. Inspected the dataset using Pandas.
2. Separated features and target.
3. Split the dataset into training and testing sets.
4. Created a baseline model.
5. Trained Logistic Regression using numeric features.
6. Applied preprocessing to numeric and categorical features.
7. Compared different machine-learning models.
8. Predicted inspection labels for new equipment records.
9. Saved and loaded the trained model using Joblib.

## 6. Model Comparison Results

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Baseline | 0.6667 | 0.0000 | 0.000 | 0.00 |
| Numeric Logistic Regression | 0.7500 | 0.7500 | 0.375 | 0.50 |
| Combined Logistic Regression | 0.7292 | 0.6667 | 0.375 | 0.48 |
| Decision Tree | 0.6667 | 0.5000 | 0.500 | 0.50 |

The numeric Logistic Regression model achieved the highest accuracy in this experiment.

## 7. Model Saving

The trained model was saved using Joblib:

`models/equipment_model.joblib`

The saved model was loaded again, and its predictions were compared with the original model predictions.

Both predictions matched successfully.

## 8. How to Run

Run these commands in PowerShell from the week10 folder:

```powershell
py .\task00_dataset_inspection.py
py .\task01_data_setup.py
py .\task02_train_test_split.py
py .\task03_baseline.py
py .\task04_numeric_model.py
py .\task05_combined_preprocessing.py
py .\task06_model_comparison.py
py .\task07_inference.py
py .\task08_save_load_model.py
```

## 9. Conclusion

This lab provided practical experience in building a supervised machine-learning workflow.

I learned how to inspect data, handle missing values, preprocess numeric and categorical features, train classifiers, evaluate model performance, make predictions, and save a trained model for future use.

The experiment also demonstrated why accuracy alone is not enough to evaluate a classification model.