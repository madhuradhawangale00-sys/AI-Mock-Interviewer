import streamlit as st

from app_theme import apply_theme


st.set_page_config(page_title="Try Demo | AI Interviewer", page_icon="🎤")
apply_theme("Demo Interview")

st.title("Try the Demo")
st.caption("A short public demo with 3 fixed questions. No account or resume is required.")

questions = [
    "Tell me about yourself and what interests you about software development.",
    "Describe a project you worked on and your role in it.",
    "What is one challenge you faced and how did you handle it?",
]

if "demo_index" not in st.session_state:
    st.session_state["demo_index"] = 0
    st.session_state["demo_answers"] = []

index = st.session_state["demo_index"]

if index >= len(questions):
    st.success("Demo complete")
    answered_words = sum(len(answer.split()) for answer in st.session_state["demo_answers"])
    score = min(100, 50 + answered_words)
    st.metric("Demo practice score", f"{score}/100")
    st.caption("This is a lightweight demo score, not a full AI interview evaluation.")
    if st.button("Try Again"):
        st.session_state["demo_index"] = 0
        st.session_state["demo_answers"] = []
        st.rerun()
else:
    st.progress(index / len(questions), text=f"Question {index + 1} of {len(questions)}")
    st.subheader(f"Question {index + 1}")
    st.write(questions[index])
    answer = st.text_area("Your answer", height=180, key=f"demo_answer_{index}")
    if st.button("Submit Answer", type="primary"):
        if len(answer.strip()) < 10:
            st.error("Please enter a more complete answer (at least 10 characters).")
        else:
            st.session_state["demo_answers"].append(answer.strip())
            st.session_state["demo_index"] = index + 1
            st.rerun()

st.page_link("app.py", label="Back to landing page")
