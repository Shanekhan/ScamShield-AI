# 🛡️ ScamShield AI
### Think Before You Click.

An intelligent SMS spam detection application powered by Natural Language Processing (NLP) and Machine Learning.

<p align="center">
  <a href="https://scamshield-pro.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Open Live App">
  </a>
</p>

<p align="center">
  <b>🚀 Live Demo:</b>
  <a href="https://scamshield-pro.streamlit.app/">ScamShield AI – Try the Application</a>
</p>

---

## 📌 Overview

ScamShield AI is an NLP-based application designed to identify potentially suspicious SMS messages and classify them as **Spam** or **Legitimate (Ham)**.

The application uses text preprocessing, TF-IDF feature extraction, and a Multinomial Naive Bayes classifier to analyze message patterns and generate predictions.

Its goal is to help users recognize potentially misleading messages and make more informed decisions before interacting with suspicious content.

## ✨ Key Features

- **SMS Classification:** Classifies messages as Spam or Legitimate.
- **NLP Processing:** Cleans and transforms raw text into numerical features.
- **Spam Probability:** Displays the model's estimated spam probability.
- **Suspicious Keyword Detection:** Identifies predefined potentially risky terms.
- **Interactive Interface:** Simple and accessible Streamlit application.
- **Prediction History:** Displays recent message analyses.
- **Analytics:** Summarizes analyzed, spam and legitimate messages.

## 🧠 Machine Learning Architecture

ScamShield AI follows a lightweight NLP pipeline:

1. **Text Preprocessing:** Lowercasing, URL normalization and removal of unnecessary characters.
2. **Feature Extraction:** TF-IDF converts text into numerical representations.
3. **Model Training:** Multinomial Naive Bayes learns patterns from labeled SMS messages.
4. **Prediction:** Classifies unseen messages into Spam or Ham.
5. **Evaluation:** Measures performance using classification metrics and a confusion matrix.

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas & NumPy | Data processing |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification |
| Matplotlib & Seaborn | Data visualization |
| Streamlit | Interactive web application |
| Joblib | Model serialization |
| Google Colab | Model development and training |

## 📊 Dataset

**UCI SMS Spam Collection Dataset**

The project uses the publicly available SMS Spam Collection dataset containing 5,574 labeled SMS messages.

- `ham`: Legitimate messages
- `spam`: Spam messages

Dataset source:

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## 📈 Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

Actual evaluation results are generated from the held-out test dataset in the training notebook.

## 🖥️ Application Preview

Try the live application:

**https://scamshield-pro.streamlit.app/**

Users can paste an SMS message, run the analysis and review the classification results through an interactive interface.

## 📂 Project Structure

```text
ScamShield-AI/
│
├── app.py
├── scamshield_model.pkl
├── ScamShield_AI_Model.ipynb
├── requirements.txt
└── README.md
```

## ⚙️ Run Locally

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ScamShield-AI.git
```

Navigate to the project:

```bash
cd ScamShield-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and connected to GitHub for application updates.

Live application:

https://scamshield-pro.streamlit.app/

## ⚠️ Limitations

- The model is trained on an English SMS dataset.
- It may not reliably identify modern phishing, banking fraud, WhatsApp scams or Urdu messages.
- Suspicious keyword indicators are rule-based hints and are not explanations of the model's internal decisions.
- A legitimate prediction does not guarantee that a message is safe.
- Model confidence should not be interpreted as a guarantee of correctness.

ScamShield AI is an experimental educational project and should not replace professional security tools.

## 🔮 Future Improvements

- Multilingual scam detection, including Urdu.
- Improved classification using advanced NLP models.
- Phishing URL analysis.
- Explainable AI techniques.
- Larger and more recent scam-message datasets.
- Improved detection of financial and impersonation scams.

## 👩‍💻 Author

**Shanzay Khan**

Data Science & AI/ML Learner

- GitHub: https://github.com/Shanekhan
- LinkedIn: https://www.linkedin.com/in/shanzaykhan

---

<p align="center">
  Built with Python, Natural Language Processing & Machine Learning.
  <br>
  <b>ScamShield AI — Think Before You Click.</b>
</p>
