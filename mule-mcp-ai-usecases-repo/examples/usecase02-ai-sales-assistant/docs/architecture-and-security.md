# Architecture and security

The assistant consumes governed experience endpoints. A MuleSoft process layer can orchestrate CRM account, opportunity and campaign APIs, while system APIs encapsulate Salesforce/CRM-specific access. The MCP facade maps named tools to the same read-only service functions.

Production controls: authenticate callers; authorize each tool and account record; scope data by tenant/region/role; minimize sensitive contact and commercial data; audit queries with correlation IDs; apply rate limits and bounded responses; treat CRM notes as untrusted input; and require human approval for any future CRM mutation.

All repository records are synthetic. No live CRM is connected. Forecast weighting is a deterministic fixture calculation, not a predictive model.
