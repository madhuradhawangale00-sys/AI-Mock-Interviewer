import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


def secret(name: str, default: str = "") -> str:
    env_value = os.getenv(name)
    if env_value is not None and str(env_value).strip() not in ("", "None", "none", "null"):
        return str(env_value).strip()

    value = None
    try:
        import streamlit as st
        if name in st.secrets:
            value = st.secrets[name]
    except Exception:
        pass

    if value is None or str(value).strip() in ("", "None", "none", "null"):
        value = default
    return str(value).strip()


GROQ_API_KEY = secret("GROQ_API_KEY")
GROQ_MODEL = secret("GROQ_MODEL", "openai/gpt-oss-20b")
BEYOND_PRESENCE_API_KEY = secret("BEYOND_PRESENCE_API_KEY")
BEYOND_PRESENCE_AGENT_ID = secret("BEYOND_PRESENCE_AGENT_ID")
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "5"))
DATABASE_PATH = ROOT_DIR / "interviews.db"
UPLOAD_DIR = ROOT_DIR / "uploads"

