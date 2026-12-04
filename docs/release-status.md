# Repository delivery status

Inventory date: 2026-12-04.

## Pull requests

| PR | Use case | Current state |
|---:|---|---|
| 1 | 06 — Customer 360 Insights | Merged |
| 2 | 07 — Billing Assistant | Merged |
| 3 | 08 — Procurement Assistant | Open |
| 4 | 09 — Finance Assistant | Open |
| 5 | 10 — Contract Intelligence | Open |
| 6 | 11 — Manufacturing Operations | Open |
| 7 | 12 — HR & Workforce | Open |
| 8 | 13 — Finance & Treasury Co-Pilot | Open |
| 9 | 14 — IT Service Management | Open |
| 10 | 15 — Sales & Revenue Forecasting | Open |
| 11 | 16 — Customer Experience & Sentiment | Open |
| 12 | 17 — Enterprise Knowledge Management | Open |
| 13 | 18 — Enterprise Risk & Compliance | Open |
| 14 | 19 — Project & Portfolio Management | Open |
| 15 | 20 — Sales & Marketing Intelligence | Open |

The PR state above was read from GitHub when this document was authored. The merge state of a PR is not the same as CI success or runtime validation.

## Use Cases 01–05

Earlier project work produced starter/release packages for Use Cases 01–05. Their current repository branches, paths and PR records were not established in this PR inventory. Confirm their repository contents and licensing/validation artifacts before representing them as part of a tagged repository release.

## Release gate

A consolidated 20-use-case release should be tagged only after:
1. Use Case 01–05 repository locations and source artifacts are confirmed.
2. Open PRs #3–#15 are reviewed, tested and merged or deliberately excluded.
3. Every example's documented test command is executed in CI.
4. Python dependencies and Mule plugin/runtime compatibility are reviewed.
5. MCP transport wiring is clearly classified as implemented or scaffold-only.
6. Security review covers authorization, tenant boundaries, prompt injection, audit and data minimization.
7. A top-level release manifest records exact commit SHAs and validation evidence.

This PR adds the index and release governance documents. It does not merge the outstanding use-case PRs or create a version tag.
