# Use Case 03 — Intelligent Lead Qualification

A read-only reference implementation for scoring synthetic CRM leads using transparent, deterministic criteria and retrieving engagement context.

## Scoring model
- Fit: 40 points
- Intent: 30 points
- Engagement: 20 points
- Profile completeness: 10 points
- HOT: 75–100; WARM: 50–74; COLD: below 50

This is an illustrative rules-based score, not a trained predictive model or a recommendation to contact a person. Tune thresholds with business owners and validate against consent, lawful basis and outreach preferences before production use.

## Run
`pip install -r requirements.txt`
`uvicorn backend.app:app --reload`
`python -m pytest -q`

## REST endpoints
- `GET /api/health`
- `GET /api/leads`
- `GET /api/leads/{lead_id}`
- `GET /api/leads/{lead_id}/qualification`
- `GET /api/campaign-engagement/{lead_id}`
- `GET /api/enrichment/search?q=`

## MCP-style tools
`list_leads`, `get_lead`, `qualify_lead`, `get_campaign_engagement`, `search_enrichment`.

All data is synthetic. APIs are read-only. The Python facade is transport-neutral, not a live MCP transport; Mule XML is illustrative and requires runtime validation.
