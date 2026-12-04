# Architecture

## Logical flow

1. Employee or manager authenticates through the enterprise identity provider.
2. The agent invokes a narrowly scoped MCP tool.
3. MuleSoft validates identity, role, purpose and employee-level authorization.
4. HR Experience/Process APIs retrieve permitted data from HRIS, LMS or policy repositories.
5. The response returns only the minimum fields needed for the request.
6. The agent explains the result and directs transactional requests to the approved HR workflow.

## Domain boundaries

- Employee directory: business contact and organizational attributes only.
- Leave balance: employee-scoped balance snapshot with effective/as-of date.
- Workforce summary: aggregate counts, not individual-level ranking.
- Skills inventory: declared skills for internal discovery; not a competency assessment.
- Training: course completion records and status.
- HR policies: approved policy metadata and searchable summaries.

Production implementations should retain source references, effective dates, access decisions, audit IDs and freshness indicators. Separate employee self-service, manager access and HR administrator scopes.
