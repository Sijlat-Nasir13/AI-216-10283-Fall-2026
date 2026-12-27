
import numpy as np

confidence_scores = np.array([
    0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81
])

print("Part A: Validate Confidence Scores")

valid_mask = (confidence_scores >= 0) & (confidence_scores <= 1)

valid_scores = confidence_scores[valid_mask]

invalid_count = np.sum(~valid_mask)
valid_count = np.sum(valid_mask)

print("Original Scores:", confidence_scores)
print("Validity Mask:", valid_mask)
print("Valid Scores:", valid_scores)
print("Invalid Value Count:", invalid_count)
print("Number of Valid Scores:", valid_count)


print("\nPart B: Review Flags")

labels = np.where(valid_scores < 0.80, "review", "accepted")

print("Valid Scores:", valid_scores)
print("Classification Labels:", labels)


print("\nPart C: Summary")

mean_confidence = np.mean(valid_scores)

accepted_count = np.sum(labels == "accepted")
review_count = np.sum(labels == "review")

accepted_share = accepted_count / valid_count

print("Mean Valid Confidence:", mean_confidence)
print("Accepted Count:", accepted_count)
print("Review Count:", review_count)
print("Share of Accepted Scores:", accepted_share)


print("\nRequired Boundary Checks")

boundary_scores = np.array([
    0.0, 0.80, 1.0, -0.01, 1.01
])

boundary_mask = (boundary_scores >= 0) & (boundary_scores <= 1)

print("Boundary Scores:", boundary_scores)
print("Boundary Validity:", boundary_mask)
print("Boundary Valid Scores:", boundary_scores[boundary_mask])
