from typing import List
from models.schemas import ResumeAnalysis
from services.llm_service import complete, parse_json, prompt


FALLBACK_QUESTIONS = [
    "Tell me about your most relevant experience and how it prepares you for this role.",
    "Explain a challenging problem you solved in one of your projects.",
    "What are the core concepts you use most often in this role?",
    "Describe a technical decision you made and why.",
    "How would you approach a problem you have not solved before?",
    "Explain a project listed on your resume from design through outcome.",
    "Describe a situation where you had to learn or adapt quickly.",
    "How would you handle disagreement with a teammate?",
]


def generate_questions(role: str, analysis: ResumeAnalysis, count: int = 8) -> List[str]:
    try:
        content = complete(
            prompt("interview_planner.txt"),
            f"Role: {role}\nResume analysis JSON: {analysis.model_dump_json()}\nQuestion count: {count}",
            json_mode=True,
        )
        data = parse_json(content)
        questions = data.get("questions", [])
        if isinstance(questions, list) and questions:
            return [str(q) for q in questions][:count]
    except Exception:
        pass
    return FALLBACK_QUESTIONS[:count]
