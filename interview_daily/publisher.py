from __future__ import annotations

import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from .models import QuestionBatch, ReportBatch, SolutionBatch

ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "_posts"


def _clean(value: str | None) -> str:
    return (value or "Not stated").replace("\r", " ").strip()


def _source_links(source_ids: list[str], source_map: dict[str, dict]) -> str:
    links = []
    for source_id in source_ids:
        source = source_map.get(source_id)
        if source:
            links.append(f"[{source['title']}]({source['url']})")
    return ", ".join(links) if links else "Source link unavailable in this edition."


def _render_solution(solution) -> list[str]:
    lines = ["**Preparation solution**", "", solution.approach.strip(), ""]
    if solution.assumptions:
        lines.extend(["**Assumptions**", ""])
        lines.extend(f"- {item}" for item in solution.assumptions)
        lines.append("")
    if solution.step_by_step:
        lines.extend(["**Step-by-step approach**", ""])
        lines.extend(f"{index}. {step}" for index, step in enumerate(solution.step_by_step, start=1))
        lines.append("")
    if solution.java_code:
        lines.extend(["**Java implementation**", "", "```java", solution.java_code.strip(), "```", ""])
    if solution.time_complexity != "Not applicable" or solution.space_complexity != "Not applicable":
        lines.extend([f"**Complexity:** Time: {solution.time_complexity}; Space: {solution.space_complexity}.", ""])
    if solution.design_or_tradeoffs:
        lines.extend(["**Design notes and trade-offs**", ""])
        lines.extend(f"- {item}" for item in solution.design_or_tradeoffs)
        lines.append("")
    if solution.follow_ups:
        lines.extend(["**Possible follow-ups to practise**", ""])
        lines.extend(f"- {item}" for item in solution.follow_ups)
        lines.append("")
    lines.append("*AI-generated preparation explanation. Code has not been compiled or executed by this pipeline.*")
    return lines


def render_edition(
    edition_date: str,
    sources: list[dict],
    reports: ReportBatch,
    questions: QuestionBatch,
    solutions: SolutionBatch,
) -> str:
    source_map = {item["id"]: item for item in sources}
    solution_map = {item.question_id: item for item in solutions.solutions}
    confirmed = [report for report in reports.reports if report.confidence in {"high", "medium"}]
    uncertain = [report for report in reports.reports if report.confidence == "low"]
    lines = [
        "# Interview Daily",
        "",
        f"### The SDE-2 interview newspaper · {datetime.strptime(edition_date, '%Y-%m-%d').strftime('%A, %d %B %Y')}",
        "",
        "A source-linked digest of recently discovered interview experiences, reported questions and practical preparation explanations.",
        "",
        "> Editorial standard: reported interview details are kept separate from AI-generated solutions. A post's publication date is not assumed to be its interview date.",
        "",
        "---",
        "",
        "## Front page",
        "",
    ]

    if not confirmed and not uncertain:
        lines.extend([
            "No sufficiently relevant SDE-2 interview reports were discovered in this run's recent search results.",
            "",
            "This is a quiet-day edition, not evidence that companies did not conduct interviews. Try the manual workflow again if source discovery appears incomplete.",
            "",
        ])
    else:
        lines.extend([
            f"- **{len(confirmed)}** reports passed the relevance check.",
            f"- **{len(questions.questions)}** distinct questions were extracted.",
            f"- **{len(solutions.solutions)}** questions received worked preparation explanations.",
            f"- **{len(sources)}** unique source URLs were reviewed by the extraction stage.",
            "",
        ])

    lines.extend(["## Company dispatches", ""])
    if not confirmed:
        lines.extend(["No reports passed the medium/high confidence threshold today.", ""])
    for report in confirmed:
        lines.extend([
            f"### {report.company} — {_clean(report.role)}",
            "",
            f"**Location:** {_clean(report.location)}  ",
            f"**Post published:** {_clean(report.published_date)}  ",
            f"**Interview date:** {_clean(report.interview_date)}  ",
            f"**Evidence confidence:** {report.confidence.title()}",
            "",
            report.evidence_summary.strip(),
            "",
        ])
        if report.rounds:
            for round_detail in report.rounds:
                lines.append(f"**{_clean(round_detail.name)}**")
                if round_detail.topics:
                    lines.append("Topics: " + ", ".join(round_detail.topics))
                if round_detail.questions:
                    lines.extend(f"- {question}" for question in round_detail.questions)
                lines.append("")
        lines.append(f"**Original report:** {_source_links(report.source_ids, source_map)}")
        lines.append("")

    if uncertain:
        lines.extend(["## Leads that need manual verification", ""])
        for report in uncertain:
            lines.append(
                f"- **{report.company}** — {_clean(report.role)}: {report.evidence_summary.strip()} "
                f"Source: {_source_links(report.source_ids, source_map)}"
            )
        lines.append("")

    lines.extend(["## The question desk", ""])
    if not questions.questions:
        lines.extend(["No explicit, sufficiently detailed questions were extracted from today's source set.", ""])
    for question in questions.questions:
        lines.extend([
            f"### {question.question_id}. {question.question}",
            "",
            f"**Company:** {question.company} · **Round:** {_clean(question.round_name)} · **Type:** {question.category}",
            "",
            question.report_summary.strip(),
            "",
        ])
        if question.details and question.details.lower() not in {"not stated", "none", ""}:
            lines.extend([f"**Reported context:** {question.details.strip()}", ""])
        lines.append(f"**Report source:** {_source_links(question.source_ids, source_map)}")
        lines.append("")
        solution = solution_map.get(question.question_id)
        if solution:
            lines.extend(_render_solution(solution))
            lines.append("")
        else:
            lines.extend([
                "*The available report does not provide enough detail for a reliable worked solution. The wording above is preserved without adding missing constraints.*",
                "",
            ])

    lines.extend(["## Trend watch", ""])
    question_frequency: dict[str, set[str]] = defaultdict(set)
    topic_frequency: dict[str, set[str]] = defaultdict(set)
    for question in questions.questions:
        question_frequency[re.sub(r"\W+", " ", question.question.lower()).strip()].add(question.company)
        topic_frequency[question.category].add(question.company)
    repeated = [(key, companies) for key, companies in question_frequency.items() if len(companies) >= 2]
    if repeated:
        for key, companies in sorted(repeated, key=lambda item: len(item[1]), reverse=True):
            lines.append(f"- **Recurring question pattern:** {key.title()} — reported across {len(companies)} companies ({', '.join(sorted(companies))}).")
    else:
        lines.append("Not enough independent company-level evidence to call out a recurring question this edition.")
    repeated_topics = [(topic, companies) for topic, companies in topic_frequency.items() if len(companies) >= 2]
    if repeated_topics:
        lines.append("")
        lines.append("**Topics appearing across multiple companies:**")
        for topic, companies in sorted(repeated_topics, key=lambda item: len(item[1]), reverse=True):
            lines.append(f"- {topic}: {len(companies)} companies ({', '.join(sorted(companies))})")
    lines.append("")

    lines.extend(["## Practice next", ""])
    if questions.questions:
        for question in questions.questions[:5]:
            lines.append(f"- [{question.category}] {question.question} — reported at {question.company}.")
    else:
        lines.append("No source-backed questions to recommend today. Revisit earlier editions for revision.")
    lines.append("")

    lines.extend(["## Sources", ""])
    used_ids = {source_id for report in reports.reports for source_id in report.source_ids}
    used_ids.update(source_id for question in questions.questions for source_id in question.source_ids)
    for source_id in sorted(used_ids):
        source = source_map.get(source_id)
        if source:
            lines.append(f"- [{source['title']}]({source['url']}) — published date: {_clean(source.get('published_date'))}.")
    if not used_ids:
        lines.append("No source URLs were used as evidence in this edition.")
    lines.extend([
        "",
        "---",
        "",
        "*Interview Daily is an independent preparation digest. Interview reports are candidate-submitted/public posts and may be incomplete or anecdotal. Generated solution explanations are study aids; verify code and assumptions before relying on them.*",
        "",
    ])

    title = f"Interview Daily — {edition_date}"
    front_matter = (
        "---\n"
        f'title: "{title}"\n'
        f"date: {edition_date} 07:47:00 +0530\n"
        "layout: post\n"
        "categories: [interview-daily]\n"
        "---\n\n"
    )
    return front_matter + "\n".join(lines)


def write_edition(content: str, edition_date: str) -> Path:
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    output = POSTS_DIR / f"{edition_date}-interview-daily.md"
    output.write_text(content, encoding="utf-8")
    return output


def current_edition_date() -> str:
    return datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()
