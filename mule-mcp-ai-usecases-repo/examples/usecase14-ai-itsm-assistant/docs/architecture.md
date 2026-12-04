# Architecture

## Logical flow

IT user → authenticated AI agent → scoped MCP tool → MuleSoft Experience API → ITSM Process API → ITSM platform, CMDB and knowledge repositories.

## Domain boundaries

- Incident service: record discovery, status and priority filters.
- Request service: service request status and fulfilment visibility.
- Change service: approved/scheduled change calendar visibility.
- SLA service: elapsed time compared with target thresholds.
- Knowledge service: search over approved support articles.
- Operations summary: aggregate operational indicators.

Production responses should include source system, last-updated timestamp, owning service, record ACL and correlation ID. The AI agent should summarize evidence and cite ticket/article identifiers, not infer root cause as fact.
