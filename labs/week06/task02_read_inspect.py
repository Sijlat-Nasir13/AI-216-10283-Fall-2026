
from pathlib import Path
from io import StringIO
import pandas as pd

print("TASK 2: LOAD AND INSPECT A REAL DATASET")
print("---------------------------------------")

# Part A: Read the CSV dataset

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

penguins = pd.read_csv(DATA_PATH)

print("\n1. First 5 Rows:")
print(penguins.head(5))

print("\n2. Last 3 Rows:")
print(penguins.tail(3))

print("\n3. Number of Rows and Columns:")
print(penguins.shape)

print("\n4. Column Names:")
print(penguins.columns)

print("\n5. Data Types:")
print(penguins.dtypes)

print("\n6. Dataset Information:")
penguins.info()

print("\n7. Numerical Summary:")
print(penguins.describe())

print("\n8. Missing Values in Each Column:")
print(penguins.isnull().sum())

print("\n9. Non-Missing Values in Each Column:")
print(penguins.count())


# Part C: Read JSON Records

json_text = """
[
    {"event_id": "e01", "category": "question", "duration_ms": 180},
    {"event_id": "e02", "category": "feedback", "duration_ms": 260},
    {"event_id": "e03", "category": "question", "duration_ms": 210}
]
"""

json_data = pd.read_json(StringIO(json_text))

print("\nPART C: JSON DATA")
print("----------------")

print("\nJSON DataFrame:")
print(json_data)

print("\nJSON DataFrame Shape:")
print(json_data.shape)

print("\nJSON DataFrame Columns:")
print(json_data.columns)
