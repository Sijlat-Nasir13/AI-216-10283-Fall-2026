
import numpy as np

print("Part A: A Slice View")

readings = np.array([10, 20, 30, 40, 50])

slice_view = readings[:3]

slice_view[0] = 100

print("Modified Slice:", slice_view)
print("Original Readings:", readings)


print("\nPart B: An Independent Copy")

readings = np.array([10, 20, 30, 40, 50])

slice_copy = readings[:3].copy()

slice_copy[0] = 100

print("Modified Copy:", slice_copy)
print("Original Readings:", readings)


print("\nPart C: Two-Dimensional Arrays")

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

matrix_view = matrix[:2, :2]

matrix_view[0, 0] = 100

print("Modified Matrix View:")
print(matrix_view)

print("Original Matrix After View Modification:")
print(matrix)


matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

matrix_copy = matrix[:2, :2].copy()

matrix_copy[0, 0] = 200

print("Modified Matrix Copy:")
print(matrix_copy)

print("Original Matrix After Copy Modification:")
print(matrix)
