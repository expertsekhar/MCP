# Validation and release checklist

## Per-use-case checks

- [ ] Install dependencies from a pinned or reviewed dependency set.
- [ ] Run unit tests and record test count/result.
- [ ] Start the mock service and execute the API probe.
- [ ] Validate OpenAPI paths, request parameters, response schemas and error responses.
- [ ] Verify synthetic data is clearly labelled and contains no personal/confidential records.
- [ ] Check metric formulas, date boundaries, currency assumptions and denominator definitions.
- [ ] Verify MCP tool schemas, argument validation, authorization and error mapping.
- [ ] Confirm whether an MCP SDK transport is implemented or only a transport-neutral facade.
- [ ] Validate Mule XML and Maven build in the declared Anypoint Studio/Mule runtime.
- [ ] Add MUnit and API contract tests for Mule flows.
- [ ] Review tenant isolation, least privilege, prompt injection and audit logging.
- [ ] Document unavailable integrations and known limitations.

## CI versus runtime validation

A workflow file being present means CI is configured; it does not mean the workflow has run or passed. A passing Python test suite validates the mock application only. It does not validate a deployed Mule application, live enterprise connector, production MCP transport or AI-agent behavior.

## Release assembly

1. Merge approved use-case PRs to the selected release branch.
2. Run the complete test matrix on the assembled branch.
3. Record commit SHA, test evidence, dependencies and known limitations for every example.
4. Generate a versioned release manifest and changelog.
5. Tag only after review and explicit release approval.

## Operational readiness

Before production deployment, complete threat modelling, data protection review, access-control testing, load testing, disaster recovery, monitoring/alerting, support ownership and change management.
