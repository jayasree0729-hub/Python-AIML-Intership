# DAY 11 - Unsupervised Learning, Pipelines & FastAPI

## Objective
Build a complete machine learning pipeline and serve predictions using FastAPI.

## Topics Covered
1. K-Means clustering
2. Elbow method
3. StandardScaler
4. Scikit-learn Pipeline
5. Joblib model saving and loading
6. FastAPI startup model loading
7. Pydantic input validation
8. POST /predict endpoint
9. Prediction and confidence
10. Model versioning

## Dataset
Breast Cancer Wisconsin dataset from Scikit-learn.

## Models
Logistic Regression, Decision Tree and Random Forest are compared.
The best model is selected using F1-score.

## Run
Install:
python -m pip install -r requirements.txt

Train:
python train_model.py

Clustering:
python clustering.py

Start API:
python -m uvicorn main:app --reload

## API Testing
Open http://127.0.0.1:8000/docs

Use POST /predict and provide exactly 30 numerical features.

## Outputs
- outputs/model_comparison.csv
- outputs/elbow_method.png
- models/best_model.joblib
- models/kmeans_model.joblib
