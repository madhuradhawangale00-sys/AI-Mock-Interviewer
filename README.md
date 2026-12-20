# AI Interviewer

AI Interviewer is a Streamlit mock-interview MVP implemented from the supplied PRD.

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and configure `GROQ_API_KEY` and `GROQ_MODEL`.
4. Run: `streamlit run app.py`

For Streamlit Community Cloud, add secrets for `GROQ_API_KEY`, `GROQ_MODEL`, and optional `BEYOND_PRESENCE_API_KEY`.

## Video mode

Video mode uses the Beyond Presence API to list agents available to the configured API key and embeds a selected Managed Agent. Create an agent in the Beyond Presence Studio before using video mode.

This iframe integration is hosted by Beyond Presence; it does not currently pass Managed Agent transcripts or scores back to the Groq text-interview engine. Text mode remains the Groq-controlled interview path.

## Privacy

Do not commit `.env`, candidate resumes, private database files, or credentials. The local SQLite database and uploads directory are for development only.

