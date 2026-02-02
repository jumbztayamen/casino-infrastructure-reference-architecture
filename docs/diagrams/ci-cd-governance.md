# CI/CD Governance Pipeline

```mermaid
graph TD
  Dev[Developer]
  PR[Pull Request]
  Lint[Lint/Type Check]
  Test[Unit/Integration Tests]
  Policy[Policy Validation]
  CAB[Change Advisory Board]
  Deploy[Deploy to Production]
  Audit[Audit Log]
  Dev --> PR --> Lint --> Test --> Policy --> CAB --> Deploy --> Audit
```

Shows the required controls and approvals for production changes in a regulated casino environment.
