# Security Baseline

This policy defines the minimum security controls for all casino and gaming infrastructure. For the full YAML policy, see [Security Baseline Policy](policies/security-baseline.yaml).

## Baseline controls
- Encryption-in-transit and at-rest for Tier0 and Tier1 data
- Key management using HSM or cloud KMS
- Multi-factor authentication for operator and administrative access
- Continuous vulnerability scanning and patch management
- Least privilege access enforced via IAM
- Segregation of duties for deployment and approval

## Enforcement
- CI/CD gates for policy checks
- Automated vulnerability scanning
- Quarterly audit evidence collection
- Periodic access reviews

---

**See also:**
- [Vendor Access Control Policy](policies/vendor-access-control.yaml)
- [Backup and Retention Policy](policies/backup-and-retention.yaml)
- [Monitoring and Alerting Policy](policies/monitoring-alerting.yaml)
