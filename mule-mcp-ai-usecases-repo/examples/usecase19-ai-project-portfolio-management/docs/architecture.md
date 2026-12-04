# Architecture and portfolio semantics

Project management systems, financial systems and resource tools → MuleSoft System APIs → portfolio Process APIs → Portfolio Experience API → MCP tools → AI assistant.

Keep project, milestone, dependency, risk, resource and financial data domains separate and preserve source-system identifiers.

## Sample calculations

Portfolio budget is the sum of approved project budgets in the fixture. Actual cost is the sum of project actual-cost values. Budget remaining is budget minus actual cost. Budget variance is actual cost minus budget; positive means overrun. These aggregate totals do not represent cash flow or accounting ledger balances.

Project health is a curated field. The sample exception endpoint flags red health, at-risk/delayed schedule status, budget overrun, overdue milestones and blocked/at-risk dependencies. It does not predict project failure or calculate earned value.
