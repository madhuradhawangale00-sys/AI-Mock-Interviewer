from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


def readable_value(value):
    if isinstance(value, str):
        return value
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, dict):
        preferred = (
            "degree", "institution", "school", "company", "title", "role",
            "duration", "year", "years", "cgpa", "percentage", "description",
            "summary", "name",
        )
        parts = []
        for key in preferred:
            if value.get(key) not in (None, ""):
                parts.append(str(value[key]))
        if parts:
            return " — ".join(parts)
        return ", ".join(f"{key}: {item}" for key, item in value.items() if item not in (None, ""))
    if isinstance(value, list):
        return ", ".join(readable_value(item) for item in value)
    return str(value)


def readable_list(value):
    if value is None:
        return []
    if not isinstance(value, list):
        value = [value]
    return [readable_value(item) for item in value if item not in (None, "")]


class Project(BaseModel):
    name: str = ""
    technologies: List[str] = Field(default_factory=list)
    summary: str = ""

    @field_validator("name", "summary", mode="before")
    @classmethod
    def normalize_text(cls, value):
        return readable_value(value) if value not in (None, "") else ""

    @field_validator("technologies", mode="before")
    @classmethod
    def normalize_technologies(cls, value):
        return readable_list(value)


def normalize_projects(value):
    if value is None:
        return []
    if not isinstance(value, list):
        value = [value]
    projects = []
    for item in value:
        if isinstance(item, dict):
            projects.append(item)
        elif item:
            projects.append({"name": "", "summary": readable_value(item)})
    return projects


class ResumeAnalysis(BaseModel):
    candidate_name: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    education: List[str] = Field(default_factory=list)
    experience: List[str] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    tools_and_technologies: List[str] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    achievements: List[str] = Field(default_factory=list)
    interview_topics: List[str] = Field(default_factory=list)

    @field_validator("candidate_name", mode="before")
    @classmethod
    def normalize_candidate_name(cls, value):
        return readable_value(value) if value not in (None, "") else None

    @field_validator("projects", mode="before")
    @classmethod
    def normalize_projects_field(cls, value):
        return normalize_projects(value)

    @field_validator(
        "skills",
        "education",
        "experience",
        "tools_and_technologies",
        "certifications",
        "achievements",
        "interview_topics",
        mode="before",
    )
    @classmethod
    def normalize_string_lists(cls, value):
        return readable_list(value)


class Evaluation(BaseModel):
    score: float = Field(ge=0, le=10)
    feedback: str = ""
    strengths: List[str] = Field(default_factory=list)
    improvements: List[str] = Field(default_factory=list)

