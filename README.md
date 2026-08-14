# 5-Day Blood Glucose Forecasting

## Project Overview

This project is a machine learning-based **5-day blood glucose forecasting system**.

The system takes patient physiological information as input and predicts blood glucose levels for the next five days. Multiple machine learning regression algorithms are trained and evaluated, and the model with the lowest average 5-day Mean Absolute Error (MAE) is automatically selected as the best-performing model.

## Dataset

The project uses the `blood_glucose_level.csv` dataset.

The dataset contains the following variables:

- Age
- Blood Glucose Level
- Diastolic Blood Pressure
- Systolic Blood Pressure
- Heart Rate
- Body Temperature

The program cleans the dataset, converts the values to numeric format, removes missing values, and prepares the data for machine learning.

## Input Features

The prediction models use five physiological features:

| Feature | Description |
|---|---|
| Age | Patient age in years |
| Diastolic BP | Diastolic blood pressure in mmHg |
| Systolic BP | Systolic blood pressure in mmHg |
| Heart Rate | Resting heart rate in bpm |
| Body Temperature | Body temperature in °F |

## Prediction Target

The target variable is:

**Blood Glucose Level (mg/dL)**

The system generates five predictions:

- Day 1
- Day 2
- Day 3
- Day 4
- Day 5

## Feature Engineering

The project incorporates physiological impact calculations based on:

- Body temperature
- Systolic blood pressure
- Heart rate
- Age

These factors are combined with the base blood glucose values to create a responsive target for the 5-day forecasting task.

## Machine Learning Algorithms

The project compares five regression algorithms:

1. Linear Regression
2. Ridge Regression
3. Decision Tree
4. Random Forest
5. Gradient Boosting

For multi-output prediction, `MultiOutputRegressor` is used where required.

## Model Selection

Each algorithm is trained and evaluated using training and testing data.

The models are compared using:

### Mean Absolute Error (MAE)

The model with the **lowest average 5-day MAE** is automatically selected as the best-performing model.

The selected model is then used to generate the final 5-day glucose predictions.

## Data Preprocessing

The pipeline performs the following steps:

1. Load the CSV dataset.
2. Select the required columns.
3. Clean the column names.
4. Convert values to numeric format.
5. Remove missing values.
6. Prepare the forecasting targets.
7. Split the data into training and testing sets.
8. Apply feature scaling where required.
9. Train and evaluate multiple machine learning models.
10. Select the best-performing model.

## User Input

After model evaluation, the program asks the user to enter:

- Patient Age
- Diastolic Blood Pressure
- Systolic Blood Pressure
- Resting Heart Rate
- Body Temperature

The program validates the entered values against predefined ranges before making predictions.

## Output

The selected model produces a 5-day glucose forecast in mg/dL.

Example:

```text
Day 1: XX.XX mg/dL
Day 2: XX.XX mg/dL
Day 3: XX.XX mg/dL
Day 4: XX.XX mg/dL
Day 5: XX.XX mg/dL
