from models.schemas import Evaluation
from services.llm_service import complete, parse_json, prompt


def evaluate_answer(question: str, answer: str, role: str) -> Evaluation:
    try:
        content = complete(
            prompt("answer_evaluator.txt"),
            f"Role: {role}\nQuestion: {question}\nCandidate answer: {answer}",
            json_mode=True,
        )
        return Evaluation.model_validate(parse_json(content))
    except Exception:
        words = len(answer.split())
        score = 6.0 if words >= 20 else 4.0
        return Evaluation(
            score=score,
            feedback="The answer was recorded, but live AI evaluation is unavailable.",
            strengths=["Answer was submitted"] if words >= 20 else [],
            improvements=["Provide a more detailed explanation and example."],
        )
