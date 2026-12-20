from services.scoring_service import final_score


def test_final_score():
    assert final_score([8, 6, 10]) == 80.0


def test_empty_score():
    assert final_score([]) == 0.0
