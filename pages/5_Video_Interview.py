import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Video Interview", page_icon="🎥")
from services.auth_guard import require_login

require_login()
from app_theme import apply_theme
from config.settings import BEYOND_PRESENCE_AGENT_ID
from services.video_service import connection_status, list_agents, video_available

apply_theme("Video Interview")
st.title("Video Interview")

st.info(connection_status())

if not video_available():
    st.warning("Add BEYOND_PRESENCE_API_KEY to `.env` or Streamlit secrets.")
else:
    try:
        agents = list_agents()
    except Exception as exc:
        st.error(f"Could not retrieve Beyond Presence agents: {exc}")
        agents = []

    if not agents:
        st.info(
            "No Beyond Presence agents are available to this API key. "
            "Create a Managed Agent in the Beyond Presence Studio, then reopen this page."
        )
        st.link_button("Open Beyond Presence Studio", "https://bey.studio/agents")
    else:
        choices = {f"{agent.get('name', 'Unnamed agent')} ({agent.get('id')})": agent for agent in agents}
        default_label = next(
            (label for label, agent in choices.items() if agent.get("id") == BEYOND_PRESENCE_AGENT_ID),
            list(choices)[0],
        )
        selected_label = st.selectbox(
            "Beyond Presence agent",
            list(choices),
            index=list(choices).index(default_label),
        )
        selected = choices[selected_label]
        agent_url = f"https://bey.chat/{selected['id']}"
        components.html(
            f"""
            <iframe
                src="{agent_url}"
                width="100%"
                height="620"
                frameborder="0"
                allowfullscreen
                allow="camera; microphone; fullscreen"
                style="border: none; max-width: 100%;">
            </iframe>
            """,
            height=640,
            scrolling=False,
        )
        st.caption(
            "This Managed Agent is hosted by Beyond Presence. "
            "It does not currently pass transcripts/scores back to the Groq text-interview engine."
        )

col1, col2 = st.columns(2)
with col1:
    if st.button("Switch to Text Interview", type="primary"):
        st.session_state["interview_mode"] = "Text"
        st.switch_page("pages/4_Text_Interview.py")
with col2:
    if st.button("End Interview"):
        st.session_state["interview_completed"] = False
        st.switch_page("pages/6_Results.py")

