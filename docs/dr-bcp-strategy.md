# DR & BCP Strategy

DR tiers align to platform-tiering. Key elements:

- DR Cadence: Tier0 annual full failover test, Tier1 semi-annual, Tier2 annual tabletop.
- Evidence packs: logs, screenshots, approval emails, escalation list, runbook sign-off.
- Success criteria: service reachable, end-to-end transactions succeed, data integrity validated.
- RTO/RPO patterns: Tier0 RTO < 15m / RPO < 1m; Tier1 RTO < 1h / RPO <5m; Tier2 RTO <4h / RPO <1h.

Tests must be scheduled, executed against realistic synthetic data, and results stored in the reports section.
