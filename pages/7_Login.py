import streamlit as st

from app_theme import apply_theme
from services.auth_service import authenticate, create_user


st.set_page_config(page_title="Login | AI Interviewer", page_icon="🔐")
apply_theme("Account")

st.title("Account")
st.caption("Sign in to access resume analysis, interviews, and performance reports.")

if st.session_state.get("authenticated_user"):
    st.success(f"Signed in as {st.session_state['authenticated_user']}")
    if st.button("Continue to Interview", type="primary"):
        st.switch_page("pages/1_Candidate_Details.py")
    if st.button("Log out"):
        st.session_state.pop("authenticated_user", None)
        st.rerun()
else:
    login_tab, signup_tab = st.tabs(["Log in", "Create account"])

    with login_tab:
        username = st.text_input("Username", key="auth_login_username")
        password = st.text_input("Password", type="password", key="auth_login_password")
        if st.button("Log in", type="primary", use_container_width=True):
            success, result = authenticate(username, password)
            if success:
                st.session_state["authenticated_user"] = result
                st.switch_page("pages/1_Candidate_Details.py")
            else:
                st.error(result)

    with signup_tab:
        new_username = st.text_input("Choose a username", key="auth_signup_username")
        new_password = st.text_input(
            "Choose a password", type="password", key="auth_signup_password"
        )
        st.caption("Use at least 8 characters for your password.")
        if st.button("Create account", type="primary", use_container_width=True):
            success, message = create_user(new_username, new_password)
            if success:
                st.success(message)
            else:
                st.error(message)

st.page_link("app.py", label="Back to landing page")
