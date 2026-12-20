from models.schemas import ResumeAnalysis
from services.question_generator import generate_questions


def test_question_count(monkeypatch):
    analysis = ResumeAnalysis(skills=["Python"], interview_topics=["Python"])
    questions = generate_questions("Python Developer", analysis, 8)
    assert len(questions) == 8
    assert len(set(questions)) == len(questions)
