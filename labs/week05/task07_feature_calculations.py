
import numpy as np

print("Part A: Min-Max Scaling")

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

column_min = np.min(feature_matrix, axis=0)
column_max = np.max(feature_matrix, axis=0)
column_span = column_max - column_min

print("Original Feature Matrix:")
print(feature_matrix)

print("Column Minimums:", column_min)
print("Column Maximums:", column_max)
print("Column Spans:", column_span)

safe_span = np.where(column_span == 0, 1, column_span)

scaled_features = (feature_matrix - column_min) / safe_span

print("Scaled Feature Matrix:")
print(scaled_features)

print("Original Shape:", feature_matrix.shape)
print("Scaled Shape:", scaled_features.shape)

print("Same Shape:", scaled_features.shape == feature_matrix.shape)
print("All Values Are Finite:", np.all(np.isfinite(scaled_features)))

print("\nPart B: A Simple Weighted Score")

features = np.array([
    [1.0, 2.0],
    [2.0, 3.0],
    [3.0, 4.0]
])

weights = np.array([0.4, 0.6])
bias = 0.5

weighted_scores = features @ weights + bias

print("Features:")
print(features)

print("Weights:", weights)
print("Bias:", bias)

print("Weighted Scores:", weighted_scores)
print("Weighted Scores Shape:", weighted_scores.shape)

print("\nElement-Wise Multiplication:")
print(features * weights)
