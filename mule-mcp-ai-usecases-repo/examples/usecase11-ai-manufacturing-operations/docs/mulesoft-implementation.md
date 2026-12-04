# MuleSoft implementation guide

The XML is a starter scaffold. Validate connector versions, listener configuration, property resolution, error handling and API specifications in the target Anypoint Studio and Mule runtime version.

1. Define Experience API resources for lines, work orders, downtime, quality, OEE and exceptions.
2. Implement Process APIs to normalize MES/QMS/ERP/historian data.
3. Keep System APIs vendor-specific and isolate plant protocols from agent-facing interfaces.
4. Apply OAuth 2.0/JWT, client application policies, rate limiting and threat protection in API Manager.
5. Propagate site/line authorization context and correlation IDs.
6. Expose only aggregated, approved metrics to MCP tools.
7. Add MUnit, API contract, authorization, resilience and load tests.
8. Deploy first to a segregated non-production environment and conduct OT security review before production access.

Set `manufacturing.service.host` and `manufacturing.service.port` as environment properties. Never hard-code secrets or permit agent traffic to reach PLC/control endpoints.
