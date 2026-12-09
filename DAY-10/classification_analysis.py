import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, ConfusionMatrixDisplay, classification_report
)

os.makedirs("outputs", exist_ok=True)

# 1. Load Dataset
data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

print("DATASET INFORMATION")
print("Dataset Shape:", X.shape)
print("Target Classes:", data.target_names)

# 2. Classification and Imbalanced Data Overview
print("\nCLASS DISTRIBUTION")
print(y.value_counts().rename(index={0: "malignant", 1: "benign"}))

print("\nCLASS PERCENTAGES")
print((y.value_counts(normalize=True) * 100).round(2))

# 3. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Train Three Classifiers
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=5000, class_weight="balanced")
    ),
    "Decision Tree": DecisionTreeClassifier(
        random_state=42, class_weight="balanced"
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42, class_weight="balanced"
    )
}

results = []
trained_models = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    trained_models[name] = model

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions),
        "Recall": recall_score(y_test, predictions),
        "F1-Score": f1_score(y_test, predictions)
    })

# 5. Model Comparison
comparison = pd.DataFrame(results)
comparison = comparison.sort_values("F1-Score", ascending=False)

print("\nMODEL COMPARISON")
print(comparison.to_string(index=False))
comparison.to_csv("outputs/model_comparison.csv", index=False)

# 6. K-Nearest Neighbours
knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
knn.fit(X_train, y_train)
knn_predictions = knn.predict(X_test)

print("\nK-NEAREST NEIGHBOURS")
print("KNN Accuracy:", accuracy_score(y_test, knn_predictions))

# 7. Cross Validation
print("\nCROSS VALIDATION SCORES")

for name, model in models.items():
    scores = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")
    print(name, ":", scores.round(4))
    print("Mean Accuracy:", round(scores.mean(), 4))

# 8. Hyperparameter Tuning with GridSearchCV
print("\nGRID SEARCH CV")

parameter_grid = {
    "n_estimators": [50, 100],
    "max_depth": [None, 5, 10],
    "min_samples_split": [2, 5]
}

grid = GridSearchCV(
    RandomForestClassifier(random_state=42, class_weight="balanced"),
    parameter_grid,
    cv=5,
    scoring="f1",
    n_jobs=-1
)

grid.fit(X_train, y_train)

print("Best Parameters:", grid.best_params_)
print("Best Cross Validation F1:", round(grid.best_score_, 4))

# 9. Best Model and Confusion Matrix
best_name = comparison.iloc[0]["Model"]
best_model = trained_models[best_name]
best_predictions = best_model.predict(X_test)

print("\nBEST MODEL:", best_name)
print("\nCONFUSION MATRIX")
cm = confusion_matrix(y_test, best_predictions)
print(cm)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=data.target_names
)
display.plot(cmap="Blues")
plt.title("Best Model - Confusion Matrix")
plt.tight_layout()
plt.savefig("outputs/confusion_matrix.png")
plt.close()

# 10. Classification Report
report = classification_report(
    y_test, best_predictions, target_names=data.target_names
)
print("\nCLASSIFICATION REPORT")
print(report)

with open("outputs/classification_report.txt", "w") as file:
    file.write(report)

# 11. Three-Line Model Explanation
explanation = (
    f"{best_name} achieved the highest F1-score among the three required classifiers.\n"
    "F1-score balances precision and recall, making it useful for comparing classification performance.\n"
    "Therefore, this model is selected as the best model based on the test-set F1-score."
)

print("\nMODEL EXPLANATION")
print(explanation)

print("\nDAY 10 TASK COMPLETED SUCCESSFULLY!")
print("Check the outputs folder for saved results.")
