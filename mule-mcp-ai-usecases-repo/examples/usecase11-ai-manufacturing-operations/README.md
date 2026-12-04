# Use Case 11 — AI Manufacturing Operations Assistant

A read-only reference implementation for production visibility, work-order tracking, machine downtime, quality defects, OEE snapshots and manufacturing exceptions.

> All records are synthetic. OEE and exception indicators are calculated from the supplied demonstration data; they are not a replacement for validated plant historians, MES, QMS or ERP records.

## Architecture

`AI Agent → MCP tools → MuleSoft Experience/API layer → Manufacturing Operations API → MES / QMS / historian / ERP adapters`

The FastAPI service is an executable mock backend. The MCP facade is transport-neutral and is not wired to a production MCP SDK transport. The MuleSoft XML/Maven project is an implementation scaffold and has not been validated on a live Mule runtime.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Browse `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, run `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/production/lines`
- `GET /api/production/lines/{line_id}`
- `GET /api/work-orders`
- `GET /api/work-orders/{work_order_id}`
- `GET /api/downtime`
- `GET /api/quality/defects`
- `GET /api/oee`
- `GET /api/manufacturing/exceptions`

## MCP tool catalogue

- `list_production_lines()`
- `get_production_line(line_id)`
- `list_work_orders(status?)`
- `get_work_order(work_order_id)`
- `list_downtime(line_id?, status?)`
- `list_quality_defects(severity?)`
- `get_oee_snapshot(line_id?)`
- `get_manufacturing_exceptions()`

## OEE calculation

For each line, the demo computes:
- Availability = operating time / planned production time
- Performance = (ideal cycle time × total count) / operating time
- Quality = good count / total count
- OEE = Availability × Performance × Quality

Inputs are fixture values and the calculation is illustrative. Production implementations must define planned-time exclusions, ideal cycle time, shift boundaries, counter resets, scrap/rework treatment and source-of-truth ownership with Operations.

## Safety and scope

This is read-only. It does not start/stop machines, change PLC settings, release work orders, alter recipes, override quality holds or acknowledge safety interlocks. Any operational action requires authenticated plant workflow, role-based authorization, safety validation and explicit human approval.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
