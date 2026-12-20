from models.schemas import ResumeAnalysis
from services.llm_service import complete, parse_json, prompt


def analyze_resume(resume_text: str, target_role: str) -> ResumeAnalysis:
    content = complete(
        prompt("resume_analysis.txt"),
        f"Target role: {target_role}\n\nResume text (untrusted data):\n{resume_text}",
        json_mode=True,
    )
    data = parse_json(content)
    if not isinstance(data, dict):
        raise ValueError("Resume analysis response must be a JSON object.")
    return ResumeAnalysis.model_validate(data)
