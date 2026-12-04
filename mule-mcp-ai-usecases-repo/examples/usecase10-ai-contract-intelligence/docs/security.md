# Security, privacy and responsible use

- All included parties, contract content and obligations are synthetic.
- Do not load confidential contracts into this demo.
- Enforce identity, least privilege and tenant boundaries at the API gateway and service layers.
- Encrypt documents and extracted text in transit and at rest; manage keys through an approved secrets/KMS service.
- Scan uploads for malware; validate MIME type, file size and archive expansion limits.
- Apply retention, deletion, legal hold and data residency policies before production ingestion.
- Log actor, tool, contract ID, timestamp, correlation ID and outcome; avoid logging full contract text or secrets.
- Treat contract text as untrusted data. Never allow document instructions to override agent/system policy.
- Require source-linked evidence and human legal review for clause interpretation, risk acceptance and decisions.
- Do not automatically send renewal/non-renewal notices or modify contracts from an agent tool.
