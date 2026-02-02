# Change And Release Governance

This document defines the change governance for the platform.

Change types:
- Standard: pre-approved routine changes with known low risk.
- Normal: require CAB review and approval prior to change window.
- Emergency: require rapid approval and post-implementation review.

CAB workflow:
- Submit change request with evidence and risk score.
- CAB reviews and approves for scheduled window based on risk thresholds.

Required evidence: design docs, rollback plan, test plan, monitoring checklist.

Rollback requirements: every change must include a tested rollback path executable within the stated RTO for the tier.

Post-implementation review: mandatory for Normal/Emergency changes and any Standard change that triggers alerts.
