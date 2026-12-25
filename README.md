# ScamShield AI

An intelligent SMS spam detection application built using Natural Language Processing and Machine Learning.

## Overview

ScamShield AI analyzes SMS messages and classifies them as either Spam or Legitimate (Ham) using a trained Machine Learning model.

## Features

- SMS spam detection
- Text preprocessing using NLP
- TF-IDF feature extraction
- Multinomial Naive Bayes classification
- Prediction confidence scores
- Interactive Streamlit interface

## Tech Stack

- Python
- Pandas & NumPy
- Scikit-learn
- NLP (TF-IDF)
- Multinomial Naive Bayes
- Streamlit

## Dataset

UCI SMS Spam Collection Dataset

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## Model Evaluation

Model performance is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

## Project Structure

```text
ScamShield-AI/
├── app.py
├── scamshield_model.pkl
├── ScamShield_AI_Model.ipynb
├── requirements.txt
└── README.md
```

## Limitations

The initial model is trained on an English SMS dataset. Its predictions should not be treated as proof that a message is safe or fraudulent.

## Deployment

The application will be deployed using Streamlit Community Cloud.

## Author

Shanzay Khan
