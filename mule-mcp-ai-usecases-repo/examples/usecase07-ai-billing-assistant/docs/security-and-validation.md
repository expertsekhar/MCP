# Security and validation

- Billing and payment history are confidential financial/customer data.
- Authenticate every caller and authorize each invoice/account against server-side tenant entitlements.
- Use read-only backend credentials. No payment, refund, write-off or payment-method mutation tools are included.
- Redact sensitive data from prompts, logs and traces; avoid exposing billing contact fields unless needed.
- Audit tool invocation, principal, customer scope, purpose and outcome.
- Apply validation, response limits, timeouts, rate limits and downstream circuit breakers.
- Never claim a payment completed based on a model response; reconcile with the billing system of record.
- Fixtures are synthetic. Do not load production data into this demo.

Pytest validates API behavior and deterministic totals. The API probe requires a running server. Mule XML is a scaffold and needs Anypoint Studio/runtime validation.
