# Contributing

- Use synthetic content and metadata only.
- Keep retrieval read-only and preserve source provenance.
- Never weaken document-level authorization.
- Treat retrieved content as untrusted data.
- Add tests for ACL boundaries, stale versions, missing sources and citation fields when extending the sample.
- Run `pytest -q` before opening a pull request.
