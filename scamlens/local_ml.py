"""Train and run the local text classifier using bundled synthetic examples."""

import csv
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

TRAINING_PATH = Path(__file__).resolve().parents[1] / "data" / "training_messages.csv"


def load_training_data() -> tuple[list[str], list[int]]:
    with TRAINING_PATH.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    return [row["message"] for row in rows], [int(row["label"]) for row in rows]


def train_model() -> Pipeline:
    messages, labels = load_training_data()
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
        ("classifier", LogisticRegression(random_state=0)),
    ])
    return model.fit(messages, labels)


def predict_phishing_score(model: Pipeline, message: str) -> float | None:
    message = message.strip()
    if not message:
        return None

    features = model.named_steps["tfidf"].transform([message])
    if features.nnz == 0:
        return None
    phishing_index = list(model.classes_).index(1)
    return float(model.named_steps["classifier"].predict_proba(features)[0, phishing_index])
