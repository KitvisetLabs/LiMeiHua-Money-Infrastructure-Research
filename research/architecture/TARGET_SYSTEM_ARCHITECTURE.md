# Target System Architecture

## Architectural principle

Build a modular, multi-provider financial platform. Avoid coupling business logic directly to a single blockchain daemon, broker, wallet, payment processor, identity provider, or host.

## Logical layers

1. **Experience layer:** web/mobile wallet, merchant checkout, host console, WordPress integration, admin, research portal.
2. **API and identity layer:** API gateway, authentication, authorization, tenant/host boundaries, rate limits, request validation.
3. **Policy layer:** user consent, operation limits, approval workflow, fraud/abuse signals, environment policy, emergency stop.
4. **Domain services:** asset registry, wallet, invoice, payment, transfer, exchange, airdrop, trade, host marketplace.
5. **Operation and ledger core:** idempotency, operation state machine, evidence store, journal, audit log, reconciliation.
6. **Provider adapters:** Bitcoin node, tapd, LND/CLN, fiat/payment rails, exchanges/brokers, identity providers, notification services.
7. **Data and operations:** relational database, queue/outbox, object storage for proofs, secrets manager, metrics/logs/traces, backups.

## Trust boundaries

- Browser/mobile clients are untrusted; never trust client-supplied balances, settlement claims, transaction status, signatures without verification, or account sizing.
- Provider API responses are inputs that must be authenticated, validated, and reconciled.
- Blockchain data requires protocol-aware confirmation/finality and reorg handling.
- Hosts are independent operators; one host must not access another host's keys, customer data, or ledgers.
- AI agents are untrusted decision-support components; default to read-only tools and scoped credentials.
- Administrators require least privilege, strong authentication, audit logs, and separation of duties.

## Operation flow

1. Authenticate actor and authorize action against tenant, wallet, asset, and policy.
2. Validate amounts and asset precision; create operation with unique idempotency key.
3. Persist operation before external side effects.
4. Submit through a provider adapter with explicit environment and bounded policy.
5. Receive callback or poll provider; deduplicate and validate event authenticity.
6. Independently verify settlement/proof and required finality.
7. Post balanced ledger journal exactly once.
8. Reconcile against provider/node/chain records.
9. Notify clients/merchants using signed, retryable events.
10. Preserve immutable audit evidence and operational correlation IDs.

## Required technical patterns

- Transactional outbox/inbox for reliable event delivery.
- Unique constraints on idempotency keys and provider event identifiers.
- Optimistic concurrency or serialized state transitions.
- Append-only audit events.
- Explicit pending/confirmed/failed/expired/refunded/disputed states.
- Provider health checks, timeouts, circuit breakers, and bounded retries.
- Database migrations with rollback strategy.
- Secrets only in a managed secret store; never in source or client bundles.
- Asset amounts represented as integer base units or fixed precision with explicit asset metadata.
- Separate sandbox/testnet/paper/production configuration and credentials.

## Important distinction

The shared contract files in `packages/contracts/src/` are an initial design seed. They are not yet a complete ledger, identity system, API gateway, provider implementation, or verified production architecture.
