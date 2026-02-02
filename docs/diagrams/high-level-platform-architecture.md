# High-level Platform Architecture

```mermaid
flowchart LR
  CDN[CDN]
  Web[Web Tier]
  GW[API Gateway]
  Core[Core Services Tier0]
  Region1[Region A]
  Region2[Region B]
  CDN --> Web --> GW --> Core
  Core --> Region1
  Core --> Region2
  subgraph Vendor
    PaymentGateway
    KYCProvider
  end
  Core --> PaymentGateway
  Core --> KYCProvider
```
