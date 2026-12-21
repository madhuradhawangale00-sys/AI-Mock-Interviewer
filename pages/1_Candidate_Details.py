import streamlit as st
from app_theme import apply_theme
from services.auth_guard import require_login

st.set_page_config(page_title="Candidate Details", page_icon="👤")
apply_theme("Candidate Details")
require_login()
st.title("Candidate Details")

suggestions = ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer",
               "Machine Learning Engineer", "Software Engineer", "Frontend Developer"]
name = st.text_input("Candidate name", value=st.session_state.get("candidate_name", ""), max_chars=80)
role = st.text_input("Target role", value=st.session_state.get("target_role", ""),
                      placeholder="Choose or enter a custom role")

st.caption("Suggestions: " + " · ".join(suggestions))

if st.button("Continue", type="primary"):
    name = name.strip()
    role = role.strip()
    if not name:
        st.error("Please enter a candidate name.")
    elif len(name) < 2:
        st.error("Please enter at least 2 characters.")
    elif not role:
        st.error("Please enter a target role.")
    else:
        st.session_state["candidate_name"] = name
        st.session_state["target_role"] = role
        st.switch_page("pages/2_Resume_Analysis.py")

