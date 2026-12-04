# Security and financial controls

- All data is synthetic and illustrative; do not connect this sample to production banking or ERP data without a full control review.
- Enforce SSO/MFA, RBAC, legal-entity and account-level authorization at API boundaries.
- Apply least privilege, field-level filtering, secrets management, encryption and network segmentation.
- Preserve lineage, as-of timestamps, source system, currency and booked/forecast classification.
- Audit actor, purpose, tool, entity/account scope, timestamp and outcome without unnecessarily logging sensitive financial data.
- Treat invoice descriptions, supplier content and imported narratives as untrusted input; defend against prompt injection.
- No payment initiation, bank transfer, journal posting, reconciliation write-back, approval or account maintenance.
- Require maker-checker approval and established ERP/TMS workflows for all financial transactions.
- Forecasts are not actual cash positions; never present synthetic or projected values as bank-confirmed balances.
