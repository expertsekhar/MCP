# Finance security and governance

- Treat invoice, customer, payment, bank and cash-flow information as confidential financial data.
- Enforce authentication, authorization, legal-entity and role scope in the service layer; never rely on prompt instructions for access control.
- Keep the starter read-only: no journal posting, invoice mutation, payment initiation, refund, bank-detail change or transaction approval.
- Require dual control / segregation of duties for financial actions in any future write-enabled design.
- Audit principal, tool, record scope, purpose, timestamp, source system and outcome.
- Mask account identifiers and personal information; use secure secrets, TLS, rate limits, timeouts and response-size limits.
- Distinguish accounting facts from estimates. The cash-flow fixture is explicitly illustrative and must not be presented as a bank balance or ledger truth.
- Escalate disputes, overdue balances and unapplied receipts to authorized finance personnel; the AI must not make accounting adjustments.

Fixtures are synthetic. Tests validate the local mock API only, not a live ERP, payment gateway, MCP transport or Mule runtime.
