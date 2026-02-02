# Availability Patterns

Common patterns used in platform design:

- Active-active regional clusters with global traffic manager for session-aware routing.
- Stateful service replication using quorum-based storage for wallets and ledgers.
- Circuit breakers and bulkheads to protect downstream third-party providers.
- Graceful degradation patterns: non-critical features disabled under load.

Enforcement: architecture reviews, chaos testing, and objectives embedded in SLOs.
