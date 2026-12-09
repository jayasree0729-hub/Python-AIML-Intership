import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

os.makedirs("models", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=5000, class_weight="balanced"
    ),
    "Decision Tree": DecisionTreeClassifier(
        random_state=42, class_weight="balanced"
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42, class_weight="balanced"
    )
}

results = []
best_model = None
best_score = -1
best_name = ""

for name, classifier in models.items():
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", classifier)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    score = f1_score(y_test, predictions)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions),
        "Recall": recall_score(y_test, predictions),
        "F1-Score": score
    })

    if score > best_score:
        best_score = score
        best_model = pipeline
        best_name = name

comparison = pd.DataFrame(results).sort_values(
    "F1-Score", ascending=False
)
comparison.to_csv("outputs/model_comparison.csv", index=False)

bundle = {
    "pipeline": best_model,
    "model_name": best_name,
    "version": "1.0.0",
    "feature_names": list(data.feature_names),
    "target_names": list(data.target_names)
}

joblib.dump(bundle, "models/best_model.joblib")

print("\nMODEL COMPARISON")
print(comparison.to_string(index=False))
print("\nBEST MODEL:", best_name)
print("BEST F1-SCORE:", round(best_score, 4))
print("\nModel saved: models/best_model.joblib")
