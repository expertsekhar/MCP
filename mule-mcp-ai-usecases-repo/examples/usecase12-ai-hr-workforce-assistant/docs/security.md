# Privacy, security and responsible HR AI

- All fixtures are synthetic; do not use real employee data in this sample.
- Treat employee data as personal data and apply purpose limitation, minimisation and retention rules.
- Enforce SSO, MFA, RBAC/ABAC and employee/manager relationship checks at the service layer, not only in the agent prompt.
- Restrict leave balances and training details to the employee and authorized HR/manager roles.
- Do not expose compensation, health, family, identity, disciplinary or other sensitive attributes in the assistant.
- Avoid individual performance scoring, candidate ranking, promotion recommendations or automated employment decisions.
- Do not approve leave or modify HR records through these read-only tools.
- Audit actor, purpose, tool, employee reference, timestamp and outcome; avoid logging unnecessary personal data.
- Treat free-text employee and policy content as untrusted input; prevent prompt injection from changing system policy.
- Require HR human review for policy interpretation and all employment-impacting decisions.
