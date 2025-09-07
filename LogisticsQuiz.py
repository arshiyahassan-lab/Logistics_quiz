import streamlit as st
import random
from datetime import date

# --- Define the quiz questions and answers ---
quiz_questions = [
    {
        "question": "What does 'LIFO' stand for in inventory management?",
        "options": ["Last In, First Out", "Last In, Final Order", "Least In, First Out", "Least In, Final Order"],
        "answer": "Last In, First Out"
    },
    {
        "question": "Which of the following is a primary responsibility of logistics management?",
        "options": ["Product advertising", "Demand forecasting", "Transportation management", "Product packaging"],
        "answer": "Transportation management"
    },
    {
        "question": "What is the primary goal of logistics management?",
        "options": ["Maximizing profit", "Minimizing lead time", "Reducing customer complaints", "Optimizing supply chain operations"],
        "answer": "Optimizing supply chain operations"
    },
    {
        "question": "Which component of logistics management involves handling the return and disposal of products?",
        "options": ["Transportation", "Order processing", "Distribution", "Reverse logistics"],
        "answer": "Reverse logistics"
    },
    {
        "question": "Which of the following is not a component of logistics management?",
        "options": ["Product design", "Inventory management", "Marketing strategy", "Human resources management"],
        "answer": "Marketing strategy"
    }
]

# --- Shuffle questions daily ---
today_seed = int(date.today().strftime("%Y%m%d"))
random.seed(today_seed)
random.shuffle(quiz_questions)

# --- Initialize session state ---
if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(quiz_questions)

st.title("📦 Daily Logistics Quiz")
st.write(f"**Date:** {date.today().strftime('%B %d, %Y')}")

# --- Display questions ---
for idx, q in enumerate(quiz_questions):
    st.subheader(f"Q{idx+1}: {q['question']}")
    st.session_state.answers[idx] = st.radio(
        "Choose an answer:",
        options=q["options"],
        index=q["options"].index(st.session_state.answers[idx]) if st.session_state.answers[idx] else 0,
        key=f"q{idx}"
    )

# --- Submit button and scoring ---
if st.button("Submit Quiz"):
    score = 0
    for idx, q in enumerate(quiz_questions):
        if st.session_state.answers[idx] == q["answer"]:
            score += 1
    st.success(f"You scored {score} out of {len(quiz_questions)}!")
