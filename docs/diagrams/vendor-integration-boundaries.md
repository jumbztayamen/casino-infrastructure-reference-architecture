# Vendor Integration Boundaries

```mermaid
flowchart LR
  Core[Core Services]
  VendorA[VENDOR: Payment Provider]
  VendorB[VENDOR: KYC Provider]
  Core -->|API| VendorA
  Core -->|API| VendorB
```
