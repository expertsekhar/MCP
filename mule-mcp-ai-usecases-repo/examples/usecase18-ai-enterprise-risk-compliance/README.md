# Use Case 18 — AI Enterprise Risk & Compliance Assistant

A read-only, synthetic-data reference implementation for enterprise risk registers, control monitoring, compliance evidence discovery, audit findings and remediation visibility.

> Demonstration only. All records are synthetic. Risk ratings and status indicators are fixture values or transparent deterministic rules, not a certified risk-scoring model or compliance opinion. This project does not certify regulatory compliance, approve exceptions or execute remediation.

## Architecture

`Risk / control / audit sources → MuleSoft System & Process APIs → governance data services → MCP tools → AI assistant → cited risk and compliance insights`

FastAPI provides the mock service. The MCP facade is transport-neutral. MuleSoft assets are an implementation scaffold and have not been certified against a live runtime.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run tests with `pytest -q`; with the API running, run `python tests/api_probe.py`.

## APIs

- `GET /api/health`
- `GET /api/risks`
- `GET /api/risks/{risk_id}`
- `GET /api/controls`
- `GET /api/controls/{control_id}`
- `GET /api/evidence`
- `GET /api/audit/findings`
- `GET /api/compliance/summary`
- `GET /api/remediation/overdue`

## MCP tools

- `list_risks(status?, rating?)`
- `get_risk(risk_id)`
- `list_controls(status?)`
- `get_control(control_id)`
- `list_compliance_evidence(control_id?)`
- `list_audit_findings(status?)`
- `get_compliance_summary()`
- `get_overdue_remediation()`

## Governance

Keep inherent risk, residual risk, control design, control operating effectiveness and audit findings as distinct concepts. This demo does not calculate residual risk from control effectiveness. A production implementation must define the approved risk methodology, control taxonomy, evidence standards, ownership, review cadence, risk appetite and escalation rules.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
