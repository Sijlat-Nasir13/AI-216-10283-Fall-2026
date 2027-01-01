
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Actual and predicted repair hours
actual_hours = [4, 8, 10, 14, 18]
predicted_hours = [5, 7, 13, 10, 20]

# Calculate evaluation metrics
mae = mean_absolute_error(actual_hours, predicted_hours)
mse = mean_squared_error(actual_hours, predicted_hours)
rmse = np.sqrt(mse)
r2 = r2_score(actual_hours, predicted_hours)

# Display results
print("REGRESSION EVALUATION")

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)
