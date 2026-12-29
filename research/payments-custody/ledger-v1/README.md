# LMH-LEDGER-R01 — synthetic journal and reconciliation reference

**Date:** 2026-12-29 | **Evidence:** locally tested research reference; not a persistent ledger, provider adapter, or production approval.  
**Owners/workstream:** Payments and custody / operation and ledger core; P0/P2 integration backlog.  
**Pinned input:** repository commit [619710215e22282d746e86ed735200d2a3ffe07d](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/tree/619710215e22282d746e86ed735200d2a3ffe07d). No third-party code, actual account data, funds or trades used; synthetic fixtures are original project-owned research.

## Research question

Can a minimal, repeatable oracle distinguish balanced journal entries from duplicate callbacks, changed-payload replays, incorrect refunds, and discrepancies in an independently supplied balance movement before a durable storage layer is designed?

The [existing operation contract](../../../packages/contracts/src/operation.ts) validates non-negative integer-string amounts and requires a populated verification record before confirmation; it does not authenticate that record or persist postings. The [target architecture](../../architecture/TARGET_SYSTEM_ARCHITECTURE.md) requires exactly-once balanced posting and reconciliation. The [P0/P2 backlog](../../repository-audits/INTEGRATION_BACKLOG.md) explicitly calls for durable idempotency and a database schema. This increment leaves those contracts unchanged.

## Method and boundaries

- Input is an ordered sequence of already-normalized synthetic settlement/reversal events plus observations. No network, credentials, wallet, provider, execution endpoint or database connection exists.
- A posting's `units` is a **signed canonical integer string** using BigInt; the existing operation's amount remains non-negative. Each event has one nonzero posting per (accountId, assetId). **Sum signed units to zero for every asset independently**; never net different units or assets.
- Scope is a synthetic tenant label. Event IDs, operation IDs and evidence references are deduplicated within scope. In this conservative reference, one distinct event per evidence reference; a future provider proof covering multiple events needs explicit canonical sub-event IDs. An identical event replay is a no-op independent of posting order. Same event ID/different fingerprint, same settlement operation/different event, or reused evidence for another event is a conflict, not a second posting.
- A reversal is a new event referencing a previously posted settlement in the same scope and operation, reversing **every** account-asset posting exactly once. Partial refunds, disputes, reorgs, fees accrued later and multiple fills are outside this narrow full-reversal experiment. No mutation or deletion of the prior journal event is modeled.
- Reconciliation compares signed cumulative journal delta for one scope/account/asset against the supplied observation for the **same synthetic replay period starting at zero**. Difference = observed delta minus journal delta; nonzero is variance. It does not auto-correct, certify funds or infer available balance.
- The reference assumes upstream evidence/authentication/authorization and sequence order have already been validated. A non-empty `evidenceRef` or matching observation is merely a syntactic fixture, not proof of authenticity or finality. A caller able to supply synthetic inputs could fabricate a match. This is not an API, release gate or security boundary.

## Artifacts and reproducibility

- [vectors.json](vectors.json): schemaVersion 1, synthetic=true; eight cases, each with stable ID, events, observations, explicit expected outcomes and expected reconciliation. No executable secrets or personal data.
- [replay.mjs](replay.mjs): deterministic reference model; [ledger.test.mjs](ledger.test.mjs): checks fixtures against the oracle.
- Run at repository root: `npm run test:ledger-research` (Node's built-in test module, no dependencies), or `node --test research/payments-custody/ledger-v1/ledger.test.mjs`. Existing `npm test` also runs these fixtures after the contract tests.
- Local read-only execution on Node v24.24.0 on 2026-12-29: executed the exact oracle and fixture content together from stdin, **8/8 passed, 0 failures**. File-import path / Node 22 and complete workspace remain subject to GitHub Actions on this commit.

| Vector | What it tests |
|---|---|
| LMH-LEDGER-001 | Balanced settlement and reordered duplicate replay |
| LMH-LEDGER-002 | Event/payload conflict, operation duplicate and external variance |
| LMH-LEDGER-003 | Scope isolation |
| LMH-LEDGER-004 | Mixed-asset netting, malformed amount and duplicate posting rejected |
| LMH-LEDGER-005 | Exact reversal, early/out-of-order target, replay and mismatch |
| LMH-LEDGER-006 | Integer precision above Number safe range and absent evidence |
| LMH-LEDGER-007 | Scoped evidence reuse and cross-scope reversal rejected |
| LMH-LEDGER-008 | Independent balancing of multiple assets in one event |

## Handoff / next falsifiable increment

**LMH-LEDGER-R02 (open)** — implement a database-backed prototype **in an isolated synthetic environment only** that converts the above reference invariants to atomic operation/evidence/journal writes. Start with this file, replay the JSON cases and compare expected output verbatim. Model explicit tenant/network/provider namespaces; provider event ID normalization; immutable evidence hash and independently verified identity; positive operation amounts versus signed journal postings; database unique constraints for scoped IDs; and same-transaction state transition, append-only journal and outbox. Choose database and specify migration/rollback strategy before coding. Add concurrency/crash/replay tests for simultaneous duplicate event, database rollback between postings, outbox redelivery and exact reversal. Use recorded synthetic observations with explicit cutoff and provenance, plus unmatched observations. Test that every accepted journal balances by asset, duplicate delivery affects balance exactly once, variance is reported without auto-adjustments, and restart reproduces identical output. Fail any case with partial writes, scope bleed or hidden variance.

Still blocked: actual durable storage, verified provider events, canonical asset precision/network/tenant identity, authenticated caller, finality/reorg handling, independent reconciliation source and checkpoint windows, concurrent crash durability, independent security review, production release approval. No actual funds, trading, provider connectivity or compliance decision in this research. Link developments in [research log](../../../RESEARCH_LOG.md), [completion status](../../../COMPLETION_STATUS.md), and [integration backlog](../../repository-audits/INTEGRATION_BACKLOG.md).

## Scope alignment addendum — 2026-12-29
This oracle is a supporting P0/W1 building block, not the main LiMeiHua mission. See [LMH-SCOPE-R01 original mission and next research](../../financial-concepts/OWNER_INTENT_AND_HANDOFF_2026-12-29.md) for how journal integrity enables the nine-component token/settlement/verified-human UBI system, plus usability/accessibility research. Exact R01 [GitHub Actions run 52471127946](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/actions/runs/52471127946) passed on `81bdf7cd5c83af61364747b8be9ddbaf6bebbfdd`. This does not expand the experimental conclusions.
