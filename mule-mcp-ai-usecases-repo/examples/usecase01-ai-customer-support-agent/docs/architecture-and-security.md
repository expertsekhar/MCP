# Architecture and security

The assistant calls an experience API; the API validates identity and authorization, invokes support-domain process APIs, and returns minimized ticket/customer context. The MCP facade maps named tools to the same service functions. MuleSoft should own upstream connectivity, policy enforcement, transformation and audit propagation.

## Controls for a real deployment
- Authenticate the assistant/client and authorize each tool independently.
- Enforce customer/tenant record-level access before retrieval.
- Minimize PII in tool outputs; mask contact details and secrets.
- Apply rate limits, input validation, timeouts and bounded result sizes.
- Propagate correlation IDs; audit principal, tool, record scope and outcome.
- Treat ticket text as untrusted data; defend against prompt injection.
- Keep write operations out of scope; require human approval for future consequential actions.

Synthetic fixtures only. No production system is connected.
