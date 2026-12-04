# Architecture — Use Case 06

1. AI agent / MCP client requests a customer profile or insight.
2. MCP facade exposes read-only, narrowly scoped customer tools.
3. MuleSoft API layer orchestrates System APIs and applies enterprise policies.
4. CRM, sales, support, billing and interaction sources contribute to a unified profile.
5. Insight service returns transparent metrics and deterministic risk indicators.

The included FastAPI service uses a local synthetic JSON fixture for repeatable tests. The MuleSoft XML is a scaffold and intentionally signals where secured backend API composition and DataWeave transformations must be implemented.
