# Use Case 20 — AI Enterprise Sales & Marketing Intelligence Assistant

A read-only reference implementation for campaign performance, lead conversion, pipeline attribution, customer segmentation, sales productivity and illustrative marketing ROI.

**Data and limitations:** All records are synthetic. Attribution and segment labels are curated fixture fields; this is not a multi-touch attribution model or predictive segmentation engine. Revenue attributed to campaigns is illustrative, not recognized revenue. No CRM updates, campaign launches, customer outreach, pricing or sales commitments are supported.

## Architecture

CRM / marketing automation / web analytics / finance → MuleSoft System APIs → sales & marketing Process APIs → Experience API → MCP tools → AI assistant.

The FastAPI backend is a local mock. The MCP facade is transport-neutral. MuleSoft assets are scaffolding and are not runtime-certified.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open `http://127.0.0.1:8000/docs`. Run `pytest -q`; run `python tests/api_probe.py` with the API started.

## APIs

- `GET /api/health`
- `GET /api/campaigns`, `/api/campaigns/{campaign_id}`
- `GET /api/leads`, `/api/leads/{lead_id}`
- `GET /api/segments`
- `GET /api/opportunities`
- `GET /api/sales/performance`
- `GET /api/marketing/roi`
- `GET /api/marketing/exceptions`

## MCP tools

`list_campaigns`, `get_campaign`, `list_leads`, `get_lead`, `list_customer_segments`, `list_opportunities`, `get_sales_performance`, `get_campaign_roi`, `get_marketing_exceptions`.

## Metric definitions

- Lead conversion rate = converted leads / total leads.
- Campaign ROI = (fixture-attributed revenue − campaign spend) / campaign spend × 100.
- Opportunity weighted pipeline = sum(amount × probability).
- Sales attainment = closed-won amount / target.
- Segment membership is a supplied synthetic classification, not inferred by an ML model.

See `docs/` for architecture, security and MuleSoft implementation notes.
