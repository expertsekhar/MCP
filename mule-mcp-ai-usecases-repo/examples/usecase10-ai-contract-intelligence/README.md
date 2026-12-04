# Use Case 10 — AI Contract Intelligence Assistant

A practical, read-only reference implementation for contract discovery, clause search, obligation tracking, renewal visibility and deterministic risk indicators.

> **Important:** All records are synthetic. This example does not provide legal advice, determine enforceability, or approve contracts. Human Legal/Procurement review remains mandatory.

## Architecture

`AI Agent → MCP tools → MuleSoft Experience/API layer → Contract Intelligence service → Contract repository`

The included FastAPI service is an executable mock backend. The MCP facade is transport-neutral and demonstrates tool contracts; it is not yet wired to a production MCP SDK/transport. The MuleSoft XML and Maven files are an Anypoint Studio implementation scaffold and have not been validated on a live Mule runtime.

## Quick start

```bash
cd examples/usecase10-ai-contract-intelligence
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open `http://127.0.0.1:8000/docs`. Run tests with `pytest -q`; run the API probe with `python tests/api_probe.py`.

## API

- `GET /api/health`
- `GET /api/contracts`
- `GET /api/contracts/{contract_id}`
- `GET /api/contracts/{contract_id}/clauses`
- `GET /api/clauses/search?q=...`
- `GET /api/obligations`
- `GET /api/renewals`
- `GET /api/contracts/risks/summary`

## MCP tool catalogue

- `list_contracts(status?, contract_type?)`
- `get_contract(contract_id)`
- `search_contract_clauses(query, contract_id?)`
- `list_obligations(status?, owner?)`
- `get_renewal_calendar(days_ahead?)`
- `get_contract_risk_summary()`

## Risk rules in this demo

Indicators are transparent rules over curated fixture metadata: high-risk clause tags, missing required metadata, obligations marked overdue, and renewals within 90 days. These are triage signals only—not legal conclusions or an AI-generated legal opinion.

## Production extension points

1. Add secure document ingestion, malware scanning, OCR and layout-aware extraction.
2. Persist source document, extracted text, page/paragraph coordinates and immutable provenance.
3. Add a versioned clause taxonomy and human-reviewed extraction workflow.
4. Use an approved LLM for candidate clause classification with confidence, evidence spans and citations to source pages.
5. Add RBAC/ABAC, tenant isolation, encryption, retention/legal hold and audit trails.
6. Connect real MCP SDK transport and MuleSoft API Manager policies; add contract tests and runtime deployment validation.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
