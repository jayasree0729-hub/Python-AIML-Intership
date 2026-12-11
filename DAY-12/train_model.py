from pathlib import Path
import urllib.request
import zipfile
import pandas as pd
import json
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ARTIFACT_DIR = BASE_DIR / "artifacts"

DATA_DIR.mkdir(exist_ok=True)
ARTIFACT_DIR.mkdir(exist_ok=True)

ZIP_PATH = DATA_DIR / "sms_spam.zip"
DATA_PATH = DATA_DIR / "SMSSpamCollection"

URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"

print("DAY 12 - NLP TEXT CLASSIFICATION")
print("Downloading SMS Spam dataset...")

if not DATA_PATH.exists():
    urllib.request.urlretrieve(URL, ZIP_PATH)

    with zipfile.ZipFile(ZIP_PATH, "r") as archive:
        archive.extractall(DATA_DIR)

print("Dataset loaded successfully!")

df = pd.read_csv(
    DATA_PATH,
    sep="\t",
    header=None,
    names=["label", "text"],
    encoding="latin-1"
)

df = df.dropna()
df["label"] = df["label"].str.strip().str.lower()

print("\nDataset Preview:")
print(df.head())

print("\nDataset Information:")
print(df.shape)
print(df["label"].value_counts())

X = df["text"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        strip_accents="unicode",
        stop_words="english",
        ngram_range=(1, 2),
        max_features=30000
    )),
    ("classifier", MultinomialNB())
])

print("\nTraining model...")
model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, pos_label="spam", zero_division=0)
recall = recall_score(y_test, predictions, pos_label="spam", zero_division=0)
f1 = f1_score(y_test, predictions, pos_label="spam", zero_division=0)

print("\nMODEL EVALUATION")
print("--------------------------")
print("Accuracy:", round(accuracy, 4))
print("Spam Precision:", round(precision, 4))
print("Spam Recall:", round(recall, 4))
print("Spam F1-score:", round(f1, 4))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

joblib.dump(model, ARTIFACT_DIR / "spam_classifier.joblib")

metrics = {
    "accuracy": round(float(accuracy), 4),
    "spam_precision": round(float(precision), 4),
    "spam_recall": round(float(recall), 4),
    "spam_f1_score": round(float(f1), 4)
}

with open(ARTIFACT_DIR / "evaluation_metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)

print("\nModel saved successfully!")
print("Evaluation metrics saved successfully!")
print("DAY 12 TRAINING COMPLETED!")
