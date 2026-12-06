# ScamLens — AI-Powered Scam Detection Assistant

**Course:** CSS4007 Final Project (Narxoz University)  
**Status:** December 6 code-freeze candidate

## About
ScamLens helps people examine potentially fraudulent messages and suspicious links. It combines transparent deterministic checks with optional local ML or API-based text analysis. The result is a Low, Medium, or High risk level with evidence and safe actions.

**ScamLens is decision support, not a guarantee that a message or URL is legitimate or fraudulent.**

## MVP features
- Streamlit message input and analysis button
- Rule checks for urgency, credential requests, rewards, impersonation, fees, remote access and contact moves
- Static URL parsing for IP addresses, unusual hosts, long URLs, non-standard ports and other warning signals
- Evidence and independently actionable safety recommendations
- Local ML analysis using a scikit-learn text classifier
- Optional AI analysis using an OpenAI-compatible API
- Explicit fallback status when no key is configured or the API fails
- No storage of user messages by default

## Safety
- ScamLens never opens, crawls, fetches or previews suspicious URLs.
- URL checks only inspect strings locally.
- API analysis is disabled unless the user enables it.
- API use sends the pasted message to the configured endpoint; never paste passwords or private data.
- Keep real keys in environment variables and never commit `.env`.

## Setup
From the repository root, use Python 3.11 or newer and a package index that provides the dependencies in `requirements.txt`. The commands below use a new `.venv` directory.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

**Installation verification.** The December 6 implementation session and freeze review both tried installing into fresh Python 3.11 virtual environments. In both attempts, pip reported `No matching distribution found for streamlit<2,>=1.32` from its configured package index. A clean installation remains unverified. The tests, evaluation and Streamlit app check ran in an existing Python 3.11.16 environment with Streamlit 1.39.0, scikit-learn 1.5.2, pytest 8.4.2, NumPy 2.1.3 and SciPy 1.17.1. The requirements specify version ranges, so resolved versions can vary. If a fresh setup fails at the same step, check package-index access before rerunning the install and the verification commands below. [Freeze review record](agent-logs/2026-12-06-codex-freeze-review.md)

Select **Rules only**, **Local ML analysis**, or **Optional API analysis**, then click **Analyze message**. Every mode shows rule evidence and inspects URL strings. Local ML trains once per Streamlit process on first use and keeps the trained pipeline in memory. Its prediction and score appear beside the rule and URL risk result. User input is used for inference only. If training fails, the app still shows the rule and URL result.

Optional API variables:

```bash
SCAMLENS_API_KEY=your_key
SCAMLENS_API_URL=https://api.openai.com/v1/chat/completions
SCAMLENS_MODEL=gpt-4o-mini
```

`OPENAI_API_KEY` is also accepted. `.env` loading is not performed automatically; export variables in the shell or configure them in the deployment environment.

## Tests and evaluation
```bash
python -m pytest -q
python evaluation.py
```

The December 6 freeze review reported 16 passing tests and three SciPy deprecation warnings from scikit-learn's optimizer. The tests cover training, inference, Streamlit integration, URL inspection, rules, coordination and API fallback.

The model learns word and two-word TF-IDF features, then fits logistic regression on 48 synthetic English messages (24 phishing, 24 legitimate) from [training_messages.csv](data/training_messages.csv). The training code reads only that file. The original 40 manually labeled evaluation cases remain in [evaluation.py](evaluation.py) and are used only for inference and scoring. Phishing is the positive class.

The baseline marks Medium or High risk as positive, using rules and URL structure. The text-only classifier marks scores of 0.50 or above as positive. Blank or out-of-vocabulary input is shown as Unknown in the app and counted as negative for binary evaluation, with the unknown count reported separately.

### December 6 evaluation

| Approach | Accuracy | Precision | Recall | F1 | TN | FP | FN | TP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rules + static URL inspection | 0.8500 | 1.0000 | 0.6667 | 0.8000 | 22 | 0 | 6 | 12 |
| Local ML text classifier | 0.8500 | 0.7500 | 1.0000 | 0.8571 | 16 | 6 | 0 | 18 |

Confusion matrices use actual classes as rows and predicted classes as columns, with legitimate first and phishing second. Local ML returned zero unknowns. It caught all 18 phishing cases and flagged six legitimate messages, including a library reminder and a recipe request. The baseline caught 12 phishing cases with zero false alarms.

## Known limitations
- Static URL checks cannot prove whether a domain is malicious or safe.
- Keyword rules can miss novel wording and can false-positive ordinary urgency.
- The small synthetic English training set and fixed evaluation set leave real-world accuracy, multilingual performance and score calibration unverified. Familiar words in an ordinary message can trigger a false positive.
- Optional AI responses can be unavailable or imperfect and are treated defensively.
- No live reputation, registration, certificate or page-content checks are included.

## Repository documents
- [`PLAN.md`](PLAN.md) — scope and milestones
- [`AGENTS.md`](AGENTS.md) — coding and safety instructions
- [`DECISIONS.md`](DECISIONS.md) — product and engineering decisions
- [`REFLECTION.md`](REFLECTION.md) — project facts and individual reflection prompts
- [`agent-logs/`](agent-logs) — authentic agent-session records

## Team
To be completed by the registered team members. Every member is responsible for code they commit and should be able to explain their contribution.
