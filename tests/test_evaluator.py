from services.answer_evaluator import evaluate_answer


def test_evaluator_returns_bounded_score():
    evaluation = evaluate_answer("What is Python?", "Python is a programming language.", "Python Developer")
    assert 0 <= evaluation.score <= 10
