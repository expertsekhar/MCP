# Use Case 17 — AI Enterprise Knowledge Management Assistant

A read-only reference implementation for enterprise document discovery, keyword retrieval, policy Q&A context, document classification and governed knowledge access through MCP.

> Demo only: all documents and policies are synthetic. Retrieval uses deterministic token matching, not embeddings or semantic/vector search. The sample does not generate authoritative policy answers and must not be treated as a source of legal, HR, security or compliance advice.

## Architecture

`Knowledge sources → ingestion & classification → access-control filtering → Knowledge Process API → MCP tools → AI assistant → cited answer`

The demo provides a FastAPI mock API, a transport-neutral MCP facade and an illustrative MuleSoft scaffold. It deliberately returns source snippets and metadata so an AI client can formulate answers with document references.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open `http://127.0.0.1:8000/docs`; run `pytest -q`. With the API running, execute `python tests/api_probe.py`.

## APIs

- `GET /api/health`
- `GET /api/documents`
- `GET /api/documents/{document_id}`
- `GET /api/search?q=...`
- `GET /api/policies`
- `GET /api/knowledge/categories`
- `GET /api/knowledge/summary`

## MCP tools

- `list_documents(category?, classification?)`
- `get_document(document_id)`
- `search_knowledge(query, category?)`
- `list_policies()`
- `get_policy_context(policy_id)`
- `list_knowledge_categories()`
- `get_knowledge_summary()`

## Retrieval and answer-grounding

The search endpoint tokenizes the query, scores matching title/summary/content tokens and returns a short snippet with document ID, title, version, owner, classification and source path. This is a simple baseline, not semantic retrieval. An LLM should cite only returned sources, distinguish missing evidence from inference and abstain when the evidence is insufficient.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
