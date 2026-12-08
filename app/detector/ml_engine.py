
import joblib
import pandas as pd

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report


MODEL_DIR = Path(__file__).resolve().parents[2] / "data" / "models"

MODEL_PATH = MODEL_DIR / "phishing_model.pkl"
VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.pkl"


class PhishingMLDetector:

    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            stop_words="english"
        )

        self.model = LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        )

    def train(self, texts, labels):

        if len(texts) != len(labels):
            raise ValueError("Texts and labels must have equal length.")

        if len(set(labels)) < 2:
            raise ValueError("Training requires at least two classes.")

        X_train, X_test, y_train, y_test = train_test_split(
            texts,
            labels,
            test_size=0.20,
            random_state=42,
            stratify=labels
        )

        X_train_vectorized = self.vectorizer.fit_transform(X_train)

        X_test_vectorized = self.vectorizer.transform(X_test)

        self.model.fit(X_train_vectorized, y_train)

        predictions = self.model.predict(X_test_vectorized)

        accuracy = accuracy_score(y_test, predictions)

        report = classification_report(
            y_test,
            predictions,
            zero_division=0
        )

        return {
            "accuracy": round(accuracy * 100, 2),
            "classification_report": report
        }

    def save_model(self):

        MODEL_DIR.mkdir(parents=True, exist_ok=True)

        joblib.dump(self.model, MODEL_PATH)

        joblib.dump(self.vectorizer, VECTORIZER_PATH)

    def load_model(self):

        if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. Train the model first."
            )

        self.model = joblib.load(MODEL_PATH)

        self.vectorizer = joblib.load(VECTORIZER_PATH)

    def predict(self, email_text):

        if not hasattr(self.model, "classes_"):
            raise RuntimeError("Model must be trained or loaded first.")

        email_vector = self.vectorizer.transform([email_text])

        prediction = self.model.predict(email_vector)[0]

        probabilities = self.model.predict_proba(email_vector)[0]

        classes = list(self.model.classes_)

        phishing_index = classes.index(1)

        phishing_probability = probabilities[phishing_index] * 100

        return {
            "prediction": (
                "Phishing" if prediction == 1 else "Legitimate"
            ),
            "phishing_probability": round(
                phishing_probability, 2
            )
        }
