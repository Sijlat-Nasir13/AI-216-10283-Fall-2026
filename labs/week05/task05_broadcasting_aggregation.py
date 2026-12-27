
import numpy as np

features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0]
])

print("Part A: Aggregation")

print("Original Features:")
print(features)

overall_mean = features.mean()
print("Mean of All Values:", overall_mean)
print("Overall Mean Shape:", np.shape(overall_mean))

column_mean = features.mean(axis=0)
print("Mean of Each Feature Column:", column_mean)
print("Column Mean Shape:", column_mean.shape)

row_mean = features.mean(axis=1)
print("Mean of Each Sample Row:", row_mean)
print("Row Mean Shape:", row_mean.shape)

column_min = features.min(axis=0)
print("Minimum of Each Column:", column_min)
print("Minimum Shape:", column_min.shape)

column_max = features.max(axis=0)
print("Maximum of Each Column:", column_max)
print("Maximum Shape:", column_max.shape)


print("\nPart B: Broadcasting")

centered_features = features - column_mean

print("Centered Features:")
print(centered_features)

print("Original Shape:", features.shape)
print("Centered Shape:", centered_features.shape)

centered_means = centered_features.mean(axis=0)
print("Centered Column Means:", centered_means)

print("Means Approximately Zero:", np.allclose(centered_means, 0))

factors = np.array([1.0, 0.01, 10.0])

scaled_features = features * factors

print("Scaling Factors:", factors)
print("Scaled Features:")
print(scaled_features)
print("Scaled Shape:", scaled_features.shape)


print("\nPart C: Incompatible Shape")

row_offsets = np.array([1.0, 2.0, 3.0, 4.0])

print("Row Offsets:", row_offsets)
print("Row Offsets Shape:", row_offsets.shape)

try:
    result = features + row_offsets
    print(result)
except ValueError:
    print("Error: These shapes are incompatible for broadcasting.")

reshaped_offsets = row_offsets.reshape(4, 1)

print("Reshaped Offsets:")
print(reshaped_offsets)
print("Reshaped Offsets Shape:", reshaped_offsets.shape)

result = features + reshaped_offsets

print("Result After Broadcasting:")
print(result)
print("Final Result Shape:", result.shape)
