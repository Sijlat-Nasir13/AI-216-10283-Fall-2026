# Lab 05 — NumPy & Numerical Computing for AI

## Environment
- Python version: 3.14.7
- NumPy version: 2.5.5
- Editor: Visual Studio Code

## Lab Objective

The objective of this lab was to understand NumPy and numerical computing for Artificial Intelligence. I practiced creating arrays, working with shapes, indexing, slicing, vectorization, broadcasting, Boolean masks, feature scaling, and numerical calculations.

I also developed a small sensor feature preparation pipeline using NumPy.

## Concepts Practiced

- NumPy arrays and shapes
- Indexing and slicing
- Views and copies
- Vectorization
- Data types (dtype)
- Broadcasting and aggregation
- Axis 0 and axis 1
- Boolean masks and np.where()
- Feature scaling
- Matrix multiplication
- Modular programming with NumPy

## Tasks Completed

### Task 1 — Array Basics

I created NumPy arrays from Python lists and compared their behavior.

I learned that adding two Python lists joins their elements, while adding NumPy arrays performs element-wise addition.

I also practiced creating arrays using:
- np.zeros()
- np.ones()
- np.arange()
- np.linspace()

### Task 2 — Indexing, Shapes, and Reshaping

I practiced selecting rows, columns, and individual elements from a two-dimensional array.

I learned how to use indexing and slicing and how to reshape arrays.

An important difference is:
- `array[:, 1]` returns a one-dimensional array.
- `array[:, 1:2]` returns a two-dimensional array.

### Task 3 — Views and Copies

I learned the difference between views and copies.

A view shares data with the original array, so modifying it can also modify the original array.

A copy creates independent data. I used `.copy()` to prevent accidental changes to the original array.

### Task 4 — Vectorization and Data Types

I converted temperatures from Celsius to Fahrenheit using both a Python loop and NumPy vectorization.

I used `np.allclose()` to compare both results.

I also practiced element-wise score calculations and converting pixel values from `uint8` to floating-point values.

### Task 5 — Broadcasting and Aggregation

I practiced calculating:
- Overall mean
- Column-wise mean
- Row-wise mean
- Column minimums
- Column maximums

I learned that `axis=0` performs calculations column-wise, while `axis=1` performs calculations row-wise.

I also used broadcasting to subtract column means and apply scaling factors.

### Task 6 — Boolean Masks and Conditions

I used Boolean masks to validate confidence scores.

I removed values outside the range 0 to 1 and used `np.where()` to classify valid scores as accepted or review.

I also checked boundary values such as 0, 0.80, and 1.

### Task 7 — Feature Calculations

I implemented Min-Max scaling using:

`(x - column_min) / (column_max - column_min)`

I handled a constant feature by replacing its zero span with 1 before division. This produced zero values for that constant feature without generating NaN or infinity.

I also calculated weighted scores using matrix multiplication:

`features @ weights + bias`

I learned that `*` performs element-wise multiplication, while `@` performs matrix multiplication.

### Task 8 — Sensor Feature Preparation Pipeline

I developed a small numerical-processing pipeline using two Python files:

- `main.py`
- `sensor_utils.py`

The pipeline performs four main operations:

1. Cleans invalid sensor readings.
2. Calculates feature-wise mean, minimum, and maximum.
3. Scales the cleaned sensor data.
4. Flags readings that need review.

The four functions implemented in `sensor_utils.py` are:

- `clean_sensor_rows()`
- `summarize_features()`
- `minmax_scale()`
- `flag_for_review()`

## Shape Reasoning

Some important array shapes used in this lab were:

| Array | Shape | Meaning |
|---|---|---|
| Sensor feature matrix | (4, 3) | Four observations and three features |
| Temperature column | (4,) | Four temperature values |
| Humidity selection | (4, 1) | Four humidity values in a 2D array |
| Weighted scores | (3,) | One score for each of three samples |
| Raw sensor data | (8, 3) | Eight readings and three features |
| Cleaned sensor data | (5, 3) | Five valid readings and three features |

## Testing and Numerical Checks

| Task | Check | Expected Result | Actual Result |
|---|---|---|---|
| Task 1 | Array addition | Element-wise addition | Verify by running script |
| Task 2 | Array shapes | Correct 1D and 2D shapes | Verify by running script |
| Task 3 | View and copy | View changes original; copy does not | Verify by running script |
| Task 4 | Temperature conversion | Both methods give equivalent results | Verify by running script |
| Task 5 | Broadcasting | Correct output shapes and values | Verify by running script |
| Task 6 | Confidence validation | 5 valid and 2 invalid values | Verify by running script |
| Task 7 | Feature scaling | Same shape and finite values | Verify by running script |
| Task 8 | Sensor pipeline | 5 valid, 3 invalid, 3 flagged | Passed |

Useful numerical checks included `np.allclose()` and `np.isfinite()`.

## View vs Copy

In Task 3, modifying a slice view also changed the original array because both shared the same data.

When I used `.copy()`, the copied array became independent, and changes did not affect the original array.

This is important when working with original datasets.

## Vectorization

In Task 4, I converted temperatures from Celsius to Fahrenheit using a Python loop and a NumPy expression.

The NumPy expression performed the calculation on the complete array without manually processing each value in a loop.

This made the numerical operation shorter and easier to understand.

## Sensor Pipeline Design

### Function Responsibilities

- `clean_sensor_rows()` removes invalid sensor readings.
- `summarize_features()` calculates feature-wise statistics.
- `minmax_scale()` scales the feature columns.
- `flag_for_review()` identifies readings that need further checking.

### Input and Output Shapes

- Raw input: (8, 3)
- Cleaned data: (5, 3)
- Scaled data: (5, 3)
- Review flags: (5,)

### Why Invalid Rows Were Removed

Each sensor reading had to satisfy all three valid ranges:

- Temperature: 0 to 50
- Humidity: 0 to 100
- Vibration: 0 to 1

A row was removed if any one of its values was outside the allowed range.

### How Constant Features Are Handled

A constant feature has a minimum and maximum that are equal. Its span becomes zero.

To avoid division by zero, I used `np.where()` to replace zero spans with 1. The constant feature is then scaled to zero.

### What Happens When No Valid Rows Remain?

The summary and scaling functions raise a meaningful `ValueError` when the dataset is empty because their calculations require actual observations.

## Engineering Questions — Task 8

**1. Why does each row represent an observation while each column represents a feature?**

Each row contains one complete sensor reading. Each column represents one measurement, such as temperature, humidity, or vibration. This organization makes numerical processing easier.

**2. Why should row validation use a single combined Boolean mask?**

A row is valid only when all three conditions are satisfied. A combined Boolean mask checks all conditions together and selects only valid rows without using a Python loop.

**3. How do axis=0 and broadcasting support feature-wise calculations?**

`axis=0` calculates values for each column. Broadcasting allows NumPy to apply these column values to all rows without manually repeating them.

**4. Which functions should reject an empty dataset, and why?**

`summarize_features()` and `minmax_scale()` should reject an empty dataset because they need actual readings to calculate statistics and scaling values.

**5. Why should the raw array remain unchanged?**

The original data should remain unchanged so that it can be compared with the cleaned and scaled data. This also prevents accidental data loss.

**6. What preprocessing information should a production ML system retain?**

A production system should retain the minimum and maximum values learned from training data, the feature order, and the scaling method. The same information should be reused when processing new observations.

## Challenges and Debugging

**One problem I encountered:**

Understanding how to organize the final sensor pipeline into two separate Python files.

**How I identified it:**

I checked the folder structure and made sure that both files were inside the `task08_sensor_pipeline` folder.

**How I fixed it:**

I separated the numerical functions into `sensor_utils.py` and used `main.py` to run the complete workflow.

## AI Engineering Relevance

NumPy is useful in Artificial Intelligence because it provides a way to store and process numerical data.

The concepts practiced in this lab are important for preparing datasets before machine-learning tasks. Feature scaling, validation, vectorization, and numerical calculations are commonly used in data-processing workflows.

## AI Usage Log

### Tool Used
- ChatGPT

### What I Asked
- Help with understanding NumPy concepts.
- Help writing and understanding task code.
- Help debugging and organizing the sensor pipeline.
- Help understanding shapes, broadcasting, masks, and feature scaling.

### What I Used
- Explanations and code examples for the eight tasks.
- Guidance for creating the sensor pipeline.
- Help preparing the README.

### What I Verified or Changed Myself
- Created the Python files in VS Code.
- Ran the Task 8 program.
- Checked the final pipeline output and numerical results.

## Learning Outcomes

After completing this lab, I learned how to:

- Create and manipulate NumPy arrays.
- Understand array shapes and dimensions.
- Use indexing and slicing.
- Understand views and copies.
- Perform vectorized calculations.
- Apply broadcasting and aggregation.
- Use Boolean masks for data validation.
- Scale numerical features safely.
- Calculate weighted scores using matrix multiplication.
- Organize a numerical-processing workflow into reusable functions.
- Check numerical results and handle edge cases.

## Conclusion

This lab helped me understand how NumPy is used for numerical computing and preparing data for Artificial Intelligence applications.

The final sensor pipeline combined array operations, validation, aggregation, scaling, and conditional checks in one organized workflow.

NumPy provides the numerical foundation needed for further study of Pandas and machine-learning workflows.