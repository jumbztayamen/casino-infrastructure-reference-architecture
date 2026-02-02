# Network Segmentation

See the [Zero Trust Network diagram](diagrams/zero-trust-network.md) for a visual model of the recommended segmentation.

Design network segmentation to minimize lateral movement and contain blast radius.

Segments:
- Public ingress layer (web, CDN)
- DMZ for API gateways
- Core application subnets for Tier0 services
- Service subnets for Tier1/Tier2
- Management and bastion subnet
- Vendor integration zones

Controls: strict NSG rules, service endpoints, egress filtering, SIEM monitoring, and logging at subnet boundaries.

---

**Related policies:**
- [Security Baseline Policy](policies/security-baseline.yaml)
- [Vendor Access Control Policy](policies/vendor-access-control.yaml)
