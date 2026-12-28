# Release Acceptance Matrix

A release cannot advance because a feature demo looks correct. Each row needs reproducible evidence.

| Area | Minimum acceptance evidence |
|---|---|
| Money and asset precision | Unit/property tests for large values, decimals, rounding, invalid units, and asset mismatch |
| Ledger | Balanced journal invariants, immutable audit trail, duplicate posting prevention, reconciliation tests |
| Idempotency | Concurrent duplicate requests and duplicate provider events create one financial effect |
| Payment | Provider-side verification, expiry, partial/overpayment, refund, timeout, reorg and webhook tests |
| Lightning | Regtest/testnet send/receive, routing failure, liquidity, restart, duplicate payment, reconciliation |
| Taproot Assets | Real daemon testnet issuance/transfer, proof validation, anchor/finality and recovery tests |
| Wallet/key custody | Key isolation, signing authorization, backup/recovery, rotation and revocation tests |
| Identity/airdrop | Official proof verification, nullifier uniqueness, replay and race-condition tests |
| Bridge | Deposit/release binding, finality, replay prevention, double-release and reorg adversarial tests |
| Atomic swap | Timelock/refund safety, counterparty failure, chain reorg and independent protocol review |
| Exchange | Price freshness, spread/slippage, partial fills, liquidity and settlement reconciliation |
| Trading | Paper-mode evidence, realistic costs, fail-closed account data, hard risk limits and kill switch |
| AI agents | Tool permission tests, prompt-injection tests, audit trail, human approval and no secret exposure |
| Multi-host | Tenant isolation, portability, provider exit, billing, dispute and abuse controls |
| Security | Threat model, SAST/dependency scan, secret scan, penetration test and independent review |
| Operations | Deployment reproducibility, backup restore, monitoring, incident exercise, rollback and key rotation |
| Legal/user protection | Documented jurisdiction-specific legal review, disclosures, support and complaint handling |

## Release decision

- Alpha: all critical local/regtest/testnet gates pass; no real customer funds.
- Beta: sandbox provider validation, external security review, monitored pilot and explicit approval.
- Production: all critical gates pass, legal clearance, operational readiness, independent audit, and signed release authorization.
