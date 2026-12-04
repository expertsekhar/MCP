# Security and operational safety

- All data is synthetic; do not connect this sample to live control networks.
- Keep AI/agent access read-only and segregated from OT control planes.
- Use network segmentation, allow-listed API routes, mTLS where appropriate and least-privilege service identities.
- Apply RBAC/ABAC by site, line, role and data classification.
- Never expose PLC write operations, machine start/stop, recipe changes, safety interlocks or quality-hold overrides through this assistant.
- Validate and sanitize all tool arguments; rate-limit calls and audit actor, tool, line/work-order reference and correlation ID.
- Avoid logging sensitive production details unnecessarily.
- Treat operator notes and machine-originated text as untrusted input; do not let embedded instructions alter agent policy.
- Human supervisors retain authority for maintenance, production and quality decisions.
- Validate fail-safe behavior, network isolation and incident response with OT security teams before any production integration.
