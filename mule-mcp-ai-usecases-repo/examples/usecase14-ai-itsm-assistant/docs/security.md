# Security and operational safeguards

- All fixtures are synthetic; do not connect this sample to production ITSM without security review.
- Enforce SSO/MFA, RBAC, service ownership and record-level ACLs at API boundaries.
- Restrict incident details and service request data to authorized support groups and requesters.
- Treat ticket descriptions, comments, attachments and knowledge articles as untrusted input; defend against prompt injection.
- Do not expose secrets, credentials, tokens, vulnerability exploit details or unnecessary personal information.
- No incident creation/update/closure, request fulfilment, access grant, change approval, deployment or remediation action.
- Emergency and production changes remain within established change-management and incident-command processes.
- Audit actor, purpose, tool, record reference, timestamp and outcome.
- Clearly distinguish SLA breach calculations from authoritative ITSM SLA engine outcomes; production rules must account for business calendars, pause states and service-specific policies.
