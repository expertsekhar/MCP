# Architecture

Finance user / AI assistant -> MCP host -> selected MCP SDK transport adapter -> allow-listed read-only finance tools -> MuleSoft Process/System APIs -> ERP, billing, receivables and payment systems.

The FastAPI service and JSON fixtures simulate the backend for local learning. In production, MuleSoft should orchestrate source connectivity, normalize invoice/payment/customer data, apply pagination and resilience policies, and preserve source-system identifiers and timestamps. The MCP host should propagate authenticated principal and legal-entity context; tool responses must be scoped to that identity.
