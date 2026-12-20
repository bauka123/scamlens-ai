# CSS4007 project reflection

## Project and agent delegation

ScamLens helps users assess suspicious messages. It shows rule-based evidence, safety advice and structural URL warnings without visiting the destinations. Users can select a local ML prediction or opt in to API analysis. The local classifier uses word and two-word TF-IDF features and logistic regression trained on 48 synthetic English messages.

The November checkpoint covered the first working Streamlit app, rules, URL inspection, the optional API path and baseline evaluation. The project began with GitHub Copilot Agent and switched to Codex for the December 6 freeze. The team delegated the local classifier, integration, tests and evaluation to Codex while keeping the 40 labeled cases fixed and requiring URL inspection to stay local. For the freeze review, the team asked Codex to rerun the checks, preserve the historical records and leave release actions for team review. The students’ own delegation choices and contributions belong in the individual sections below. [Agent session records](agent-logs)

## Mistakes, debugging and lessons learned

At the November checkpoint, a coordinator test expected High risk for a message with an IPv4 link and got Medium. Direct inspection showed the extractor had skipped the link. Extending the extraction pattern to recognize IP literals fixed the test. In December, the first Codex test run had one failure. A test simulating missing training data reused a cached Streamlit model. Clearing the resource cache before that simulation exercised the fallback and the suite passed. These failures showed the value of checking the intermediate evidence and controlling shared state in tests. A fresh dependency install remained unverified even though the installed Python environment passed the suite. [Decision log](DECISIONS.md)On December 20, a fresh dependency installation was completed
using Python 3.13.9. After correcting the Streamlit test paths,
all 16 automated tests passed successfully.

## Results and future improvements

Both approaches achieved 85% accuracy on the fixed evaluation set. The rule baseline found 12 of 18 phishing cases and raised no false alarms. Local ML found all 18 and flagged six legitimate messages. Looking at precision and recall exposed a difference that accuracy alone concealed. Future work could add independently labeled, more varied emails and messages, especially legitimate requests that resemble phishing and examples in other languages. A separate validation set could guide score thresholds. A small user study could check whether people understand the evidence and know what to do next. [Evaluation method and results](README.md#tests-and-evaluation)

## Student 1 — [Turebek Bauyrzhan]

###  Personal Reflection

My main responsibility was setting up the GitHub repository, configuring the development environment, coordinating AI-assisted development, and verifying the application's functionality.

I started by preparing the repository structure and project documentation. I used GitHub Copilot Agent to develop the first working version of ScamLens. After implementation, I launched the Streamlit application and manually tested it with suspicious and legitimate messages. The application correctly classified both of my initial test examples.

Later, I switched to Codex to extend the project with a local machine learning classifier. I reviewed the reported evaluation results and compared the rule-based and ML approaches.

One important lesson was that AI-generated code still requires human verification. During development, the coding agent encountered a URL extraction issue, which was identified through automated testing and corrected.

I also learned that accuracy alone does not describe the quality of a classifier. Our ML model achieved 85% accuracy but produced six false positives.

In the future, I would start evaluation earlier, test with more diverse messages, and organize team contributions more consistently.

## Student 2 —  Nuray Mauayeva

### Personal Reflection

**My contributions:** 

The additional testing of ScamLens included ten synthetic messages: five phishing messages and five legitimate messages. The local ML model correctly classified nine out of ten messages, achieving 90% accuracy, 83.33% precision, 100% recall and 90.91% F1-score.

One important finding was a false positive. The model classified a legitimate password reminder as phishing. This demonstrates that the model may recognize suspicious words without fully understanding the context.

**My reflection:** 

During additional testing, the project encountered Python compatibility and Streamlit file path problems. After correcting the development environment and test paths, all 16 automated tests passed successfully.

The evaluation demonstrates that AI-generated code and machine learning predictions require human verification. High recall does not necessarily mean that every prediction is correct.

In the future, I would recommend using more diverse training messages, testing more legitimate security notifications, and improving the evaluation process to reduce false positives.

**Supporting evidence:**

- [Additional evaluation script](scripts/extra_evaluation.py)
- [Additional testing report](TESTING_REPORT_MEMBER2.md)
- [Automated tests](tests/test_local_ml.py)
- [Pull Request #1](https://github.com/bauka123/scamlens-ai/pull/1)
- [Pull Request #2](https://github.com/bauka123/scamlens-ai/pull/2)
