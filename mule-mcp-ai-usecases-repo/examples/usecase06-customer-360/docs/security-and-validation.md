# Security, validation and production checklist

- Use synthetic data only in this sample.
- Enforce OAuth 2.0 / OIDC and least-privilege scopes.
- Apply TLS, API Manager policies, rate limits and payload validation.
- Redact contact, payment, account and other sensitive fields from logs and model context.
- Enforce tenant/customer-level authorization before returning profiles.
- Add audit trails for all tool invocations and retention controls for prompts/results.
- Keep tools read-only; require human approval for consequential actions.
- Treat risk flags as deterministic demo rules, not predictive scores or financial advice.

## Validation scope

Automated tests exercise the local FastAPI mock. The MCP facade is SDK/transport-neutral and is not a running MCP service. MuleSoft XML and Maven are project scaffolds only; compile/deploy in the target Anypoint environment and complete connector, policy, error-handling and DataWeave configuration before claiming runtime validation.
