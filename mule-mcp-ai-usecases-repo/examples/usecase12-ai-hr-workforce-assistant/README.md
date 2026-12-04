# Use Case 12 — AI HR & Workforce Assistant

A read-only reference implementation for employee directory lookup, leave-balance visibility, workforce analytics, skills inventory, training records and HR policy discovery.

> All records are synthetic. This is a demonstration, not an HR system of record. It does not approve leave, change employee data, make hiring or performance decisions, or determine employee eligibility.

## Architecture

`AI Agent → MCP tools → MuleSoft Experience/API layer → Workforce API → HRIS / LMS / policy repository`

The FastAPI service is an executable mock backend. The MCP facade is transport-neutral and is not connected to a production MCP SDK transport. The MuleSoft XML/Maven project is a scaffold, not a runtime-certified application.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, execute `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/employees`
- `GET /api/employees/{employee_id}`
- `GET /api/leave-balances`
- `GET /api/workforce/summary`
- `GET /api/skills`
- `GET /api/training`
- `GET /api/policies`
- `GET /api/policies/{policy_id}`

## MCP tools

- `list_employees(department?)`
- `get_employee(employee_id)`
- `get_leave_balance(employee_id)`
- `get_workforce_summary(department?)`
- `search_skills(skill, department?)`
- `list_training_records(employee_id?)`
- `search_hr_policies(query)`

## Privacy and responsible use

Employee information is personal data. Production deployments must enforce purpose limitation, data minimisation, role/attribute-based access, tenant boundaries, retention controls and audit trails. The demo deliberately excludes sensitive personal attributes and individual performance scoring. An agent must not infer protected characteristics or make employment decisions. Leave approval and changes to HR records must remain in approved HR workflows with human authorization.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
