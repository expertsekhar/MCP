# MuleSoft implementation guide

The Mule XML is an illustrative HTTP proxy scaffold, not a certified deployable application. Validate connector versions, dependency configuration, error handling, API Manager policies and runtime compatibility in Anypoint Studio.

1. Build System APIs for each approved content source.
2. Build an ingestion Process API for metadata, content extraction, versioning and deletion events.
3. Integrate enterprise identity and propagate user/tenant claims to retrieval services.
4. Apply document ACL filters before search results or snippets are returned.
5. Expose Knowledge Experience APIs for listing, detail, search and policy context.
6. Apply OAuth 2.0/JWT, rate limits, audit logging and data classification policies.
7. Add MUnit and contract tests for ACL leakage, revoked permissions, stale versions, prompt injection and citation provenance.
8. Set `knowledge.service.host` and `knowledge.service.port` through environment properties; never hard-code secrets.
