# Incident Severity Model

Defines severity levels for incidents and expected response.

Sev0 (Major outage - system-wide):
- Criteria: multiple Tier0 services down, total transaction processing stopped
- User impact: >90% of active sessions affected
- Revenue impact: >$100k/hour (synthetic guidance)
- Compliance trigger: regulatory reporting required
- Comms: immediate page to executive and emergency CAB
- Escalation timeline: 0–5 minutes
- Mandatory artifacts: incident timeline, action items, executive summary

Sev1 (Partial outage - critical path affected):
- Criteria: Single Tier0 service degraded or partial transactional failures
- User impact: 10–90% affected
- Revenue impact: $10k–$100k/hour
- Escalation: on-call within 5 minutes; exec notified within 30 minutes
- Artifacts: timeline, mitigation steps, RCA initiated

Sev2 (Non-critical degradation):
- Criteria: Tier1 service degradation affecting experience
- User impact: <10% or degraded UX
- Revenue impact: $1k–$10k/hour
- Escalation: on-call within 30 minutes

Sev3 (Minor incident):
- Criteria: single-user or non-critical function outage

Sev4 (Informational):
- Criteria: localized issue with no immediate impact

For all severities: record timelines, decisions, communications and follow the RCA standard in governance/rca-standard.md
