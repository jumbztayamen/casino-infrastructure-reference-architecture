# Runbook: DR Failover

Purpose: Execute documented failover for Tier0 services.

Pre-conditions:
- DR playbook approved and recent DR test executed
- Stakeholders notified and change window granted

Failover steps (high level):
1. Activate standby region and ensure network peering and routing
2. Promote replicated databases via controlled switchover
3. Repoint traffic using global traffic manager
4. Perform end-to-end synthetic transaction validation
5. Record evidence pack (logs, screenshots, approvals)

Rollback: revert traffic and demote promoted nodes when primary region is healthy
