# Use Case 19 — AI Enterprise Project & Portfolio Management Assistant

A read-only, synthetic-data reference implementation for project health, milestones, resource allocation, delivery risks, dependencies, budgets and portfolio insights.

> Demonstration only. All project and financial records are synthetic. Health ratings and risk flags are fixture values or transparent deterministic rules, not predictive project analytics. Budget figures are illustrative and are not accounting records. No project updates, approvals, staffing changes or financial transactions are supported.

## Architecture

`Project tools / PMO / finance / resource systems → MuleSoft System & Process APIs → portfolio Experience API → MCP tools → AI assistant`

The FastAPI backend provides a mock service. The MCP facade is transport-neutral. MuleSoft assets are implementation scaffolding and have not been certified against a live runtime.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, execute `python tests/api_probe.py`.

## APIs

- `GET /api/health`
- `GET /api/projects`
- `GET /api/projects/{project_id}`
- `GET /api/milestones`
- `GET /api/resources`
- `GET /api/dependencies`
- `GET /api/risks`
- `GET /api/portfolio/summary`
- `GET /api/portfolio/exceptions`

## MCP tools

- `list_projects(status?, health?)`
- `get_project(project_id)`
- `list_milestones(project_id?)`
- `list_resource_allocations(project_id?)`
- `list_dependencies(project_id?)`
- `list_delivery_risks(project_id?)`
- `get_portfolio_summary()`
- `get_portfolio_exceptions()`

## Metric definitions and limitations

- Budget variance = actual cost − approved budget; a positive value indicates overrun.
- Schedule variance in this fixture is a status field, not earned-value management (EVM).
- Resource allocation percentages are supplied fixture values; they are not capacity-planning calculations.
- Project health labels are curated synthetic values. Production health scoring needs an approved methodology, data lineage and human ownership.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
