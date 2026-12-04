# MuleSoft implementation guide

The XML is an illustrative scaffold only. Validate connector versions, dependencies, property resolution, error handling and listener configuration in Anypoint Studio and the target Mule runtime.

1. Define Experience APIs for employee self-service, service desk analysts and operations leadership.
2. Build Process APIs for incidents, requests, changes, SLA metrics and knowledge.
3. Integrate System APIs with the selected ITSM platform, CMDB and approved knowledge source.
4. Apply OAuth 2.0/JWT, API Manager policies, rate limits and threat protection.
5. Propagate identity and enforce record ACLs; do not rely on agent prompts for authorization.
6. Include source timestamps, correlation IDs and canonical record references.
7. Add MUnit and contract tests for authorization, stale data, pagination and error conditions.
8. Keep write operations outside the AI assistant and route them through established ITSM workflows.

Set `itsm.service.host` and `itsm.service.port` as environment properties. Never hard-code credentials.
