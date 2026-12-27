from __future__ import annotations

import hashlib
import json
import logging
import os
import re
import time
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import requests

LOG = logging.getLogger(__name__)
ROOT = Path(__file__).resolve().parents[1]
TAVILY_URL = "https://api.tavily.com/search"


def normalize_url(url: str) -> str:
    """Remove common tracking parameters so cross-search duplicates collapse."""
    parts = urlsplit(url.strip())
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.lower().startswith("utm_") and key.lower() not in {"ref", "source"}
    ]
    path = re.sub(r"/+$", "", parts.path) or "/"
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), path, urlencode(query), ""))


def source_id(url: str) -> str:
    return hashlib.sha256(normalize_url(url).encode("utf-8")).hexdigest()[:12]


def load_company_config() -> dict:
    with (ROOT / "companies.json").open(encoding="utf-8") as handle:
        return json.load(handle)


def build_queries(config: dict) -> list[tuple[str, str]]:
    """Build five broad queries so the daily run stays inexpensive."""
    primary = config["companies"]
    similar = config.get("similar_companies", [])
    role_terms = '("SDE 2" OR "SDE-II" OR "Software Engineer II" OR "Backend Engineer II")'
    company_terms = " OR ".join(f'"{name}"' for name in primary)
    similar_terms = " OR ".join(f'"{name}"' for name in similar)
    report_terms = '("interview experience" OR "interview questions" OR "technical interview")'

    return [
        ("Primary watchlist", f"({company_terms}) {role_terms} {report_terms} India"),
        ("LeetCode Discuss", f"site:leetcode.com/discuss ({company_terms}) {role_terms} interview"),
        ("Reddit", f"site:reddit.com ({company_terms}) {role_terms} {report_terms}"),
        ("GeeksforGeeks", f"site:geeksforgeeks.org ({company_terms}) {role_terms} {report_terms}"),
        ("Similar companies", f"({similar_terms}) {role_terms} {report_terms} India"),
    ]


def discover_sources(lookback_days: int = 7, max_results: int = 10) -> list[dict]:
    api_key = os.getenv("TAVILY_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("TAVILY_API_KEY is missing. Add it to .env or GitHub repository secrets.")

    queries = build_queries(load_company_config())
    unique: dict[str, dict] = {}
    successful_queries = 0

    for index, (hint, query) in enumerate(queries):
        LOG.info("Searching (%d/%d): %s", index + 1, len(queries), hint)
        payload = {
            "query": query,
            "search_depth": os.getenv("SEARCH_DEPTH", "basic"),
            "topic": "general",
            "time_range": "week" if lookback_days <= 7 else "month",
            "max_results": max_results,
            "include_answer": False,
            "include_raw_content": False,
        }
        try:
            response = requests.post(
                TAVILY_URL,
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json=payload,
                timeout=60,
            )
            response.raise_for_status()
            body = response.json()
            successful_queries += 1
        except (requests.RequestException, ValueError) as exc:
            LOG.warning("Search failed for %s: %s", hint, exc)
            continue

        for item in body.get("results", []):
            url = item.get("url", "").strip()
            title = item.get("title", "").strip()
            content = item.get("content", "").strip()
            if not url or not title or not content:
                continue

            normalized = normalize_url(url)
            key = source_id(normalized)
            record = {
                "id": key,
                "title": title[:300],
                "url": normalized,
                "content": content[:1800],
                "published_date": item.get("published_date") or "Not supplied by search provider",
                "search_hint": hint,
                "search_query": query,
                "score": item.get("score"),
            }
            if key not in unique or len(record["content"]) > len(unique[key]["content"]):
                unique[key] = record
        if index < len(queries) - 1:
            time.sleep(0.3)

    if successful_queries == 0:
        raise RuntimeError("All Tavily searches failed. Check the API key, network and Tavily service before publishing.")

    results = list(unique.values())
    # Keep the prompt bounded. Prefer higher-ranked results while retaining source diversity.
    results.sort(key=lambda item: item.get("score") or 0, reverse=True)
    results = results[:30]
    LOG.info("Discovered %d unique source candidates", len(results))
    return results
