# Architecture

User / AI assistant -> MCP host -> MCP transport adapter (to configure) -> allow-listed read-only billing tools -> MuleSoft System API -> Billing platform.

The demo runs FastAPI as a mock System API backed by synthetic JSON. In production, MuleSoft should own backend connectivity, canonical mapping, policy enforcement, retries and observability. The MCP adapter must propagate authenticated identity and tenant context; do not trust model-supplied customer IDs as authorization.
