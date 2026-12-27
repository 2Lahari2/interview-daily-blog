from typing import Literal

from pydantic import BaseModel, Field


class RoundDetails(BaseModel):
    name: str = Field(description="Round name, e.g. Coding Round 1, LLD, HLD, Hiring Manager")
    topics: list[str] = Field(default_factory=list)
    questions: list[str] = Field(default_factory=list)


class ExtractedReport(BaseModel):
    company: str = Field(description="Company name as supported by the source")
    role: str = Field(default="SDE-2 / Software Engineer II", description="Role or level stated in the source; use Unknown if not stated")
    location: str = Field(default="Not stated")
    published_date: str = Field(default="Not stated", description="Date the post was published, if visible in source evidence")
    interview_date: str = Field(default="Not stated", description="Date the interview happened, only if explicitly stated")
    rounds: list[RoundDetails] = Field(default_factory=list)
    evidence_summary: str = Field(description="One or two sentences summarizing only what the source explicitly says")
    confidence: Literal["high", "medium", "low"] = "medium"
    source_ids: list[str] = Field(description="IDs of input search results supporting this report")


class ReportBatch(BaseModel):
    reports: list[ExtractedReport] = Field(default_factory=list)
    rejected_source_ids: list[str] = Field(default_factory=list, description="Sources that are not genuine, relevant SDE-2/SWE-II interview experiences")


class ExtractedQuestion(BaseModel):
    question_id: str
    company: str
    report_summary: str
    round_name: str
    question: str
    category: Literal["DSA", "LLD", "HLD", "Backend", "Java", "Other"]
    details: str = Field(description="Constraints or context explicitly present in the source; do not add assumptions")
    source_ids: list[str]
    enough_detail_for_solution: bool = Field(description="True only when a meaningful solution can be provided from the question text and normal problem assumptions")


class QuestionBatch(BaseModel):
    questions: list[ExtractedQuestion] = Field(default_factory=list)


class GeneratedSolution(BaseModel):
    question_id: str
    approach: str
    step_by_step: list[str] = Field(default_factory=list)
    java_code: str = Field(default="", description="Complete Java solution for coding questions; leave empty if code is not appropriate")
    time_complexity: str = Field(default="Not applicable")
    space_complexity: str = Field(default="Not applicable")
    design_or_tradeoffs: list[str] = Field(default_factory=list)
    follow_ups: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)


class SolutionBatch(BaseModel):
    solutions: list[GeneratedSolution] = Field(default_factory=list)
