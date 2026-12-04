# Architecture

User / AI assistant -> MCP host -> MCP SDK transport adapter (to configure) -> allow-listed procurement tools -> MuleSoft Process/System APIs -> ERP, sourcing and supplier platforms.

The FastAPI service and JSON fixtures simulate the backend for local learning. In production, MuleSoft should orchestrate ERP/procurement connectivity, canonicalize supplier/PR/PO objects, enforce policies, handle retries and expose observability. The MCP adapter must forward authenticated identity and tenant/legal-entity context. Tool output should include source timestamps and system-of-record references in a production implementation.
