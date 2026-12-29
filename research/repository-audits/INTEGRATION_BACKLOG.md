# LiMeiHua Money Infrastructure — Integration Backlog

Status: initial architecture and selected source import. Not production-ready.

## P0 — Financial correctness and side-effect control
- [ ] Replace client-asserted payment completion with independent provider/node verification.
- [ ] Add durable storage and unique idempotency constraints for invoices, payments, claims, mint operations, swaps, and webhook events. Research precursor: [LMH-LEDGER-R01](../payments-custody/ledger-v1/README.md); next R02 persistent synthetic prototype and regression tests.
- [ ] Enforce authentication, authorization, tenant ownership, validation, rate limits, and restrictive CORS on financial endpoints.
- [ ] Separate simulator adapters from production adapters; production must fail closed if credentials or node connectivity are missing.
- [ ] Never mark an operation confirmed on request acceptance, simulation, or transaction broadcast alone.
- [ ] Verify wallet signatures with domain separation, nonce, expiry, and replay protection.
- [ ] Require explicit approval, risk limits, kill switch, and paper/live separation for broker execution.

## P1 — Protocol adapters and reconciliation
- [ ] Lightning: integrate LND or Core Lightning through authenticated RPC; verify invoice/payment outcomes from the node; model channel liquidity and failures.
- [ ] Taproot Assets: integrate authenticated tapd APIs; capture asset IDs, batch/anchor transaction identifiers, proof files, and confirmation state.
- [ ] Bitcoin bridge: verify source-chain inclusion/finality and destination authorization; bind each release to one unique deposit and prevent replay/double release.
- [ ] Atomic swap: specify HTLC/adaptor-signature protocol, hashlock, timelock, refund paths, reorg handling, and counterparty failure states before implementation.
- [ ] World App: validate World ID proofs with the official protocol and persist nullifier uniqueness.
- [ ] Payment gateway: signed webhooks, retry handling, event deduplication, refunds, reversals, and reconciliation jobs.
- [ ] FX/MetaAPI: move credentials server-side; remove synthetic account-balance fallbacks; enforce environment and risk checks server-side.

## P2 — Shared domain and operations
- [ ] Review and adopt packages/contracts/src/operation.ts as the common operation vocabulary.
- [ ] Define provider adapter interfaces and versioned REST/event contracts.
- [ ] Add database schema and migrations for operations, evidence, idempotency, audit events, and provider callbacks.
- [ ] Add correlation IDs, structured audit logs, metrics, alerts, and sensitive-data redaction.
- [ ] Add backup/restore, key rotation, incident response, and reconciliation runbooks.
- [ ] Add CI for type checks, unit/integration tests, security scanning, and dependency/license checks.

## P3 — Controlled vertical slices
- [ ] Invoice -> Lightning payment -> node verification -> ledger entry -> reconciliation.
- [ ] Taproot Asset issuance with proof verification.
- [ ] Bridge and atomic swap only after independent protocol/security review.
- [ ] Trading research connects to the ledger only through read-only normalized events; AI agents never receive unrestricted live broker credentials.

## Initial source review findings
- Payment Gateway: inspected route accepts client-supplied amount and transaction hash and can mark invoice paid without independent settlement verification.
- Lightning Wallet: inspected implementation uses mock addresses/transaction hashes and accepts client-supplied receive amounts; it is not a real-money wallet.
- Lightning Node: inspected implementation uses in-memory synthetic node/channel/peer/payment state rather than LND/CLN RPC.
- Taproot Bridge: relayer monitoring is simulated/commented; release path does not independently verify Bitcoin inclusion proof.
- WordPress Taproot Assets plugin: simulator/fallback can be used when API is absent; inspected flow can mark a token confirmed without on-chain mint verification.
- Create Taproot Assets app: simulator path fabricates asset IDs and confirmation state when tapd is unavailable; broadcast is not chain confirmation.
- Airdrop Zone: inspected claim path does not verify wallet signatures and creates a synthetic transaction hash.
- WorldApp wallet: inspected implementation creates placeholder wallet addresses and synthetic payment hashes; identity integration requires protocol review.
- KanutsananFX: inspected mobile service has a synthetic account-balance fallback if account info fetch fails; sizing must fail closed instead.
- Forex Auto Trading: upstream instructions keep Live disabled by default and require a kill switch; structural eligibility and opposite-signal behavior have documented discrepancies requiring owner review before Live use.
- Atomic Swap: imported server entry point and UI pages are starting points only; complete backend swap settlement proof remains unverified.

## Definition of done for each vertical slice
Architecture and threat model reviewed; provider sandbox/testnet connected; state transitions, retries, idempotency, duplicate callbacks, and reconciliation tested; negative tests prove missing credentials/proofs/approval fail closed; no secrets in repository history; reproducible CI linked to exact commit; independent review before any production-funds pilot.

## R02 research update — 2026-12-29
P0 synthetic journal [R02](../payments-custody/ledger-v2/README.md) adds atomic SQLite reference tests; durable application integration remains open. [Nine-component trace](../financial-concepts/CORE_R02_REQUIREMENT_EVIDENCE_MAP_2026-12-29.md) identifies exact historical source evidence and proposed component negative tests. Original owner token/UBI mission is central; do not infer real issuance or distribution from this research.

## R03 research update
[CORE-R03](../financial-concepts/CORE_R03_SYNTHETIC_ELIGIBILITY_LOCALE_2026-12-29.md) synthetic period-scoped reservation and locale fallback tests; provider proof and real UBI remain open. [LEDGER-R03](../payments-custody/ledger-v2/RECOVERY_R03_2026-12-29.md) controlled process probes and synthetic receiver idempotency; actual distributed delivery, migration and evidence validation still gated. See nine-component grid for other blockers.

## CORE-R04
[Abhidhamma-informed questions and context-gate tests](../financial-concepts/CORE_R04_ABHIDHAMMA_EVIDENCE_BOUNDARIES_2026-12-29.md). Use explicit separate consent and provider-unavailable/nonverified states. P0 next offline period/version migration and replay tests; actual provider proof, sandbox and release remain gated. All nine deliverables retained.

## R05
[Synthetic migration and period checks](../financial-concepts/CORE_R05_VERSION_PERIOD_MIGRATION_2026-12-29.md) local experiment only; explicit actual schema/authentic proof, timezone policy, review and all nine source-component blockers remain.

## CORE-R07
[Merchant gateway negative fixture test](../financial-concepts/CORE_R07_GATEWAY_DEPENDENCY_NEGATIVES_2026-12-29.md) checks exact scoped amount and duplicate with unavailable/unverified states. No actual provider or production result; next atomic synthetic journal/replay.

## R08
[Original token source and stage tests](../financial-concepts/CORE_R08_TOKEN_STAGE_CONDITIONS_2026-12-29.md) distinguish simulated stages from actual inclusion, reorg fixture. Actual provider/issuer/security blocked.

## R10
[Bridge scoped fixture tests](../financial-concepts/CORE_R10_BRIDGE_DEPENDENCY_FIXTURE_2026-12-29.md) reject wrong scope, pending, missing/reorg and duplicates in memory. Actual proof/security/contract and durable revocation pending.
