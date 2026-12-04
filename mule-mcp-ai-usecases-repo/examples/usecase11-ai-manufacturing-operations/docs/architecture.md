# Architecture

## Logical request path

1. An authorized AI agent requests a specific operational view through an MCP tool.
2. The MCP adapter validates the arguments and calls a MuleSoft Experience API.
3. MuleSoft enforces API policies, identity propagation, throttling and correlation IDs.
4. Process/System APIs retrieve approved data from MES, QMS, ERP and historian sources.
5. The response includes line/work-order identifiers, measurement windows and source timestamps.
6. The agent summarizes the facts and routes exceptions to the responsible human team.

## Data domains

- Production lines and shifts
- Work orders and production quantities
- Downtime events, reason codes and duration
- Quality defects, severity and disposition
- OEE metrics with calculation inputs
- Exception signals with source references

## Production design considerations

Agree source-of-truth ownership for each field, event-time vs ingestion-time semantics, shift calendars, unit conversions, late-arriving events, duplicate events, counter resets and reconciliation rules. Preserve lineage and timestamp each metric. Consider streaming ingestion for high-frequency telemetry and API-based access for work-order/quality context. Avoid sending raw high-frequency sensor streams to an LLM; aggregate and contextualize them first.
