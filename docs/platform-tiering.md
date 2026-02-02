# Platform Tiering

Tier definitions for services.

Tier0 — Real-money critical
- Examples: payments, wallet, authentication, core game engine gateway
- Target availability: 99.995% ("five nines" for critical payment rails)
- RTO: < 15 minutes; RPO: < 1 minute
- Monitoring: 1s metrics for transaction pipelines, synthetic transactions, SLA dashboards
- Change windows: scheduled with peer review; emergency changes allowed only via CAB emergency path
- Escalation: notify on-call operations and business continuity lead within 5 minutes

Tier1 — Player experience critical
- Examples: lobby, player profile, promotions engine
- Target availability: 99.95%
- RTO: < 1 hour; RPO: < 5 minutes
- Monitoring: 10s metrics, UX synthetic flows, error budgets
- Change windows: scheduled maintenance windows; higher scrutiny for releases
- Escalation: on-call and product owner within 30 minutes

Tier2 — Business support
- Examples: CRM sync, reporting, internal admin tools
- Target availability: 99.5%
- RTO: < 4 hours; RPO: < 1 hour
- Monitoring: regular telemetry, key job alerts
- Change windows: flexible; low-impact maintenance allowed during business hours

---

**Related policies:**
- [Monitoring & Alerting Policy](policies/monitoring-alerting.yaml)
- [Backup & Retention Policy](policies/backup-and-retention.yaml)
- [Security Baseline Policy](policies/security-baseline.yaml)
