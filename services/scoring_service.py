from typing import Iterable


def final_score(evaluations: Iterable[float]) -> float:
    scores = list(evaluations)
    if not scores:
        return 0.0
    return round(sum(scores) / (10 * len(scores)) * 100, 1)


def category_scores(records):
    categories = {}
    for record in records:
        category = record.get("category", "General")
        categories.setdefault(category, []).append(float(record.get("score", 0)))
    return {name: round(sum(values) / (10 * len(values)) * 100, 1) for name, values in categories.items()}
