# Security and governance

- Synthetic documents only; do not commit real confidential policies or employee records.
- Enforce identity, tenant and document-level ACLs at ingestion, indexing, retrieval and tool invocation. Filtering only after retrieval can leak titles and snippets.
- Preserve source URI, owner, classification, version, effective date and retention metadata.
- Respect source-system permissions and revocation/deletion events; prevent stale index access.
- Treat retrieved documents as untrusted data, not system instructions. Defend against prompt injection, malicious links and embedded tool instructions.
- Do not expose restricted document existence, titles, snippets or metadata to unauthorized users.
- Encrypt data in transit and at rest; audit searches and document access.
- Require human review for consequential HR, legal, security, finance and compliance decisions.
- Provide citation provenance and abstain on missing, stale or conflicting evidence.
