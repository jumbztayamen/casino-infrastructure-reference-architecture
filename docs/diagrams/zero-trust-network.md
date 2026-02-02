# Zero Trust Network Segmentation

```mermaid
graph TD
  Internet --> FW[Firewall]
  FW --> DMZ[DMZ]
  DMZ --> GW[API Gateway]
  GW --> App[App Tier]
  App --> DB[Database]
  App --> Cache[Cache Cluster]
  App --> SIEM[SIEM]
  App --> Vault[Secrets Vault]
  App --> Audit[Audit Log]
  subgraph Vendors
    Vendor1[Payment Provider]
    Vendor2[KYC Provider]
  end
  GW --> Vendor1
  GW --> Vendor2
  SIEM --> SOC[Security Operations Center]
```

This diagram illustrates a zero-trust, multi-segmented network with explicit vendor boundaries and security controls.
