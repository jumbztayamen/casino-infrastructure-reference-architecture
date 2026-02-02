# Runbook: Infrastructure Change

Purpose: Safe execution of infrastructure changes.

Pre-change checklist:
- Review rollback plan and hold the runbook for quick execution
- Ensure monitoring alarms are enabled and synthetic tests available

Execution:
- Follow step-by-step change plan with checkpoints
- Validate after each step using health checks and synthetic transactions

Rollback:
- Execute rollback steps immediately if key health checks fail

Post-change:
- Confirm KPIs stable for 2 maintenance windows, then close change request

---

**Related policies:**
- [Monitoring & Alerting Policy](../policies/monitoring-alerting.yaml)
- [Security Baseline Policy](../policies/security-baseline.yaml)
