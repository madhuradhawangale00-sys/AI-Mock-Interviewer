import json
import re
import time
from pathlib import Path
from config.settings import GROQ_API_KEY, GROQ_MODEL


PROMPT_DIR = Path(__file__).resolve().parents[1] / "prompts"


def prompt(name: str) -> str:
    return (PROMPT_DIR / name).read_text(encoding="utf-8")


def complete(system_prompt: str, user_prompt: str, json_mode: bool = False) -> str:
    if not GROQ_API_KEY:
        raise RuntimeError("Groq is not configured. Add GROQ_API_KEY in Streamlit Secrets or the local .env file.")
    try:
        from groq import Groq
        client = Groq(api_key=GROQ_API_KEY)
    except Exception as exc:
        raise RuntimeError(f"Groq client could not be initialized: {exc}") from exc

    kwargs = {}
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}
    last_error = None
    active_model = GROQ_MODEL
    for attempt in range(2):
        try:
            response = client.chat.completions.create(
                model=active_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.2,
                **kwargs,
            )
            return response.choices[0].message.content
        except Exception as exc:
            last_error = exc
            error_text = str(exc)
            if "404" in error_text or "model_not_found" in error_text:
                try:
                    available = [m.id for m in client.models.list().data]
                    text_models = [
                        m for m in available
                        if not any(token in m.lower() for token in ("whisper", "prompt-guard", "orpheus"))
                    ]
                    preferred = "openai/gpt-oss-20b"
                    active_model = preferred if preferred in text_models else (text_models[0] if text_models else active_model)
                    if active_model == GROQ_MODEL and active_model not in text_models:
                        break
                    continue
                except Exception:
                    pass
            time.sleep(0.5)
    raise RuntimeError(f"Groq request failed after retry: {last_error}") from last_error


def parse_json(content: str):
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", content, re.DOTALL)
        if not match:
            raise
        return json.loads(match.group(0))

