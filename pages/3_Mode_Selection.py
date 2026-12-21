import streamlit as st
st.set_page_config(page_title="Mode Selection", page_icon="🎯")
from services.auth_guard import require_login

require_login()
from app_theme import apply_theme
from services.video_service import video_available

apply_theme("Interview Mode")
st.title("Choose Interview Mode")

text_col, video_col = st.columns(2)
with text_col:
    st.subheader("Text Interview")
    st.write("Read questions and type each answer.")
    text_selected = st.button("Select Text Interview", use_container_width=True)
with video_col:
    st.subheader("Video Interview")
    st.write("Speak with an avatar when Beyond Presence is configured.")
    video_selected = st.button("Select Video Interview", use_container_width=True)

if text_selected:
    st.session_state["interview_mode"] = "Text"
if video_selected:
    st.session_state["interview_mode"] = "Video"

mode = st.session_state.get("interview_mode")
if mode:
    st.success(f"Selected: {mode}")
    if mode == "Video" and not video_available():
        st.warning(
            "Beyond Presence video needs BEYOND_PRESENCE_API_KEY. "
            "Please use Text Interview or configure the key."
        )
    if st.button("Start Interview", type="primary"):
        if mode == "Video":
            st.switch_page("pages/5_Video_Interview.py")
        else:
            st.switch_page("pages/4_Text_Interview.py")
