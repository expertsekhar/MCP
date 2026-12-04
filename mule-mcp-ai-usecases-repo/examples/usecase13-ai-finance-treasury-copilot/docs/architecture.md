# Architecture

## Logical flow

Finance user → authenticated AI agent → narrowly scoped MCP tool → MuleSoft Experience API → Process API → ERP/TMS/bank-feed System APIs.

The demo uses a local synthetic fixture. In production, separate booked ledger facts from forecasts, pending items and external bank-feed observations. Every value should carry currency, legal entity, as-of timestamp, source system, reconciliation state and classification.

## Domain services

- Receivables: invoice-level outstanding, due dates and exception status.
- Payables: supplier bills, due dates and payment schedule status.
- Cash flow: expected inflows/outflows and forecast closing position.
- Treasury positions: account-scoped balance snapshots from authorized bank feeds.
- Liquidity forecast: period-based forecast with explicit assumptions.
- Exceptions: overdue, disputed and other policy-defined anomalies.

Use canonical identifiers, idempotent ingestion, currency normalization and reconciliation controls. The AI layer explains and summarizes; it does not execute treasury actions.
