# Assumptions, trade-offs, production improvements

## Assumptions
- Complaints are in English, one issue each.
- Safety risk or stopped production means High priority.
- Currency is whatever unit the user gives.

## Trade-offs
- LLM classification handles varied wording but needs network access and can be wrong; schema validation checks format, not correctness.
- SQLite needs no server but suits only light use. On Streamlit Community Cloud the file is temporary.
- One round of tool calls; results are returned as JSON without a second LLM call, so numbers are not rewritten. No multi-step chaining.

## Production improvements
- PostgreSQL, authentication, rate limiting.
- Labelled test set to measure classification accuracy; human review of Unknown and High tickets.
- Monitoring, audit logs without sensitive data.
