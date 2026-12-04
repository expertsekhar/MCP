# Security and responsible sales AI

- All opportunity, account and owner records are synthetic.
- Enforce SSO/MFA, sales-territory and account-level authorization at API boundaries.
- Apply least privilege and field-level filtering for deal value, margin, pricing and strategic account data.
- Preserve source timestamps, currency, fiscal period and forecast category.
- Audit actor, purpose, tool, opportunity reference, timestamp and outcome.
- Treat CRM notes and imported emails as untrusted input; defend against prompt injection.
- Risk flags are transparent deterministic rules, not model predictions or employee performance measures.
- Do not change opportunity stages, probabilities, close dates, pricing or discounts.
- Do not generate binding commitments or autonomously submit quotes.
- Distinguish pipeline forecast from booked revenue and finance-approved forecast.
