# Runbook: Sev1 Incident

Purpose: Provide actionable steps to restore degraded Tier0 services.

1. Triage
- Confirm impact and classify as Sev1
- Identify affected services and map to Tier0 components

2. Immediate mitigation
- Apply throttling or circuit-breakers
- Activate fallback payment provider if primary is degraded

3. Communication
- Page on-call, notify product and executive sponsor within 30 minutes
- Open incident bridge and record timeline

4. Recovery
- Execute failover steps per `RB-DR-Failover.md` if required
- Validate transaction integrity by reconciling wallets and ledgers

5. Post-incident
- Create RCA, schedule remediation tasks, update runbooks based on lessons learned

---

**Related policies:**
- [Monitoring & Alerting Policy](../policies/monitoring-alerting.yaml)
- [Backup & Retention Policy](../policies/backup-and-retention.yaml)
- [Security Baseline Policy](../policies/security-baseline.yaml)
