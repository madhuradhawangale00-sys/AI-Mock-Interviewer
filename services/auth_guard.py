import streamlit as st


def require_login() -> None:
    if st.session_state.get("authenticated_user"):
        return

    st.warning("Please log in to use the interview.")
    st.page_link("app.py", label="Go to Login")
    st.stop()
