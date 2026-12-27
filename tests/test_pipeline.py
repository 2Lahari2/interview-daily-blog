import unittest

from interview_daily.discovery import build_queries, normalize_url
from interview_daily.models import ExtractedQuestion, QuestionBatch, ReportBatch, SolutionBatch
from interview_daily.publisher import render_edition


class DiscoveryTests(unittest.TestCase):
    def test_query_set_covers_watchlist_and_sources(self):
        queries = build_queries({"companies": ["Atlassian", "Cisco"], "similar_companies": ["Adobe"]})
        self.assertEqual(len(queries), 5)
        joined = "\n".join(query for _, query in queries)
        self.assertIn("Atlassian", joined)
        self.assertIn("leetcode.com/discuss", joined)
        self.assertIn("reddit.com", joined)
        self.assertIn("geeksforgeeks.org", joined)

    def test_normalize_url_removes_tracking_parameters(self):
        normalized = normalize_url("https://Example.com/post/?utm_source=mail&ref=home&id=4#section")
        self.assertEqual(normalized, "https://example.com/post?id=4")


class PublisherTests(unittest.TestCase):
    def test_quiet_day_does_not_invent_questions(self):
        post = render_edition("2026-12-27", [], ReportBatch(), QuestionBatch(), SolutionBatch())
        self.assertIn("No sufficiently relevant SDE-2 interview reports", post)
        self.assertIn("No source-backed questions", post)

    def test_source_is_linked_in_the_edition(self):
        source = {
            "id": "abc123",
            "title": "Atlassian SDE-2 report",
            "url": "https://example.com/report",
            "published_date": "2026-12-24",
        }
        question = ExtractedQuestion(
            question_id="Q01",
            company="Atlassian",
            report_summary="Candidate described a rate limiter design question.",
            round_name="LLD",
            question="Design a rate limiter",
            category="LLD",
            details="Support per-client quotas.",
            source_ids=["abc123"],
            enough_detail_for_solution=False,
        )
        post = render_edition(
            "2026-12-27",
            [source],
            ReportBatch(),
            QuestionBatch(questions=[question]),
            SolutionBatch(),
        )
        self.assertIn("[Atlassian SDE-2 report](https://example.com/report)", post)
        self.assertIn("Design a rate limiter", post)
        self.assertIn("not provide enough detail", post)


if __name__ == "__main__":
    unittest.main()
