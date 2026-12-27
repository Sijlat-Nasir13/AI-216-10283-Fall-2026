
import pandas as pd

print("TASK 1: FROM PYTHON COLLECTIONS TO PANDAS")
print("------------------------------------------")

# Part A: Create a Series

model_names = ["baseline", "decision_tree", "linear"]
accuracy_values = [0.79, 0.87, 0.84]

accuracy_series = pd.Series(accuracy_values, index=model_names)

print("\nPart A: Model Accuracy Series")
print(accuracy_series)

print("\nDecision Tree Accuracy:")
print(accuracy_series["decision_tree"])

print("\nMean Accuracy:")
print(accuracy_series.mean())

print("\nSeries Index:")
print(accuracy_series.index)

print("\nSeries Data Type:")
print(accuracy_series.dtype)


# Part B: Create a DataFrame

experiments = [
    {"model": "baseline", "accuracy": 0.79, "latency_ms": 55},
    {"model": "decision_tree", "accuracy": 0.87, "latency_ms": 120},
    {"model": "linear", "accuracy": 0.84, "latency_ms": 68}
]

df = pd.DataFrame(experiments)

print("\nPart B: Experiments DataFrame")
print(df)

print("\nDataFrame Shape:")
print(df.shape)

print("\nDataFrame Columns:")
print(df.columns)

print("\nAccuracy as a Series:")
accuracy_column = df["accuracy"]
print(accuracy_column)

print("\nAccuracy as a DataFrame:")
accuracy_dataframe = df[["accuracy"]]
print(accuracy_dataframe)

print("\nPython Type of Series Selection:")
print(type(accuracy_column))

print("\nPython Type of DataFrame Selection:")
print(type(accuracy_dataframe))


# Thinking Questions

print("\nThinking Questions:")
print("1. A DataFrame provides labeled rows and columns,")
print("   column names, and data types.")
print("2. df['accuracy'] returns a Series, while")
print("   df[['accuracy']] returns a one-column DataFrame.")
