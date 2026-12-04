# Use Case 16 — AI Customer Experience & Sentiment Intelligence Assistant

A read-only, synthetic-data reference implementation for customer feedback discovery, sentiment summaries, NPS/CSAT analysis, complaint themes and service-quality signals.

> Demonstration only. Feedback and customer references are synthetic. Sentiment labels and topic tags are curated fixture annotations, not outputs from a trained NLP model. No customer outreach, case creation, refunds, account changes or service remediation is supported.

## Architecture

`CX analyst → AI agent → MCP tools → MuleSoft Experience/Process APIs → CRM / survey / support / review platforms`

FastAPI provides an executable mock API. The MCP facade is transport-neutral and is not connected to a production MCP SDK transport. The MuleSoft XML/Maven project is an implementation scaffold, not a runtime-certified application.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, run `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/feedback`
- `GET /api/feedback/{feedback_id}`
- `GET /api/sentiment/summary`
- `GET /api/metrics/nps`
- `GET /api/metrics/csat`
- `GET /api/themes`
- `GET /api/experience/exceptions`

## MCP tools

- `list_feedback(channel?, sentiment?)`
- `get_feedback(feedback_id)`
- `get_sentiment_summary()`
- `get_nps_summary()`
- `get_csat_summary()`
- `get_feedback_themes()`
- `get_experience_exceptions()`

## Metric definitions

- NPS = % promoters (score 9–10) − % detractors (score 0–6).
- CSAT = percentage of survey responses with satisfaction score 4 or 5 on a 5-point scale.
- Sentiment summary counts the curated positive, neutral and negative labels in the fixture.
- Theme counts reflect the explicit tags assigned to each synthetic feedback item.

Production implementation must document survey population, sampling, response bias, time windows, channel normalization, language coverage and confidence. Do not compare metrics across materially different populations without qualification.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
