# Architecture

Customer feedback channels → ingestion/normalization → consent and identity controls → CX Process API → analytics and survey metrics → MCP tools → AI assistant.

Keep raw feedback, curated labels and model-derived inferences distinct. The sample uses human-curated synthetic sentiment and theme fields. A production NLP pipeline should preserve original text, model/version, language, confidence, taxonomy version and review state, with access controls for verbatim comments.

## Metric calculations

NPS is promoter percentage minus detractor percentage. CSAT is satisfied responses (4 or 5) divided by valid CSAT responses. The sample uses one small synthetic snapshot and does not represent statistically valid customer research.
