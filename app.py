import streamlit as st
from agents import generate_question, evaluate_answer

st.set_page_config(
    page_title="AI Interview Simulator",
    layout="wide"
)

st.title("🎯 AI Interview Simulator")

role = st.selectbox(
    "Select Role",
    [
        "Python Developer",
        "Data Scientist",
        "Machine Learning Engineer",
        "Frontend Developer"
    ]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

if "question" not in st.session_state:
    st.session_state.question = ""

if st.button("Generate Question"):

    st.session_state.question = generate_question(
        role,
        difficulty
    )

if st.session_state.question:

    st.subheader("Interview Question")

    st.write(st.session_state.question)

    answer = st.text_area(
        "Your Answer",
        height=200
    )

    if st.button("Evaluate Answer"):

        with st.spinner("Evaluating..."):

            result = evaluate_answer(
                role,
                st.session_state.question,
                answer
            )

        st.subheader("Feedback")

        st.write(result)