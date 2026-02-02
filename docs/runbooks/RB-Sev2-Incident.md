# Runbook: Sev2 Incident

Purpose: Address partial degradation in Tier1 services.

Steps:
1. Identify impacted subsystem and isolate if possible.
2. Scale affected components and clear transient queues.
3. Notify engineering and product owners within 30 minutes.
4. Monitor for recurrence; if recurring escalate to Sev1.

---

**Related policies:**
- [Monitoring & Alerting Policy](../policies/monitoring-alerting.yaml)
- [Backup & Retention Policy](../policies/backup-and-retention.yaml)
- [Security Baseline Policy](../policies/security-baseline.yaml)
