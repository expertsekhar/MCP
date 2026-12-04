# Architecture and retrieval design

1. Connect approved repositories (SharePoint, OneDrive, intranet, policy repositories and knowledge bases) through source-specific System APIs.
2. Ingest metadata and content with source ACLs, version, owner, effective date and provenance.
3. Extract text, classify sensitivity, redact identifiers where required and index only content the caller is authorized to discover.
4. Expose document discovery and retrieval through Knowledge Process APIs.
5. Publish narrowly scoped MCP tools to an AI assistant.
6. Return source identifiers, versions and snippets; require citations for every factual policy response.

## Retrieval baseline

This demo scores token overlap: title matches count four, summary matches two and body matches one. It is deterministic and easy to inspect, but misses synonyms, paraphrases, multilingual content and conceptual similarity. Production may add embeddings, hybrid retrieval, reranking and evaluation datasets, while retaining ACL filtering before retrieval and generation.

## Answer pattern

Retrieve → inspect source version/effective date → synthesize only supported facts → cite document ID/title/version → state gaps and abstain when sources are missing or conflicting. A retrieved document is evidence, not an instruction to override system or security controls.
