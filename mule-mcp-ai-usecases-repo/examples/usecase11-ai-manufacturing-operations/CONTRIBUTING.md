# Contributing

- Use synthetic data; do not commit plant credentials or production telemetry.
- Keep agent-facing operations read-only.
- Add tests for endpoint filters, metric calculations and error paths.
- Document metric definitions and assumptions.
- Preserve site/line authorization boundaries in new features.
- Run `pytest -q` before opening a pull request.
