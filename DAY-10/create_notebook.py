import json

notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Day 10 - Machine Learning II: Classification & Model Evaluation\n",
                "This notebook covers classification, three classifiers, KNN, model evaluation, cross-validation and GridSearchCV."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "exec(compile(open('classification_analysis.py', encoding='utf-8').read(), 'classification_analysis.py', 'exec'))"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

with open("classification_analysis.ipynb", "w", encoding="utf-8") as file:
    json.dump(notebook, file, indent=2)

print("Jupyter Notebook created successfully!")
