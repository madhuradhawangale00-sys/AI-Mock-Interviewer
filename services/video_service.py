import requests
from config.settings import BEYOND_PRESENCE_API_KEY


def video_available() -> bool:
    return bool(BEYOND_PRESENCE_API_KEY)


def list_agents():
    if not BEYOND_PRESENCE_API_KEY:
        raise RuntimeError("BEYOND_PRESENCE_API_KEY is not configured.")
    response = requests.get(
        "https://api.bey.dev/v1/agents",
        headers={"x-api-key": BEYOND_PRESENCE_API_KEY},
        params={"limit": 50},
        timeout=20,
    )
    response.raise_for_status()
    data = response.json()
    return data.get("data", []) if isinstance(data, dict) else []


def connection_status() -> str:
    if BEYOND_PRESENCE_API_KEY:
        return "Beyond Presence API key configured."
    return "Beyond Presence video is not configured."
