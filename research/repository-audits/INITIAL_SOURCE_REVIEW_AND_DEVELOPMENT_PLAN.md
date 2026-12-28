# Initial Source Review and Development Plan

**Date:** 2026-12-28

## Verified baseline

- Twelve public repositories were returned by the account-scoped search for `kanutsanan1988`.
- Root directory listings were retrieved for all twelve; selected files were read from the Forex engine, WordPress plugin, KanutsananFX app, and central research repository.
- The connected GitHub integration has read-only permissions on sampled upstream source repositories and write permissions on this central research repository.
- Nine LiMeiHua repositories share an identical README blob; eight also share an identical README-EXTENDED blob.

## Priority 0 — establish source of truth

1. Capture latest commit SHA, branch, license, and recursive file inventory for every source repository.
2. Identify generated files, vendored dependencies, archived research, secrets, and third-party/private data before copying or packaging code.
3. Replace generic/copy-pasted project descriptions with repository-specific documentation based on source and tests.
4. Generate dependency inventories/SBOMs for JavaScript/TypeScript, Python, and PHP projects.

## Priority 1 — financial correctness and security

1. Map all flows that create, sign, submit, confirm, refund, or reverse a payment or asset transaction.
2. Verify key custody and ensure secrets are not stored in source, logs, client bundles, or insecure mobile storage.
3. Verify authentication, authorization, tenant isolation, replay resistance, idempotency, rate limits, and audit trails.
4. For Lightning/Taproot Assets, verify protocol compatibility, node RPC permissions, invoice/payment state machines, liquidity handling, and recovery.
5. For bridges and atomic swaps, test timeout/refund paths, reorgs, partial completion, malicious counterparties, and unavailable services.
6. For airdrops, verify eligibility proofs, duplicate prevention, abuse controls, privacy, and accounting.
7. For Forex, validate data integrity, broker contract semantics, position lifecycle, spread/slippage, margin, kill switch, and strict paper/live separation.

## Priority 2 — engineering quality

- Reproducible setup and safe environment examples.
- Linting, formatting, type checks, unit tests, mocked integration tests, and CI.
- Domain logic separated from provider SDKs and user-interface code.
- Versioned APIs and event schemas between services.
- Structured logs, metrics, health checks, migrations, backups, and runbooks.

## Priority 3 — integration

1. Map overlapping wallet, node, asset issuance, payment, bridge, and airdrop components.
2. Identify reusable services without prematurely merging repositories or rewriting upstream history.
3. Define a reference architecture and interface contracts.
4. Prototype integrations only after security and correctness gates are defined.

## Work sequence

1. Recursive source inventory and dependency/license audit.
2. Lightning Node + Wallet + Taproot Payment Gateway architecture and security review.
3. Taproot Assets issuance + WordPress plugin + airdrop flows review.
4. Bridge + Atomic Swap protocol and adversarial-state review.
5. Forex MetaAPI/Pytron Engine + KanutsananFX app integration and trading safety review.
6. Cross-project architecture and staged integration prototype.

## Safety guardrails

- No real funds, production accounts, private keys, broker orders, or mainnet transactions during initial validation.
- Use mocks, local regtest/testnet, paper trading, and read-only credentials wherever possible.
- Never infer implementation or validation from README claims alone.
- Do not run unknown install scripts or untrusted binaries outside an isolated review environment.
- Preserve upstream licenses, third-party notices, SDK terms, and data rights.
- Changes to upstream code require confirmed write access or an approved pull-request route.

## Current limitations

Recursive source review, dependency installation, automated tests, adversarial testing, and live system validation remain pending. This document is a staged plan, not a claim that those tasks have been completed.
