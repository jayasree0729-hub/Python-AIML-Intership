import nbformat as nbf

nb = nbf.v4.new_notebook()
cells = []

cells.append(nbf.v4.new_markdown_cell("""
# DAY 9 - Machine Learning I: Regression with Scikit-learn

## Objective
To build a regression model and predict numerical values using Python.

## Dataset
Diabetes dataset from Scikit-learn.
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 1. Import Libraries
"""))

cells.append(nbf.v4.new_code_cell("""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 2. Load Dataset
"""))

cells.append(nbf.v4.new_code_cell("""
data = load_diabetes(as_frame=True)

df = data.frame

print(df.head())
print("\\nDataset Shape:", df.shape)
print("\\nDataset Information:")
print(df.info())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 3. Features (X) and Target (y)

Features (X) are the input columns used for prediction.

Target (y) is the numerical value we want to predict.
"""))

cells.append(nbf.v4.new_code_cell("""
X = df.drop(columns=["target"])
y = df["target"]

print("Features:")
print(X.head())

print("\\nTarget:")
print(y.head())

print("\\nNumber of Features:", X.shape[1])
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 4. Train-Test Split

Training data teaches the model.

Testing data checks how well the model predicts unseen data.

We use 80% for training and 20% for testing.
"""))

cells.append(nbf.v4.new_code_cell("""
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 5. Linear Regression

Linear regression finds the best-fit line that represents the relationship between input features and the target.
"""))

cells.append(nbf.v4.new_code_cell("""
model = LinearRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Model trained successfully!")
print("\\nFirst 10 Predictions:")
print(y_pred[:10])
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 6. Evaluation Metrics

MAE: Mean Absolute Error.

MSE: Mean Squared Error.

RMSE: Root Mean Squared Error.

R-squared: Measures how much variation in the target is explained by the model.
"""))

cells.append(nbf.v4.new_code_cell("""
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))
print("R-squared:", round(r2, 2))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 7. Baseline Model

A baseline model predicts the mean of the training target for every test record.

We compare its performance with linear regression.
"""))

cells.append(nbf.v4.new_code_cell("""
baseline = DummyRegressor(strategy="mean")

baseline.fit(X_train, y_train)

baseline_pred = baseline.predict(X_test)

baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_pred))
baseline_r2 = r2_score(y_test, baseline_pred)

comparison = pd.DataFrame({
    "Model": ["Linear Regression", "Mean Baseline"],
    "MAE": [mae, baseline_mae],
    "RMSE": [rmse, baseline_rmse],
    "R-squared": [r2, baseline_r2]
})

print(comparison.round(2))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 8. Actual vs Predicted Plot

This plot compares the actual target values with the values predicted by the model.

**Insight:** Points closer to the diagonal line indicate more accurate predictions.
"""))

cells.append(nbf.v4.new_code_cell("""
plt.figure(figsize=(8, 5))

plt.scatter(y_test, y_pred)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.xlabel("Actual Values")
plt.ylabel("Predicted Values")
plt.title("Actual vs Predicted Values")

plt.savefig("outputs/actual_vs_predicted.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 9. Polynomial Regression

Polynomial regression extends linear regression by adding powers of input features.

It can model curved relationships.

A higher polynomial degree can cause overfitting.
"""))

cells.append(nbf.v4.new_code_cell("""
poly_model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    LinearRegression()
)

poly_model.fit(X_train, y_train)

poly_pred = poly_model.predict(X_test)

print("Polynomial Regression MAE:",
      round(mean_absolute_error(y_test, poly_pred), 2))

print("Polynomial Regression RMSE:",
      round(np.sqrt(mean_squared_error(y_test, poly_pred)), 2))

print("Polynomial Regression R-squared:",
      round(r2_score(y_test, poly_pred), 2))
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 10. Overfitting vs Underfitting

Underfitting:
The model is too simple and performs poorly on training and testing data.

Overfitting:
The model learns the training data too closely and performs poorly on unseen data.

A good model balances training and testing performance.
"""))

cells.append(nbf.v4.new_code_cell("""
train_pred = model.predict(X_train)

train_r2 = r2_score(y_train, train_pred)
test_r2 = r2_score(y_test, y_pred)

print("Training R-squared:", round(train_r2, 2))
print("Testing R-squared:", round(test_r2, 2))

print("\\nTraining and testing scores help us examine model fit.")
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 11. Conclusion

A Linear Regression model was trained using the Diabetes dataset.

The model was evaluated using MAE, MSE, RMSE and R-squared.

Its performance was compared with a mean baseline model.

Actual and predicted values were visualised.

## Prediction Features

Input features: age, sex, BMI, blood pressure and six blood serum measurements.

Target: A numerical measure of diabetes disease progression.
"""))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    }
}

with open("regression_analysis.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("DAY 9 notebook created successfully!")
