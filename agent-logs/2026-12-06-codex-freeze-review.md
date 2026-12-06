# Codex session — CSS4007 freeze review

**Date:** 2026-12-06
**Scope:** Follow-up review after the local ML implementation.

Codex reviewed the plan, repository instructions, decisions, setup instructions, pending code, training data, tests and two existing session records. It revised the shared reflection and left both students' personal sections as placeholders. It updated setup documentation with the failed clean installation attempts and versions observed in the working Python environment.

## Tests and evaluation

`/opt/anaconda3/envs/knewit/bin/python --version` returned `Python 3.11.16`. Running `/opt/anaconda3/envs/knewit/bin/python -m pytest -q` returned `16 passed, 3 warnings in 2.15s`. The warnings were SciPy deprecations for the `disp` and `iprint` L-BFGS-B options used by scikit-learn. The interpreter had Streamlit 1.39.0, pytest 8.4.2, scikit-learn 1.5.2, NumPy 2.1.3 and SciPy 1.17.1.

`/opt/anaconda3/envs/knewit/bin/python evaluation.py` returned the following.

```text
{'cases': 40,
 'rules_and_urls': {'accuracy': 0.85,
                    'precision': 1.0,
                    'recall': 0.6666666666666666,
                    'f1': 0.8,
                    'confusion_matrix': [[22, 0], [6, 12]]},
 'local_ml': {'accuracy': 0.85,
              'precision': 0.75,
              'recall': 1.0,
              'f1': 0.8571428571428571,
              'confusion_matrix': [[16, 6], [0, 18]],
              'unknown_count': 0}}
```

A separate Streamlit `AppTest` run selected Local ML analysis and submitted a synthetic message containing the documentation address `192.0.2.10`. The URL was passed as text. Selected output follows.

```text
### Rule and URL risk level: :red[High]
Predicted class: **Phishing**
Phishing model score: 55.3%
• Credential or payment request: “Verify your password immediately at http”
• URL http://192.0.2.10/login: URL uses an IP address instead of a named domain
Sections: ['Local ML prediction', 'Evidence', 'Safety recommendations', 'URL structure inspection']
```

The check used Streamlit's app test runner and made no live provider calls.

## Clean installation

Codex used `mktemp -d /tmp/scamlens-review.XXXXXX` and created a new virtual environment there with `/opt/anaconda3/envs/knewit/bin/python -m venv`. Running `"$review_venv/bin/python" -m pip --disable-pip-version-check --no-cache-dir install --retries 0 --timeout 5 -r requirements.txt` exited with status 1.

```text
ERROR: Could not find a version that satisfies the requirement streamlit<2,>=1.32 (from versions: none)
ERROR: No matching distribution found for streamlit<2,>=1.32
```

The package index did not supply a matching Streamlit distribution during this attempt. Clean installation remains unverified.

## Repository checks

Codex inspected `git status --short --branch` and the pending diff, checked tracked and non-ignored untracked files for environment paths and common credential patterns, and confirmed that `.env.example` has an empty API key field. `git check-ignore .env .env.local .venv/bin/python .streamlit/secrets.toml` listed all four paths. The existing records were preserved and the review left the changes in the working tree.
