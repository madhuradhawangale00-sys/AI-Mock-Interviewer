from dataclasses import dataclass
from typing import Optional


@dataclass
class Candidate:
    id: Optional[int]
    name: str
    target_role: str


@dataclass
class Interview:
    id: Optional[int]
    candidate_id: int
    mode: str
    status: str
    question_count: int
