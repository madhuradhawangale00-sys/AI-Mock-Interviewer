import streamlit as st
st.set_page_config(page_title="Resume Analysis", page_icon="📄")
from services.auth_guard import require_login

require_login()
from app_theme import apply_theme
from config.settings import MAX_UPLOAD_MB
from services.resume_service import extract_text, ResumeValidationError
from services.resume_analyzer import analyze_resume

apply_theme("Resume Analysis")
st.title("Resume Upload")

if not st.session_state.get("candidate_name") or not st.session_state.get("target_role"):
    st.info("Enter your candidate details first.")
    if st.button("Candidate Details"):
        st.switch_page("pages/1_Candidate_Details.py")
    st.stop()

st.write(f"**Candidate:** {st.session_state['candidate_name']}  |  **Target role:** {st.session_state['target_role']}")
st.caption("The resume is processed to personalise interview questions. Candidate resumes should not be retained indefinitely.")
consent = st.checkbox("I consent to processing this resume for my interview.")
upload = st.file_uploader("Upload resume PDF", type=["pdf"])

if st.button("Analyse Resume", type="primary", disabled=not consent or upload is None):
    try:
        with st.spinner("Extracting resume text..."):
            resume_text = extract_text(upload, MAX_UPLOAD_MB)
        st.session_state["resume_text"] = resume_text
        with st.spinner("Analysing resume with Groq..."):
            analysis = analyze_resume(resume_text, st.session_state["target_role"])
        st.session_state["resume_analysis"] = analysis
        st.session_state["resume_name"] = getattr(upload, "name", "")
        st.success("Resume analysed.")
    except ResumeValidationError as exc:
        st.error(str(exc))
    except Exception as exc:
        st.error(str(exc))

analysis = st.session_state.get("resume_analysis")
if analysis:
    st.subheader("Extracted resume summary")
    st.write(f"**Skills:** {', '.join(analysis.skills) or 'None detected'}")
    st.write(f"**Education:** {', '.join(analysis.education) or 'None detected'}")
    st.write(f"**Interview topics:** {', '.join(analysis.interview_topics) or 'None detected'}")
    if analysis.projects:
        st.write("**Projects:**")
        for project in analysis.projects:
            st.markdown(f"- **{project.name or 'Unnamed project'}:** {project.summary}")

if st.button("Continue", disabled=analysis is None):
    st.switch_page("pages/3_Mode_Selection.py")

