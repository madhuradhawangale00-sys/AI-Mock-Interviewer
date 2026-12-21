import time
import streamlit as st
st.set_page_config(page_title="Results", page_icon="📊")
from services.auth_guard import require_login

require_login()
from app_theme import apply_theme
from services.scoring_service import final_score
from services.report_service import generate_summary

apply_theme("Performance Report")
st.title("Interview Results")

records = st.session_state.get("answer_records", [])
duration = max(0, int(time.time() - st.session_state.get("interview_started_at", time.time())))
mode = st.session_state.get("interview_mode", "Text")

st.write(f"**Candidate:** {st.session_state.get('candidate_name', 'Unknown')}")
st.write(f"**Target role:** {st.session_state.get('target_role', 'Unknown')}  |  **Mode:** {mode}")
st.write(f"**Duration:** {duration // 60}m {duration % 60}s  |  "
         f"**Status:** {'Completed' if st.session_state.get('interview_completed') else 'Ended early'}")

scores = [r["score"] for r in records]
score = final_score(scores)
st.metric("Overall score", f"{score:.1f}/100")

if not records:
    st.info("No answers were attempted.")
else:
    st.subheader("Answers and feedback")
    for i, record in enumerate(records, 1):
        with st.expander(f"Question {i}: {record['question']}"):
            st.write(f"**Answer:** {record['answer']}")
            st.write(f"**Score:** {record['score']}/10")
            st.write(f"**Feedback:** {record['feedback']}")

    st.subheader("Performance summary")
    report = generate_summary(
        st.session_state.get("candidate_name", "Candidate"),
        st.session_state.get("target_role", "Role"),
        records,
    )
    st.write(report.get("summary", ""))
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Strengths**")
        for item in report.get("strengths", []):
            st.write("- " + item)
    with c2:
        st.markdown("**Improvement areas**")
        for item in report.get("improvements", []):
            st.write("- " + item)

st.caption("This LLM-generated practice score is an estimate and may contain errors.")
if st.button("Restart Interview", type="primary"):
    for key in ["text_questions", "text_index", "answer_records", "resume_analysis", "resume_text",
                "interview_started_at", "interview_completed"]:
        st.session_state.pop(key, None)
    st.switch_page("pages/1_Candidate_Details.py")

