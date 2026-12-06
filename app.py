"""Streamlit interface for ScamLens."""

import streamlit as st

from scamlens.coordinator import analyze
from scamlens.llm import analyze_with_llm
from scamlens.local_ml import predict_phishing_score, train_model


@st.cache_resource
def get_local_model():
    return train_model()


st.set_page_config(page_title="ScamLens", page_icon="🛡️", layout="wide")

st.title("🛡️ ScamLens")
st.caption("Explainable scam-risk support — not a guarantee of legitimacy or fraud")

with st.expander("Privacy and safety", expanded=False):
    st.write("The pasted text is processed locally for rule checks, local ML and URL structure checks. ScamLens does not visit, crawl, or fetch suspicious links.")
    st.write("If API analysis is enabled, the message is sent to the configured API. Do not paste passwords or private personal data.")

message = st.text_area("Paste a message to analyze", height=180, placeholder="Paste an email or text message here…")
mode = st.radio("Text analysis mode", ("Rules only", "Local ML analysis", "Optional API analysis"))

if st.button("Analyze message", type="primary"):
    if not message.strip():
        st.warning("Enter a message first.")
    else:
        ai_result = analyze_with_llm(message) if mode == "Optional API analysis" else None
        report = analyze(message, ai_result)

        risk_colors = {"High": "red", "Medium": "orange", "Low": "green", "Unknown": "gray"}
        risk_label = "Rule and URL risk level" if mode == "Local ML analysis" else "Risk level"
        st.markdown(f"### {risk_label}: :{risk_colors[report['risk']]}[{report['risk']}]")
        st.progress(min(report["rule_score"] / 12, 1.0), text=f"Rule and URL score: {report['rule_score']}")

        if mode == "Local ML analysis":
            st.subheader("Local ML prediction")
            try:
                score = predict_phishing_score(get_local_model(), message)
            except (OSError, ValueError, KeyError):
                st.warning("Local ML is unavailable. The rule and URL results are still shown.")
            else:
                if score is None:
                    st.info("Unknown. The message contains no terms recognized by the local model.")
                else:
                    label = "Phishing" if score >= 0.5 else "Legitimate"
                    st.write(f"Predicted class: **{label}**")
                    st.write(f"Phishing model score: {score:.1%}")
                    st.caption("Trained on synthetic messages. The score is not a verified probability of fraud.")
        elif ai_result:
            if ai_result["status"] == "available":
                st.success("AI analysis available")
                st.write(f"AI uncertainty: {ai_result.get('uncertainty', 'Not provided')}")
            else:
                st.warning("Fallback result used — AI analysis is unavailable")
                st.write(ai_result["reason"])
        else:
            st.info("Rule-based analysis with static URL inspection")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Evidence")
            for item in report["evidence"]:
                st.write("• " + item)
        with col2:
            st.subheader("Safety recommendations")
            for item in report["recommendations"]:
                st.write("• " + item)

        if report["urls"]:
            st.subheader("URL structure inspection")
            for url in report["urls"]:
                st.code(url["url"])
                st.write("Host:", url["host"] or "Not recognized")
                st.write("Static warning score:", url["score"])
