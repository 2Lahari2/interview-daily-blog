from __future__ import annotations

import logging

from interview_daily.discovery import discover_sources
from interview_daily.llm import GeminiService
from interview_daily.models import QuestionBatch, ReportBatch, SolutionBatch
from interview_daily.publisher import current_edition_date, render_edition, write_edition


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    edition_date = current_edition_date()
    sources = discover_sources(lookback_days=7, max_results=10)

    # A successful search with zero results can publish a clearly marked quiet-day edition.
    if not sources:
        content = render_edition(edition_date, [], ReportBatch(), QuestionBatch(), SolutionBatch())
        output = write_edition(content, edition_date)
        print(f"Published quiet-day edition: {output}")
        return

    ai = GeminiService()
    reports = ai.extract_reports(sources)
    questions = ai.extract_questions(reports) if reports.reports else QuestionBatch()

    solution_candidates = [
        question.model_dump(mode="json")
        for question in questions.questions
        if question.enough_detail_for_solution
    ][:8]
    solutions = ai.generate_solutions(solution_candidates) if solution_candidates else SolutionBatch()

    content = render_edition(edition_date, sources, reports, questions, solutions)
    output = write_edition(content, edition_date)
    print(f"Published edition draft: {output}")
    print(
        f"Summary: {len(sources)} source candidates, {len(reports.reports)} reports, "
        f"{len(questions.questions)} questions, {len(solutions.solutions)} solutions."
    )


if __name__ == "__main__":
    main()
