# Failover Patterns

```mermaid
stateDiagram-v2
  [*] --> Primary
  Primary --> Failing: detection
  Failing --> Secondary: failover
  Secondary --> [*]
```
