# Security and procurement governance

- Treat supplier, pricing, contract, requisition and purchase-order data as confidential.
- Enforce role, legal entity, cost centre, purchasing category, delegation-of-authority and segregation-of-duties checks server-side.
- The model may explain approval status but must never approve, reject, amend or release an order.
- Keep the tool set read-only; do not expose supplier onboarding, PO creation, contract changes or payment release.
- Audit principal, tool, record scope, purpose, timestamp and outcome.
- Validate identifiers and filter values; apply timeouts, rate limits, response-size limits and downstream circuit breakers.
- Mask bank, tax and personal information; use synthetic data in this starter.
- Flag potential budget variance and delivery risk as signals for human review, not definitive procurement decisions.

Pytest covers deterministic API behavior and fixture totals. The API probe needs a running server. Mule XML is scaffolding and has not been certified against a live Mule runtime.
