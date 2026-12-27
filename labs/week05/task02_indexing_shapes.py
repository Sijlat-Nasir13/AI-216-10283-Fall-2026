
import numpy as np

sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85]
])

print("Part A: Inspect the Matrix")

print("Sensor Features:")
print(sensor_features)

print("Shape:", sensor_features.shape)
print("Dimensions:", sensor_features.ndim)
print("Size:", sensor_features.size)
print("Data Type:", sensor_features.dtype)

print("\nPart B: Indexing and Slicing")

first_observation = sensor_features[0]
print("First Observation:", first_observation)

last_vibration = sensor_features[-1, 2]
print("Vibration Score of Final Observation:", last_vibration)

temperatures = sensor_features[:, 0]
print("All Temperature Values:", temperatures)
print("Temperature Shape:", temperatures.shape)

humidity = sensor_features[:, 1:2]
print("All Humidity Values:")
print(humidity)
print("Humidity Shape:", humidity.shape)

first_three = sensor_features[:3]
print("First Three Observations:")
print(first_three)

last_two_columns = sensor_features[:, 1:]
print("Last Two Feature Columns:")
print(last_two_columns)

print("\nPart C: Reshaping")

values = np.arange(1, 13)

reshaped_values = values.reshape(4, 3)

print("Original Values:", values)
print("Reshaped Matrix:")
print(reshaped_values)

single_feature = np.array([10, 20, 30, 40])

reshaped_feature = single_feature.reshape(4, 1)

print("Original Single Feature:", single_feature)
print("Reshaped Single Feature:")
print(reshaped_feature)
print("New Shape:", reshaped_feature.shape)
