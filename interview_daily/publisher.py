
from __future__ import annotations

import html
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


def _html(value: str) -> str:
    return html.escape(value, quote=True)


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def _source_links(source_ids: list[str], source_map: dict[str, dict]) -> str:
    links = []
    for source_id in source_ids:
        source = source_map.get(source_id)
        if source:
            links.append(f"[{source['title']}]({source['url']})")
    return ", ".join(links) if links else "Source link unavailable."


def _render_checklist(edition_date: str, questions) -> list[str]:
    lines = [
        "## Reading checklist",
        "",
        '<ul class="reading-checklist" data-edition="' + _html(edition_date) + '">',
    ]

    tasks = []
    for question in questions:
        task_id = _slug(question.question_id + "-" + question.company)
        label = f"{question.company}: {question.question}"
        tasks.append((task_id, label))

    if not tasks:
        lines.append("<li>No questions to check off today.</li>")
    else:
        for task_id, label in tasks:
            lines.append(
                '<li><label><input type="checkbox" data-task-id="'
                + _html(task_id)
                + '"> '
                + _html(label)
                + "</label></li>"
            )

    lines.extend(["</ul>", ""])
    lines.append(
        '<p class="checklist-progress" data-progress-for="'
        + _html(edition_date)
        + '"></p>'
    )
    lines.append("")
    return lines


def _render_solution(solution) -> list[str]:
    lines = [
        '<details markdown="1">',
        "<summary>Open detailed preparation notes</summary>",
        "",
        "### Approach",
        "",
        solution.approach.strip(),
        "",
    ]

    if solution.assumptions:
        lines.extend(["**Assumptions**", ""])
        lines.extend(f"- {item}" for item in solution.assumptions)
        lines.append("")

    if solution.step_by_step:
        lines.extend(["**Step-by-step**", ""])
        lines.extend(
            f"{index}. {step}"
            for index, step in enumerate(solution.step_by_step, start=1)
        )
        lines.append("")

    if solution.java_code:
        lines.extend([
            '<details markdown="1">',
            "<summary>View Java implementation</summary>",
            "",
            "```java",
            solution.java_code.strip(),
            "```",
            "",
            "</details>",
            "",
        ])

    if solution.time_complexity != "Not applicable" or solution.space_complexity != "Not applicable":
        lines.extend([
            f"**Complexity:** Time: {solution.time_complexity}; "
            f"Space: {solution.space_complexity}.",
            "",
        ])

    if solution.design_or_tradeoffs:
        lines.extend(["**Design notes and trade-offs**", ""])
        lines.extend(f"- {item}" for item in solution.design_or_tradeoffs)
        lines.append("")

    if solution.follow_ups:
        lines.extend(["**Follow-up practice**", ""])
        lines.extend(f"- {item}" for item in solution.follow_ups)
        lines.append("")

    lines.extend([
        "*AI-generated preparation material. Code has not been compiled or executed.*",
        "",
        "</details>",
        "",
    ])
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

    confirmed = [
        report for report in reports.reports
        if report.confidence in {"high", "medium"}
    ]
    uncertain = [
        report for report in reports.reports
        if report.confidence == "low"
    ]

    date_label = datetime.strptime(
        edition_date, "%Y-%m-%d"
    ).strftime("%A, %d %B %Y")

    lines = [
        "# Interview Daily",
        "",
        f"### SDE-2 preparation digest · {date_label}",
        "",
        "A concise, source-linked summary of recent interview experiences.",
        "",
        "> Candidate-reported details and AI-generated preparation notes are kept separate.",
        "",
        "---",
        "",
        "## Today's snapshot",
        "",
        f"- **{len(confirmed)}** relevant company reports",
        f"- **{len(questions.questions)}** distinct questions",
        f"- **{len(solutions.solutions)}** worked preparation notes",
        "",
    ]

    if not confirmed and not uncertain:
        lines.extend([
            "No sufficiently relevant interview reports were discovered today.",
            "",
            "This is a quiet-day edition. It does not mean companies did not conduct interviews.",
            "",
        ])

    lines.extend(_render_checklist(edition_date, questions.questions))
    lines.extend(["---", "", "## Company reports", ""])

    if not confirmed:
        lines.extend(["No reports passed the relevance threshold today.", ""])

    for report in confirmed:
        lines.extend([
            f"### {report.company} — {_clean(report.role)}",
            "",
            f"- **Location:** {_clean(report.location)}",
            f"- **Interview date:** {_clean(report.interview_date)}",
            f"- **Report published:** {_clean(report.published_date)}",
            "",
            report.evidence_summary.strip(),
            "",
        ])

        if report.rounds:
            lines.append("**Interview rounds**")
            lines.append("")
            for round_detail in report.rounds:
                summary = ", ".join(round_detail.topics) or "Topics not stated"
                lines.append(f"- **{_clean(round_detail.name)}:** {summary}")
                for item in round_detail.questions:
                    lines.append(f"  - {item}")
            lines.append("")

        lines.extend([
            f"**Original report:** {_source_links(report.source_ids, source_map)}",
            "",
        ])

    if uncertain:
        lines.extend(["## Reports to verify", ""])
        for report in uncertain:
            lines.append(
                f"- **{report.company} — {_clean(report.role)}:** "
                f"{report.evidence_summary.strip()} "
                f"Source: {_source_links(report.source_ids, source_map)}"
            )
        lines.append("")

    lines.extend(["---", "", "## Questions to prepare", ""])

    if not questions.questions:
        lines.extend([
            "No explicit questions could be extracted from today's reports.",
            "",
        ])

    for question in questions.questions:
        lines.extend([
            f"### {question.question_id}. {question.question}",
            "",
            f"**{question.company}** · {_clean(question.round_name)} · {question.category}",
            "",
        ])

        if question.details and question.details.lower() not in {"not stated", "none", ""}:
            lines.extend([f"**Reported context:** {question.details.strip()}", ""])

        lines.append(
            f"**Source:** {_source_links(question.source_ids, source_map)}"
        )
        lines.append("")

        solution = solution_map.get(question.question_id)
        if solution:
            lines.extend(_render_solution(solution))
        else:
            lines.extend([
                "*Not enough source detail for a reliable worked explanation. "
                "The reported question is preserved without inventing constraints.*",
                "",
            ])

    lines.extend(["---", "", "## Trend watch", ""])

    question_frequency: dict[str, set[str]] = defaultdict(set)
    topic_frequency: dict[str, set[str]] = defaultdict(set)

    for question in questions.questions:
        normalized = re.sub(
            r"\W+", " ", question.question.lower()
        ).strip()
        question_frequency[normalized].add(question.company)
        topic_frequency[question.category].add(question.company)

    repeated = [
        (key, companies)
        for key, companies in question_frequency.items()
        if len(companies) >= 2
    ]
    repeated_topics = [
        (topic, companies)
        for topic, companies in topic_frequency.items()
        if len(companies) >= 2
    ]

    if repeated:
        for pattern, companies in sorted(
            repeated, key=lambda item: len(item[1]), reverse=True
        ):
            lines.append(
                f"- **{pattern.title()}** appeared across "
                f"{len(companies)} companies: {', '.join(sorted(companies))}."
            )
    else:
        lines.append("No repeated question pattern is supported by today's reports.")

    if repeated_topics:
        lines.extend(["", "**Topics reported across companies**", ""])
        for topic, companies in sorted(
            repeated_topics, key=lambda item: len(item[1]), reverse=True
        ):
            lines.append(
                f"- **{topic}:** {', '.join(sorted(companies))}"
            )

    lines.extend(["", "---", "", "## Sources", ""])

    used_ids = {
        source_id
        for report in reports.reports
        for source_id in report.source_ids
    }
    used_ids.update(
        source_id
        for question in questions.questions
        for source_id in question.source_ids
    )

    for source_id in sorted(used_ids):
        source = source_map.get(source_id)
        if source:
            lines.append(
                f"- [{source['title']}]({source['url']})"
                f" — published: {_clean(source.get('published_date'))}"
            )

    if not used_ids:
        lines.append("No source URLs were used as evidence today.")

    lines.extend([
        "",
        "---",
        "",
        "*Interview reports are candidate-submitted/public posts and may be incomplete. "
        "Generated explanations are study aids; verify assumptions and code independently.*",
        "",
        '<script src="{{ \'/assets/js/checklist.js\' | relative_url }}" defer></script>',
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
