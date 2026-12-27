
import numpy as np

print("Part A: Convert Temperatures")

temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]

fahrenheit_list = []

for temperature in temperatures_c:
    fahrenheit = (temperature * 9 / 5) + 32
    fahrenheit_list.append(fahrenheit)

print("Python List Result:", fahrenheit_list)

temperatures_array = np.array(temperatures_c)

fahrenheit_array = (temperatures_array * 9 / 5) + 32

print("NumPy Result:", fahrenheit_array)

print("Both Results Equivalent:", np.allclose(fahrenheit_list, fahrenheit_array))


print("\nPart B: Element-Wise Operations")

base_scores = np.array([0.70, 0.82, 0.91, 0.77])

score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])

adjusted_scores = base_scores + score_adjustments

print("Base Scores:", base_scores)
print("Score Adjustments:", score_adjustments)
print("Adjusted Scores:", adjusted_scores)

print("Minimum Score:", np.min(adjusted_scores))
print("Maximum Score:", np.max(adjusted_scores))
print("Average Score:", np.mean(adjusted_scores))


print("\nPart C: Dtype Matters")

pixels = np.array([0, 64, 128, 255], dtype=np.uint8)

print("Original Pixels:", pixels)
print("Original Data Type:", pixels.dtype)

pixels_float = pixels.astype(float)

scaled_pixels = pixels_float / 255

print("Floating Point Pixels:", pixels_float)
print("Scaled Pixels:", scaled_pixels)
print("Scaled Data Type:", scaled_pixels.dtype)
