# DAY 12 - NLP Basics & Text Classification

## Objective
Build an SMS spam classifier using TF-IDF and Multinomial Naive Bayes.

## Concepts
1. Natural Language Processing (NLP)
2. Lowercasing and punctuation removal
3. Stop-word removal and tokenization
4. Bag of Words and TF-IDF
5. Naive Bayes and Logistic Regression
6. Sentiment analysis and spam detection
7. Precision, Recall and F1-score
8. Word embeddings and Transformers (concepts)

## Setup
Install:
pip install -r requirements.txt

## Train the model
python train_model.py

The script downloads the public SMS Spam Collection dataset,
trains the model and saves evaluation metrics.

## Start FastAPI
uvicorn main:app --reload

## API documentation
http://127.0.0.1:8000/docs

## Endpoint
POST /classify-text

Example input:
{
    "text": "Congratulations! You won a free prize. Call now!"
}

## Features
- SMS spam detection
- TF-IDF vectorization
- Naive Bayes classification
- Precision and recall evaluation
- FastAPI text classification
- Basic chatbot complaint tagging
