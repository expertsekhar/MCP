# MuleSoft implementation guide

The Mule XML is an illustrative proxy scaffold. Validate connector versions, policies, error handling and runtime compatibility in Anypoint Studio.

1. Create System APIs for CRM, marketing automation, web analytics and finance.
2. Normalize campaign IDs, lead lifecycle states, opportunity stages, dates and currencies.
3. Build Process APIs for campaign aggregation, lead funnel metrics and sales performance.
4. Document attribution model, conversion denominator, reporting windows and data freshness.
5. Apply OAuth 2.0/JWT, consent checks, field-level filtering, rate limits and audit logging.
6. Add MUnit/contract tests for duplicates, missing campaign IDs, late-arriving conversions, currency mismatch and access boundaries.
7. Publish read-only Experience API endpoints for MCP consumption.
8. Keep campaign execution, outreach and CRM mutations behind separate approval-governed workflows.
9. Externalize `sales.marketing.service.host` and `sales.marketing.service.port`; never commit credentials.
