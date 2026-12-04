# Architecture and security

Use an Experience API for order lookup and status, a Process API to orchestrate OMS/ERP and carrier System APIs, and System APIs to isolate source-specific contracts. The assistant should retrieve only the order and shipment fields required for the user task.

Production controls: authenticate users; enforce customer/account and business-unit authorization on every order; avoid exposing other customers' data; apply least-privilege scopes, audit logging, rate limits, timeouts and retries; validate carrier payloads; protect tracking identifiers; and redact sensitive fields. Treat free-text shipment events as untrusted input. This example is read-only and uses synthetic data only.
