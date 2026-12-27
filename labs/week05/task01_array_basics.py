
import numpy as np

scores_list = [65, 75, 85, 95]

scores_array = np.array(scores_list)

print("Part A: List Versus Array")

print("Original List:", scores_list)
print("List + List:", scores_list + scores_list)

print("Original Array:", scores_array)
print("Array + Array:", scores_array + scores_array)

print("Adding 5 to Every Score:", scores_array + 5)


print("\nPart B: Array Information")

print("Array Values:", scores_array)
print("Python Type:", type(scores_array))
print("Shape:", scores_array.shape)
print("Dimensions:", scores_array.ndim)
print("Size:", scores_array.size)
print("Data Type:", scores_array.dtype)


print("\nPart C: Creating Arrays")

zeros_array = np.zeros(5)
print("Five Zeros:", zeros_array)

ones_array = np.ones(5)
print("Five Ones:", ones_array)

even_numbers = np.arange(2, 11, 2)
print("Even Numbers:", even_numbers)

equal_values = np.linspace(0, 1, 5)
print("Five Equally Spaced Values:", equal_values)
