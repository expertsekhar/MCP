# Architecture

Sales user → authenticated AI agent → scoped MCP tool → MuleSoft Experience API → Sales Process API → CRM, CPQ and ERP systems.

Keep opportunity master data, forecast categories, quote data and booked revenue distinct. Forecast outputs should expose source timestamp, currency, fiscal period, owner, stage, probability provenance and classification. The demo uses static fixture probabilities and does not claim predictive accuracy.

## Forecast calculations

- Gross active pipeline: sum of open opportunity amounts.
- Weighted pipeline: sum of open opportunity amount multiplied by probability.
- Closed-won value: sum of opportunities in Closed Won.
- Stage forecast: count, gross amount and weighted amount by stage.

Production forecasting should calibrate probability by historical cohort and sales stage, support manager overrides with audit, and reconcile booked revenue to ERP.
