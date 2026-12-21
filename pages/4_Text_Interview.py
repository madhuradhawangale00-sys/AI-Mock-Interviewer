import time
import streamlit as st
st.set_page_config(page_title="Text Interview", page_icon="💬")
from services.auth_guard import require_login

require_login()
from app_theme import apply_theme
from services.question_generator import generate_questions
from services.answer_evaluator import evaluate_answer

apply_theme("Text Interview")
st.title("Text Interview")

if not st.session_state.get("resume_analysis"):
    st.info("Complete resume analysis before starting.")
    st.stop()

if "text_questions" not in st.session_state:
    st.session_state["text_questions"] = generate_questions(
        st.session_state["target_role"], st.session_state["resume_analysis"], 8
    )
    st.session_state["text_index"] = 0
    st.session_state["answer_records"] = []
    st.session_state["interview_started_at"] = time.time()

questions = st.session_state["text_questions"]
index = st.session_state["text_index"]

st.write(f"**Candidate:** {st.session_state['candidate_name']}  |  **Role:** {st.session_state['target_role']}")
st.progress((index) / len(questions), text=f"Question {min(index + 1, len(questions))} of {len(questions)}")

end = st.button("End Interview")
if end:
    st.session_state["interview_completed"] = False
    st.session_state["interview_mode"] = "Text"
    st.switch_page("pages/6_Results.py")

if index >= len(questions):
    st.session_state["interview_completed"] = True
    st.switch_page("pages/6_Results.py")

question = questions[index]
st.subheader(f"Question {index + 1}")
st.markdown(f"### {question}")
answer = st.text_area("Your answer", height=180, key=f"answer_{index}")

if st.button("Submit Answer", type="primary"):
    if not answer.strip():
        st.error("Please enter or record an answer.")
    else:
        with st.spinner("Evaluating answer..."):
            evaluation = evaluate_answer(question, answer, st.session_state["target_role"])
        record = {
            "question": question,
            "answer": answer,
            "score": evaluation.score,
            "feedback": evaluation.feedback,
            "strengths": evaluation.strengths,
            "improvements": evaluation.improvements,
        }
        st.session_state["answer_records"].append(record)
        st.session_state["text_index"] = index + 1
        st.rerun()

