from services.llm_service import complete, prompt


def generate_summary(candidate_name: str, role: str, records: list) -> dict:
    fallback = {
        "summary": "You have completed a practice interview. Review each answer's feedback and revise the identified topics.",
        "strengths": sorted({s for r in records for s in r.get("strengths", [])})[:5],
        "improvements": sorted({s for r in records for s in r.get("improvements", [])})[:5],
        "topics": [],
    }
    try:
        content = complete(
            prompt("final_report.txt"),
            f"Candidate: {candidate_name}\nRole: {role}\nRecords: {records}",
            json_mode=True,
        )
        import json
        return json.loads(content)
    except Exception:
        return fallback
