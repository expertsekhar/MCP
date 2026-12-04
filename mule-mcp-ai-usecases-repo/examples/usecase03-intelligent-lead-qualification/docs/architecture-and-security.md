# Architecture and security

The assistant retrieves lead profiles and engagement signals from governed experience endpoints. MuleSoft can orchestrate CRM and marketing-automation System APIs through a Process API, while the Experience API exposes only approved fields and qualification summaries.

Production safeguards: validate identity and role; enforce region, business-unit and record-level authorization; honor consent and suppression preferences before any outreach workflow; minimize personal data; retain provenance and scoring explanations; audit access; apply rate limits; and protect against prompt injection in free-text CRM fields. Do not treat a score as an automated decision or permission to contact. Require human review and legal/privacy approval for consequential segmentation or outreach.

All data and scores here are synthetic and illustrative.
