# Interview Daily

A simple automated daily newspaper for SDE-2 / Software Engineer II interview preparation.

Each run discovers recent public interview-experience posts, extracts only source-supported reports and questions, generates Java/LLD/HLD preparation explanations, and publishes one dated Markdown article. There is no database, filter UI, or user account system.

## Architecture

1. **Discovery** — Tavily searches the watchlist plus LeetCode Discuss, Reddit and GeeksforGeeks.
2. **Report extraction** — Gemini classifies actual candidate interview experiences and separates post dates from interview dates.
3. **Question extraction** — Gemini extracts explicit questions and categorizes them as DSA, LLD, HLD, Backend, Java or Other.
4. **Solution generation** — Gemini prepares explanations for up to eight sufficiently detailed questions per edition.
5. **Publishing** — Python writes a dated Jekyll post to `_posts/`; GitHub Pages serves the static newspaper.

## 1. Free-tier-only API setup

This MVP is configured to use a **free-tier Gemini model only**. It does not use a paid model or automatically fall back to one.

- **LLM:** `gemini-3.8-flash` through the Gemini API free tier. Keep the Google AI Studio project on the Free tier and **do not link a Cloud Billing account**. Free-tier eligibility and quotas are account/model dependent and can change; check the active limits in AI Studio. If the free quota is exhausted, the run should fail rather than switch to a paid model.
- **Search:** Tavily's Researcher free plan currently includes 1,000 credits/month. This is a search API, not an LLM. Keep the account on the free plan; requests stop when the free allowance is exhausted.

Create keys here:
- Tavily: https://app.tavily.com/
- Gemini: https://aistudio.google.com/app/apikey

Copy `.env.example` to `.env` for local runs. Never commit `.env`. Do not add a payment method or enable billing for either service for this project.

Official plan references: [Gemini API getting started](https://ai.google.dev/gemini-api/docs/get-started), [Tavily pricing](https://www.tavily.com/pricing).

## 2. Local setup

Python 3.11+ is recommended.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python run.py
```

The generated edition is saved as `_posts/YYYY-MM-DD-interview-daily.md` using the Asia/Kolkata date.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## 3. Publish with GitHub Pages

1. Create a GitHub repository and push this project to its default branch.
2. In **Settings → Secrets and variables → Actions**, add repository secrets:
   - `TAVILY_API_KEY`
   - `GEMINI_API_KEY`
3. In **Settings → Pages**, choose **Deploy from a branch**, select the default branch and `/ (root)`.
4. Make sure `.github/workflows/daily-edition.yml` is on the default branch.
5. Open **Actions → Publish Interview Daily edition → Run workflow** for the first issue.

The scheduled workflow runs daily at 02:17 UTC (07:47 Asia/Kolkata), generates the issue, and commits it to `_posts/`. The push then triggers GitHub Pages to rebuild the newspaper. Scheduled workflow starts can be delayed during GitHub Actions high-load periods.

## 4. Watchlist

Edit `companies.json` to change the primary and similar-company lists. The current primary watchlist includes Cisco, Walmart, BNY, MakeMyTrip, Atlassian, Arcesium, Confluent, Greenlight, ThoughtSpot, Morgan Stanley, Qualcomm, PayPal and Nutanix.

## Source and quality safeguards

- Search is limited to the last week. Search publication dates are not treated as interview dates.
- The extraction agent is instructed to reject generic preparation pages, job advertisements, unrelated roles and posts that do not document a candidate interview.
- Each question and report carries original source links. Only discovered URLs are included as evidence.
- Duplicate URLs and obvious cross-posts are collapsed where possible. A trend is called out only when multiple company reports support it.
- Generated solutions are clearly separated from candidate-reported questions. AI-generated code is not compiled or executed in this MVP.
- The collector uses search-result discovery rather than crawling platform pages directly. Use only access methods permitted by each source's terms and policies.
- Review early editions for relevance, missing context and solution correctness.

## Intentionally not included yet

Queryable filters, a question-bank UI, database, embeddings, email delivery, autonomous agent framework or code execution sandbox. The deliverable is one dated static newspaper post per day.

## Expected daily usage

The collector makes five basic Tavily searches per run (watchlist, LeetCode, Reddit, GeeksforGeeks and similar companies). Gemini is called for report extraction, question extraction and—only when there are sufficiently detailed questions—solution generation. The intended configuration stays within the free tiers. If free quotas are exhausted, the run may fail or skip that day's edition; it must not upgrade, enable billing, or switch to a paid model.
