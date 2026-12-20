import re
from pathlib import Path

import pytest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from streamlit import cache_resource
from streamlit.testing.v1 import AppTest

from evaluation import CASES, run_evaluation
from scamlens.local_ml import load_training_data, predict_phishing_score, train_model


@pytest.fixture(scope="module")
def model():
    return train_model()


def test_training_data_is_balanced_and_separate_from_evaluation():
    def normalize(message):
        return re.findall(r"\w+", message.casefold())

    messages, labels = load_training_data()
    training = {tuple(normalize(message)) for message in messages}
    evaluation = {tuple(normalize(message)) for message, _ in CASES}
    assert len(training) == len(messages)
    assert training.isdisjoint(evaluation)
    assert labels.count(0) == labels.count(1) > 0


def test_training_fits_tfidf_and_logistic_regression(model):
    vectorizer = model.named_steps["tfidf"]
    classifier = model.named_steps["classifier"]
    assert isinstance(vectorizer, TfidfVectorizer)
    assert isinstance(classifier, LogisticRegression)
    assert classifier.classes_.tolist() == [0, 1]
    assert classifier.coef_.shape[1] == len(vectorizer.vocabulary_)


def test_inference_scores_both_classes_and_handles_unknown(model):
    assert 0.5 <= predict_phishing_score(model, "Verify your password or send your OTP to unlock your account.") <= 1
    assert 0 <= predict_phishing_score(model, "Thanks for bringing the slides to the rehearsal room.") < 0.5
    assert predict_phishing_score(model, "   ") is None
    assert predict_phishing_score(model, "zzqxjv") is None


def test_streamlit_local_ml_preserves_url_inspection(monkeypatch):
    def unexpected_api_call(_message):
        pytest.fail("Local ML mode called the optional API")

    monkeypatch.setattr("scamlens.llm.analyze_with_llm", unexpected_api_call)
    app = AppTest.from_file(
    Path(__file__).resolve().parents[1] / "app.py"
).run()
    assert app.radio[0].value == "Rules only"
    app.radio[0].set_value("Local ML analysis")
    app.text_area[0].set_value("Verify your password immediately at http://192.0.2.10/login")
    app.button[0].click().run()
    assert not app.exception
    assert any("Predicted class: **Phishing**" in item.value for item in app.markdown)
    assert any("Rule and URL risk level" in item.value for item in app.markdown)
    assert app.code[0].value == "http://192.0.2.10/login"


def test_streamlit_keeps_rule_report_when_training_data_is_missing(monkeypatch):
    def missing_training_data():
        raise FileNotFoundError

    cache_resource.clear()
    monkeypatch.setattr("scamlens.local_ml.train_model", missing_training_data)
    app = AppTest.from_file(
    Path(__file__).resolve().parents[1] / "app.py"
).run()
    app.radio[0].set_value("Local ML analysis")
    app.text_area[0].set_value("Verify your password at http://192.0.2.10/login")
    app.button[0].click().run()
    assert not app.exception
    assert any("Local ML is unavailable" in item.value for item in app.warning)
    assert app.code[0].value == "http://192.0.2.10/login"


def test_evaluation_scores_two_approaches_on_all_40_cases():
    results = run_evaluation()
    assert results["cases"] == 40
    assert results["rules_and_urls"]["confusion_matrix"] == [[22, 0], [6, 12]]
    assert sum(map(sum, results["local_ml"]["confusion_matrix"])) == 40
