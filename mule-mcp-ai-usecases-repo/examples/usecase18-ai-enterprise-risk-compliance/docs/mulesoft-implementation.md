# MuleSoft implementation guide

The Mule XML is an illustrative proxy scaffold. Validate connector versions, dependency configuration, error handling, API Manager policies and target runtime compatibility in Anypoint Studio.

1. Integrate GRC, audit, security and evidence repositories through System APIs.
2. Normalize risk, control, evidence and finding identifiers without collapsing domain semantics.
3. Build Process APIs for risk-to-control relationships, evidence status and remediation visibility.
4. Apply OAuth 2.0/JWT, role/attribute policies and record-level authorization.
5. Expose read-only Experience APIs and narrowly scoped MCP tools.
6. Add MUnit and contract tests for authorization, stale evidence, missing evidence, overdue dates and data lineage.
7. Require human approvals in the source GRC workflow; do not implement approvals in the assistant.
8. Set `governance.service.host` and `governance.service.port` as environment properties. Never hard-code credentials.
