
import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

cells.append(nbf.v4.new_markdown_cell("""
# DAY 8 - Data Visualisation and Exploratory Data Analysis

## Objective
To perform EDA on the Iris dataset using Python.

## Dataset
Iris dataset from Scikit-learn.
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 1. Import Required Libraries

We use Pandas, NumPy, Matplotlib, Seaborn and Scikit-learn.
"""))

cells.append(nbf.v4.new_code_cell("""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris

sns.set_theme(style="whitegrid")
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 2. Load the Dataset
"""))

cells.append(nbf.v4.new_code_cell("""
iris = load_iris(as_frame=True)

df = iris.frame
df["Species"] = df["target"].map(
    dict(enumerate(iris.target_names))
)

df.drop(columns=["target"], inplace=True)

print(df.head())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 3. Understand the Dataset

Check shape, columns, data types, missing values and summary statistics.
"""))

cells.append(nbf.v4.new_code_cell("""
print("Dataset Shape:", df.shape)

print("\\nColumn Names:")
print(df.columns)

print("\\nDataset Information:")
df.info()

print("\\nMissing Values:")
print(df.isnull().sum())

print("\\nStatistical Summary:")
print(df.describe())
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 4. Identify Feature Types

Numerical features represent measurable values.
Categorical features represent groups or labels.
"""))

cells.append(nbf.v4.new_code_cell("""
numerical_features = df.select_dtypes(
    include="number"
).columns.tolist()

categorical_features = df.select_dtypes(
    include="object"
).columns.tolist()

print("Numerical Features:", numerical_features)
print("Categorical Features:", categorical_features)
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 5. Chart 1 - Histogram

Shows the distribution of sepal length.

**Insight:** The histogram shows how sepal length values are distributed among the flowers.
"""))

cells.append(nbf.v4.new_code_cell("""
plt.figure(figsize=(8, 5))

plt.hist(df["sepal length (cm)"], bins=15)

plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.title("Distribution of Sepal Length")

plt.savefig("outputs/chart1_histogram.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 6. Chart 2 - Scatter Plot

Shows the relationship between petal length and petal width.

**Insight:** Petal length and petal width show a positive relationship, and the species form distinguishable groups.
"""))

cells.append(nbf.v4.new_code_cell("""
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="petal length (cm)",
    y="petal width (cm)",
    hue="Species"
)

plt.title("Petal Length vs Petal Width")

plt.savefig("outputs/chart2_scatter.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 7. Chart 3 - Bar Chart

Compares average petal length across flower species.

**Insight:** Different Iris species have different average petal lengths.
"""))

cells.append(nbf.v4.new_code_cell("""
average = df.groupby("Species")[
    "petal length (cm)"
].mean()

plt.figure(figsize=(8, 5))

plt.bar(average.index, average.values)

plt.xlabel("Species")
plt.ylabel("Average Petal Length")
plt.title("Average Petal Length by Species")

plt.savefig("outputs/chart3_bar.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 8. Chart 4 - Line Chart

Shows average sepal length for each species.

**Insight:** Average sepal length varies across the three Iris species.
"""))

cells.append(nbf.v4.new_code_cell("""
average_sepal = df.groupby("Species")[
    "sepal length (cm)"
].mean()

plt.figure(figsize=(8, 5))

plt.plot(
    average_sepal.index,
    average_sepal.values,
    marker="o"
)

plt.xlabel("Species")
plt.ylabel("Average Sepal Length")
plt.title("Average Sepal Length by Species")

plt.savefig("outputs/chart4_line.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 9. Correlation Table

Correlation measures the relationship between numerical features.
"""))

cells.append(nbf.v4.new_code_cell("""
correlation = df.select_dtypes(
    include="number"
).corr()

print(correlation.round(2))

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")

plt.savefig("outputs/correlation_heatmap.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 10. Outlier Detection

A boxplot helps identify potential outliers.
"""))

cells.append(nbf.v4.new_code_cell("""
plt.figure(figsize=(10, 5))

sns.boxplot(data=df[numerical_features])

plt.title("Outlier Detection")

plt.xticks(rotation=20)

plt.savefig("outputs/outlier_boxplot.png")
plt.show()
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 11. Encoding and Feature Scaling

Categorical encoding converts labels into numerical values.

One-hot encoding creates binary columns for categories.

StandardScaler standardises numerical features.
MinMaxScaler scales values into a 0 to 1 range.
"""))

cells.append(nbf.v4.new_code_cell("""
from sklearn.preprocessing import StandardScaler, MinMaxScaler

encoded = pd.get_dummies(
    df,
    columns=["Species"],
    dtype=int
)

print("One-Hot Encoded Data:")
print(encoded.head())

scaler = StandardScaler()

scaled = scaler.fit_transform(
    df[numerical_features]
)

print("\\nStandard Scaled Features:")
print(scaled[:5])

minmax = MinMaxScaler()

normalised = minmax.fit_transform(
    df[numerical_features]
)

print("\\nNormalised Features:")
print(normalised[:5])
"""))

cells.append(nbf.v4.new_markdown_cell("""
## 12. Features Suitable for Prediction

Target variable: Species

Input features:
1. Sepal length
2. Sepal width
3. Petal length
4. Petal width

These four numerical features can be used to predict the Iris flower species.

## Conclusion

EDA helps us understand the dataset, identify patterns,
visualise relationships and select useful features for prediction.
"""))

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    }
}

with open("eda_analysis.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("EDA notebook created successfully!")
