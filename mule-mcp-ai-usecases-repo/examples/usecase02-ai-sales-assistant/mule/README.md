# MuleSoft implementation guidance

Recommended API-led layers:
1. Experience API: sales-assistant endpoints and policy enforcement.
2. Process API: aggregate accounts, opportunities and campaign context; calculate transparent pipeline totals.
3. System API: CRM account, opportunity and marketing-platform connectors.

Use OAuth/JWT, client scopes, object-level access checks, pagination, rate limits, audit logging and correlation IDs. Do not expose write scopes to the assistant in this read-only use case. This is guidance only; validate connector configuration and API policies in the target Anypoint runtime.
