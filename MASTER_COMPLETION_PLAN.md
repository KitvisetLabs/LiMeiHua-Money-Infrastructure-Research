# LiMeiHua Money Infrastructure — Master Completion Plan

**Purpose:** Turn the research workspace and imported project snapshots into a secure, interoperable, tested, operable financial-infrastructure platform. This is the controlling completion plan. A roadmap item is not complete merely because documentation or a mock exists.

## 1. Product vision and preserved owner intent

**2026-12-29 source-alignment supplement:** [LMH-SCOPE-R01](research/financial-concepts/OWNER_INTENT_AND_HANDOFF_2026-12-29.md) identifies verified-human UBI distribution via Bitcoin/Lightning/World App, ordinary-person token issuance, nine interoperable components, and multilingual usability/portability as the originating purpose. The existing P0 financial integrity and P1 verified payment slice are enabling gates, not the ultimate goal; proceed in parallel with requirements, synthetic eligibility, and accessibility research. All W0–W13 scope and release/security gates remain in force. No actual UBI funding or operational identity/settlement claim is made.

LiMeiHua is intended as an open, modular financial infrastructure for issuing, holding, managing, transferring, paying, exchanging, and analyzing multiple forms of value. The initial protocol focus is Bitcoin, Taproot, Taproot Assets, and Lightning, with bridges, atomic swaps, merchant services, identity/airdrop integrations, and connections to conventional financial markets.

The accepted economic direction is an open and decentralized multi-provider economy:
- Independent hosts and service providers can operate services and set their own terms and prices.
- Users can choose and change providers; portability and interoperability are design goals.
- Host-to-host services and commercial relationships are supported.
- Multiple payment channels, including fiat and digital assets, are considered.
- Revenue sharing is transparent and flexible; there is no compulsory universal central percentage or mandatory single platform fee.
- No single authority should be required to operate every independent host. This does not remove the need for accountability, dispute processes, security controls, or jurisdiction-specific compliance.

The full historical record is in [the Financial Concepts Research Hub](research/financial-concepts/README.md).

## 2. Completion definition

The platform is complete only when every applicable gate below has objective evidence:

1. **Requirements:** approved product scope, user roles, supported jurisdictions, threat model, and explicit non-goals.
2. **Architecture:** documented service boundaries, trust assumptions, data flows, protocols, provider interfaces, and failure modes.
3. **Implementation:** real provider-backed paths; no production fallback to simulators, fabricated identifiers, or client-asserted settlement.
4. **Financial correctness:** integer/fixed-precision amounts, double-entry or otherwise formally specified ledger semantics, idempotency, immutable audit trail, and reconciliation.
5. **Security:** authentication, authorization, key custody, secret management, input validation, rate limits, abuse controls, secure defaults, threat modeling, and independent security review.
6. **Protocol correctness:** verified Bitcoin/Lightning/Taproot Assets/bridge/swap/identity proofs appropriate to each protocol, including finality and reorganization handling.
7. **Reliability:** persistence, retries, deduplication, recovery, backups, monitoring, incident response, and tested failure scenarios.
8. **Quality:** automated unit, integration, contract, end-to-end, migration, load, and negative tests; reproducible CI; dependency and license review.
9. **Operations:** deployment automation, environment separation, observability, runbooks, upgrade/rollback, key rotation, and disaster recovery.
10. **Legal and user protection:** jurisdiction-by-jurisdiction review of custody, payments, exchange, brokerage, securities/derivatives, privacy, consumer protection, tax, sanctions, and disclosures as applicable.
11. **Independent validation:** external review and reproducible evidence; production pilot explicitly authorized and limited.
12. **Documentation:** operator, developer, merchant, user, contributor, security, and API documentation maintained with code.

A feature is marked **Done** only when its acceptance criteria are met and linked to tests, commits, and review evidence. Otherwise use Planned, In Progress, Blocked, or Research Required.

## 3. Target architecture

### 3.1 Shared platform foundations
- Identity and access management, user/host/service identities, roles, sessions, API credentials, and delegated permissions.
- Asset registry with network, asset identifier, precision, issuer, supply semantics, and metadata provenance.
- Wallet and signing abstraction with explicit custody model and recovery policy.
- Financial operation service with lifecycle, idempotency, correlation IDs, and provider evidence.
- Ledger and reconciliation service with balanced journal entries, asset-specific units, immutable audit events, and external-source reconciliation.
- Provider adapter framework with versioned APIs, capability discovery, health checks, rate limits, and circuit breakers.
- Notifications/webhooks with signatures, retries, ordering strategy, deduplication, and delivery audit.
- Risk/policy engine for limits, approvals, velocity, sanctions/eligibility integrations where lawful, and kill switches.
- Observability, secrets, configuration, backup, incident response, and admin controls.

### 3.2 Financial service domains
1. Bitcoin and Taproot transaction services.
2. Taproot Assets issuance, transfer, proof, and recovery.
3. Lightning node, wallet, invoice, payment, routing, and liquidity.
4. Merchant gateway, checkout, billing, refunds, and reconciliation.
5. Custody and non-custodial wallet experiences.
6. Exchange, quotes, order routing, liquidity, and market making.
7. Cross-chain bridge with verifiable deposit/release and recovery.
8. Atomic swaps with explicit protocol and refund safety.
9. Airdrop and identity/eligibility verification.
10. Fiat on/off-ramp and traditional payment provider adapters.
11. Multi-asset market data, broker/exchange connections, order management, and portfolio reporting.
12. Quantitative/AI research tools with read-only defaults and bounded execution permissions.
13. Host/provider discovery, service offers, billing, pricing, and flexible revenue sharing.

### 3.3 Reference flow
Client/merchant/host -> authenticated API -> policy and authorization -> idempotent operation record -> provider adapter -> independent settlement/proof verification -> ledger posting -> reconciliation -> signed event/notification.

No UI or client request may directly set a financial operation to confirmed.

## 4. Workstreams and acceptance gates

### W0 — Governance, requirements, and legal boundaries
Deliverables: requirements baseline, supported-use matrix, jurisdiction register, threat model, data classification, risk ownership.
Acceptance: every financial feature has a defined operator, accountable party, permitted environment, user disclosures, and jurisdiction decision.

### W1 — Shared domain, ledger, and operation engine
Deliverables: versioned domain models, decimal/asset precision rules, double-entry journal, idempotency store, event log, reconciliation engine.
Acceptance: property and integration tests prove no duplicate posting, unbalanced journal, precision loss, illegal state transition, or confirmation without valid evidence.

### W2 — Identity, authorization, and key management
Deliverables: authentication, roles, host identity, API keys, session controls, signing service/HSM or wallet integration, recovery, rotation, revocation.
Acceptance: least privilege, account isolation, recovery tests, authorization negative tests, and documented custody boundaries.

### W3 — Bitcoin/Taproot/Taproot Assets
Deliverables: Bitcoin node/provider adapter; Taproot Assets daemon integration; issuance, transfer, proof storage/transport, supply tracking, recovery.
Acceptance: testnet integration, independently verified asset IDs/proofs/anchors, reorg/failure tests, reconciliation, no simulated production path.

### W4 — Lightning
Deliverables: LND and/or Core Lightning adapter; node health; invoice creation/decoding; send/receive; channel/liquidity operations; payment lookup.
Acceptance: regtest/testnet scenarios cover success, failure, timeout, duplicate request, restart, routing failure, and ledger reconciliation.

### W5 — Merchant gateway and WordPress
Deliverables: merchant onboarding, authenticated API, invoice/checkout, webhooks, refunds, plugin permissions/nonces, transaction history.
Acceptance: signed callbacks, idempotent event handling, tenant isolation, no client-supplied settlement assertion, sandbox certification.

### W6 — Wallets and World App
Deliverables: wallet UX, custody disclosures, signing, recovery, World App/World ID integration where supported, privacy controls.
Acceptance: official proof verification, nullifier uniqueness, recovery tests, explicit user consent, accessibility and privacy review.

### W7 — Exchange and liquidity
Deliverables: quote engine, price source provenance, order book or RFQ design, liquidity provider adapter, fee disclosure, slippage controls.
Acceptance: stale-price and partial-fill tests, solvency/reconciliation controls, provider outage behavior, market abuse analysis.

### W8 — Bridge and atomic swap
Deliverables: protocol specification, independent verification, deposit/release binding, timelocks/refunds, reorg handling, monitoring.
Acceptance: independent protocol/security review; adversarial tests for replay, double release, withheld proof, chain reorg, timeout, and counterparty failure. Do not launch before passing.

### W9 — Airdrop and distribution
Deliverables: eligibility policy, proof verification, claim state, distribution adapter, claim audit, appeals/expired-claim policy.
Acceptance: cryptographic signature/proof verification, replay protection, concurrency tests, privacy analysis, and on-chain settlement reconciliation.

### W10 — Multi-asset markets and KanutsananFX
Deliverables: normalized instruments and market data, broker/exchange adapters, account snapshots, order lifecycle, portfolio and risk reporting.
Acceptance: paper trading first; server-side credentials; fail-closed on stale/missing account data; hard exposure/leverage/drawdown limits; explicit approval and emergency stop for any live trading.

### W11 — Quantitative and AI-assisted research
Deliverables: versioned datasets, reproducible backtests, strategy evaluation, agent permissions, model/version tracking, audit trail.
Acceptance: out-of-sample and walk-forward validation; fees/spread/slippage/funding/latency/partial fills modeled; AI tool calls constrained; no unrestricted custody or broker credentials.

### W12 — Open host economy and service marketplace
Deliverables: host registration/discovery, capability listings, service terms, user choice, host-to-host billing, flexible fee/revenue-sharing primitives, portability.
Acceptance: providers can set local terms; no mandatory central percentage; transparent fee disclosure; dispute/abuse handling; provider exit and data portability tested.

### W13 — Operations and platform release
Deliverables: CI/CD, infrastructure as code, secrets manager, observability, SLOs, backup/restore, incident response, upgrade/rollback, support documentation.
Acceptance: reproducible deploy, restore drill, incident exercise, security review, performance test, release sign-off.

## 5. Priority order

### P0 — Stop unsafe financial state changes
- Remove mock/synthetic success paths from production.
- Prevent client input from confirming payments, minting, airdrops, bridge releases, swaps, or trades.
- Add authentication, authorization, persistence, idempotency, and audit trail.
- Define and test ledger invariants.
- Keep live broker/financial execution disabled by default.

### P1 — Complete one end-to-end vertical slice
Invoice -> Lightning payment -> node verification -> ledger journal -> reconciliation -> merchant notification.
This proves the core architecture before expanding into higher-risk services.

### P2 — Complete asset lifecycle
Taproot Asset issuance -> proof/anchor verification -> transfer -> wallet recovery -> ledger reconciliation.

### P3 — Add exchange and multi-provider interoperability
Quotes, liquidity, provider failover, host marketplace, and fiat rails after P0/P1 correctness.

### P4 — Bridge, swaps, airdrops, and live trading
Only after protocol-specific specifications and independent security/legal review.

### P5 — Operational release
Monitoring, support, backups, deployment, security assessment, pilot authorization, and staged rollout.

## 6. Repository execution rules
- All research, architecture, integration code, tests, and progress records stay in this repository by default.
- Preserve source snapshots and upstream licenses; track upstream commit and file hashes.
- Do not silently overwrite imported source snapshots; compare diffs and record provenance.
- Keep new code in owned packages and adapters; use small reviewable commits.
- Every workstream has an owner, issue, acceptance criteria, test evidence, and status.
- AI contributors may research and propose patches, but must not claim tests were run unless they were actually run.
- Never commit secrets, seed phrases, private keys, API tokens, or customer personal data.

## 7. Current baseline (as of 2026-12-28)
- Research hub and historical concept register: documented.
- Selected source snapshots from 12 public repositories: imported; not full mirrors.
- Shared contracts: initial TypeScript interfaces exist, but no package build/test has been run in this workspace.
- Source audits identified mock settlement paths and other high-risk gaps in several applications.
- Provider adapters, persistent ledger, full application integration, CI, security review, legal review, deployment, and production validation: not yet complete.
- No real funds, live trades, or production credentials have been used in this research update.

## 8. Release gates
- **Alpha:** local/regtest/testnet only; no real customer funds; all critical security tests pass.
- **Beta:** sandbox providers, monitored pilot, independent review, operational runbooks, and explicit pilot approval.
- **Production:** legal clearance for each target jurisdiction, independent security assessment, tested disaster recovery, support operations, monitoring, risk limits, and signed release approval.

## 9. Completion dashboard
Track status in [COMPLETION_STATUS.md](COMPLETION_STATUS.md). A status change must link evidence, not merely reflect intent.
