# Architecture and design

## Logical flow

1. An authenticated AI agent requests a narrowly scoped contract capability.
2. The MCP adapter validates tool arguments and invokes the MuleSoft API.
3. MuleSoft applies API policies, routing, throttling and audit correlation.
4. Contract Intelligence service returns structured metadata and evidence references.
5. The agent summarizes results with contract ID, clause ID and source provenance.
6. A human contract owner or Legal reviewer makes the decision.

## Data domains

- Contract master: parties, type, status, dates, owner and renewal metadata.
- Clause register: clause taxonomy, extracted text, source document/page and review status.
- Obligation register: accountable owner, due date, status and evidence.
- Risk indicators: transparent rules, severity, reason and reviewer disposition.

## Design decisions

- Read-only interface: no signature, amendment, approval, termination or notice dispatch.
- Deterministic demo risk rules: explainable and reproducible.
- Synthetic fixtures: safe for local development.
- Transport-neutral MCP facade: isolates business tool contracts from SDK version/transport decisions.

## Production considerations

Introduce document versioning, source-span citations, idempotent ingestion, event-driven renewal reminders, tenant isolation, fine-grained authorization, audit logs, observability, data retention and disaster recovery. Treat extracted clauses as untrusted input and preserve the original document as the system of record.
