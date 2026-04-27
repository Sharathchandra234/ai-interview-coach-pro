import streamlit as st
import pandas as pd
import plotly.express as px
import random
import time

st.set_page_config(page_title="AI Interview Coach Pro++", layout="wide")

st.title("🎤 AI Interview Coach Pro++")

st.markdown("Advanced mock interview platform with analytics and readiness scoring.")

mode = st.selectbox(
    "Interview Mode",
    ["Technical Round", "HR Round"]
)

role = st.selectbox(
    "Target Role",
    ["AI Engineer", "Data Analyst", "Python Developer", "ML Engineer"]
)

technical_questions = {
    "AI Engineer": [
        "Explain supervised vs unsupervised learning.",
        "What is overfitting?",
        "How do you deploy ML models?"
    ],
    "Data Analyst": [
        "Explain SQL JOIN types.",
        "How do you clean dirty data?",
        "What is a KPI?"
    ],
    "Python Developer": [
        "Explain decorators.",
        "What is OOP in Python?",
        "How do REST APIs work?"
    ],
    "ML Engineer": [
        "What is bias vs variance?",
        "Explain cross-validation.",
        "What is gradient descent?"
    ]
}

hr_questions = [
    "Tell me about yourself.",
    "Why should we hire you?",
    "Describe a challenge you solved.",
    "What are your strengths and weaknesses?"
]

if st.button("🎲 Random Question"):
    st.session_state["randomize"] = True

if mode == "Technical Round":
    q_list = technical_questions[role]
else:
    q_list = hr_questions

if st.session_state.get("randomize", False):
    selected_q = random.choice(q_list)
    st.session_state["randomize"] = False
else:
    selected_q = st.selectbox("Interview Question", q_list)

st.info(selected_q)

answer = st.text_area("Type Your Answer")

if st.button("Evaluate Answer"):

    words = len(answer.split())

    relevance = min(words * 2, 100)
    clarity = 85 if "." in answer else 55
    confidence = 90 if len(answer) > 120 else 65
    depth = 85 if any(k in answer.lower() for k in ["data","python","model","sql","example","project"]) else 55
    communication = 85 if words > 40 else 60

    final_score = int((relevance + clarity + confidence + depth + communication) / 5)

    if final_score >= 80:
        readiness = "Excellent"
    elif final_score >= 60:
        readiness = "Good"
    elif final_score >= 40:
        readiness = "Average"
    else:
        readiness = "Needs Improvement"

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🎯 Final Score", f"{final_score}/100")
    c2.metric("📌 Readiness", readiness)
    c3.metric("📝 Word Count", words)
    c4.metric("🎤 Confidence", confidence)

    st.progress(final_score / 100)

    chart_df = pd.DataFrame({
        "Metric": ["Relevance","Clarity","Confidence","Depth","Communication"],
        "Score": [relevance, clarity, confidence, depth, communication]
    })

    fig = px.bar(
        chart_df,
        x="Metric",
        y="Score",
        title="Interview Performance Breakdown"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("💡 Final Suggestions")

    tips = []

    if words < 40:
        tips.append("Expand your answer with more structured details.")
    if "example" not in answer.lower():
        tips.append("Add practical examples from projects or academics.")
    if "." not in answer:
        tips.append("Use complete sentences for stronger communication.")
    if final_score > 80:
        tips.append("Excellent answer. Practice speaking confidently aloud.")
    if final_score < 60:
        tips.append("Practice STAR method: Situation, Task, Action, Result.")

    for tip in tips:
        st.write("•", tip)

else:
    st.info("Choose mode, answer question, then evaluate.")