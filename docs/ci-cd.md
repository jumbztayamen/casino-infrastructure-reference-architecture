# CI/CD Governance

See the [CI/CD Governance diagram](diagrams/ci-cd-governance.md) for a visual model of the pipeline and controls.

Casino infrastructure CI/CD must enforce:
- Code quality gates
- Security scanning
- Artifact provenance
- Segregation of duties
- Audit logging

**Stages:**
1. Code commit & review
2. Build & static analysis
3. Security & compliance checks
4. Artifact signing & storage
5. Deployment with approvals

---

**Related policies:**
- [Security Baseline Policy](policies/security-baseline.yaml)
- [Monitoring & Alerting Policy](policies/monitoring-alerting.yaml)
