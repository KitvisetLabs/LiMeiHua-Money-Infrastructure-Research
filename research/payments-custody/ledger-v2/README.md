# LMH-LEDGER-R02 — Transactional synthetic journal experiment

**2026-12-29 | Evidence:** local in-memory SQLite test; file-backed and contention tests are executable in the repository CI (see exact commit's Actions result). Research-only; no provider, live funds, or release readiness.

## Question and method

[LMH-LEDGER-R01](../ledger-v1/README.md) established eight synthetic fixtures. This iteration tests whether accepted event, per-asset postings and pending outbox marker can be committed atomically and whether persisted duplicate/evidence/operation/reversal constraints survive reopening. The original fixtures are reused unchanged from baseline [43243f278fa80d8da152e5bd33c02192befa38f8](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/tree/43243f278fa80d8da152e5bd33c02192befa38f8). This is an enabling P0/W1 milestone for the [original nine-component token/settlement/verified-human UBI mission](../../financial-concepts/OWNER_INTENT_AND_HANDOFF_2026-12-29.md), not a generic replacement for that mission.

[Python 3.12 sqlite3 documentation](https://docs.python.org/3.12/library/sqlite3.html) and [SQLite transaction documentation](https://www.sqlite.org/lang_transaction.html) (access 2026-12-29; library code not copied) informed the research design: explicit single-writer transaction, constraint checks and bound parameters. SQLite [isolation documentation](https://sqlite.org/isolation.html) explains the distinction between committed changes and separate-reader visibility; this experiment is not a distributed-database claim.

- **Scope:** synthetic tenant label, not identity or authorization. Scoped event and evidence keys plus unique settlement/reversal partial indexes enforce narrow reference constraints. Atomic append contains event, postings and a pending outbox row. Units are canonical signed decimal text accumulated in Python integers, not floating point or SQLite numeric sums.
- **Failure injection:** raise after first posting; whole transaction must roll back, allowing retry exactly once.
- **Reopen:** serialized SQLite memory image yields an independent in-memory connection; separate file test closes then reopens temporary database. Two thread workers on independently opened file connections race a duplicate and a conflicting operation. Busy-writer test expects a failed lock acquisition without state change, then retry.
- **Reconciliation:** observed signed delta minus cumulative journal delta across the same synthetic scope/account/asset; mismatch reported without auto-adjust. Outbox is an atomic marker only, not dispatch or exactly-once external delivery.

## Reproduce

At repository root: `npm run test:ledger-persistence` or `python3 -m unittest discover -s research/payments-custody/ledger-v2 -p 'test_*.py' -v` (stdlib; Python 3.12+ preferred). The root GitHub Actions npm test command now runs the persistence tests after existing tests. Never use actual providers or financial data with the fixture model.

Local 2026-12-29 read-only environment, Python 3.12.16, exact journal code plus actual baseline JSON fixtures piped via stdin and file-import substitution for the test runner: 3/7 methods passed, including all 8 R01 vector subtests; 4 disk/lock methods **explicitly skipped** with `LMH_MEMORY_ONLY=1`. No claim of local disk durability. CI file-based test result must be verified at the actual commit.

| Test | Falsifier |
|---|---|
| R01 fixtures | any mismatch with 8 pre-existing expected outcomes or posted/outbox count |
| rollback | event/posting/outbox survives synthetic partial-write failure |
| in-memory serialized reopen | restored replay or balances differ |
| disk close/reopen | duplicate after reopening posts again or reconciliation differs |
| duplicate race | outcomes not exactly one posted + one duplicate |
| operation-conflict race | two distinct events for one operation both post |
| busy lock | partial state persists or controlled retry cannot complete |

## Limits and handoff

This is a standalone synthetic experiment on SQLite, not an application datastore, identity check, independent verification of external events, provider connection, multi-host consensus, cryptographic proof, chain finality, payment/airdrop, database upgrade/migration, crash/power-loss test, or production gate. Direct database writes outside the reference API are not secured; schema does not enforce all business invariants independently of that API. File close/reopen tests do not prove survival of power loss or hardware failure. The integer string model is deliberately narrow and does not cover fractional units, partial refund, multiple fills, disputes or cutoff/late observations. No credentials, personal data, market data or copied upstream source.

**LMH-LEDGER-R03 next (open):** add documented migration/version and recovery plans, restart after actual isolated process interruption, outbox redelivery without assuming provider side effects, authenticated synthetic provider event envelope, network/tenant namespace and explicit reconciliation checkpoints. Acceptance: every vector and new fault test reproducible independent of a provider. In parallel, do [LMH-CORE-R02 nine-component static trace](../../financial-concepts/CORE_R02_REQUIREMENT_EVIDENCE_MAP_2026-12-29.md) and controlled token, gateway, eligibility and accessibility research. Keep actual financial actions disabled.

## R03 research continuation
[R03 recovery and receiver-idempotency probes](RECOVERY_R03_2026-12-29.md) adds subprocess exit before/after commit and synthetic serialized receiver inbox tests. R02 CI run [52476646709](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/actions/runs/52476646709) passed on the actual R02 commit. No real-provider validation; R04 migration/checkpoint and proof envelopes remain open.

## 15:40 related standalone merchant reference
[CORE-R07B](../../financial-concepts/CORE_R07B_GATEWAY_ATOMIC_MARKERS_2026-12-29.md) adds synthetic atomic marker tests, explicitly not integrated into this journal and no monetary posting. Next independent contract mapping.

## Related ORIG-05 research
[CORE-R11B](../../financial-concepts/CORE_R11B_RESERVATION_DELIVERY_BOUNDARY_2026-12-29.md) standalone synthetic reservation/pending marker atomicity, no monetary postings or actual ledger integration.

[CORE-R12](../../financial-concepts/CORE_R12_WALLET_RECEIPT_DEPENDENCY_2026-12-29.md) standalone read-only fixture receipt classification, no monetary posting or actual integration.

[CORE-R13](../../financial-concepts/CORE_R13_NODE_STATUS_DEPENDENCY_2026-12-29.md) pure synthetic node history classification, no integration or monetary posting.

[CORE-R14](../../financial-concepts/CORE_R14_WORLDAPP_CONTEXT_DEPENDENCY_2026-12-29.md) standalone synthetic context state, no posting, identity or integrated wallet.

[CORE-R15](../../financial-concepts/CORE_R15_UBI_PERIOD_DEPENDENCY_2026-12-29.md) standalone synthetic period classification, no ledger posting or payout.

[CORE-R16](../../financial-concepts/CORE_R16_NINE_LANE_STATUS_LOCALE_2026-12-29.md) nine-lane pure draft renderer, not journal integration.

[CORE-R17](../../financial-concepts/CORE_R17_MALFORMED_FIXTURE_REVISION_2026-12-29.md) fixture boundary correction, not actual ledger migration.

[CORE-R18](../../financial-concepts/CORE_R18_FIXTURE_KEY_SCOPE_REVISION_2026-12-29.md) synthetic key scope revision, no actual posting.

[CORE-R19](../../financial-concepts/CORE_R19_MARKER_READ_CONSISTENCY_2026-12-29.md) standalone marker readers, not actual ledger integration.

[CORE-R20](../../financial-concepts/CORE_R20_MARKER_RECONCILIATION_GATE_2026-12-29.md) standalone aggregate classification only, no actual posting.

[CORE-R21](../../financial-concepts/CORE_R21_INTEGRATED_MARKER_READER_PROBE_2026-12-29.md) standalone file WAL and reader test, no actual posting.

[CORE-R22](../../financial-concepts/CORE_R22_AIRDROP_WAL_SNAPSHOT_PROBE_2026-12-29.md) fixture WAL snapshot tests, not ledger integration.

[CORE-R23](../../financial-concepts/CORE_R23_AIRDROP_PROCESS_EXIT_PROBE_2026-12-29.md) standalone synthetic schema process exit, no actual ledger posting.

[CORE-R24](../../financial-concepts/CORE_R24_MERCHANT_PROCESS_EXIT_PROBE_2026-12-29.md) standalone synthetic process test, not actual posting.

[CORE-R25](../../financial-concepts/CORE_R25_SCHEMA_CONDITION_REVISION_2026-12-29.md) standalone synthetic claim-schema structural checks, not ledger integration.

[CORE-R26: fixture schema plus row-version checks; six local tests, read-only and no actual transfer or identity. Current v2 observed; legacy v1 requires review; unexpected context and malformed schema unavailable.](../../financial-concepts/CORE_R26_READ_CONTEXT_REVISION_2026-12-29.md)

[CORE-R27: acquire migration transaction before schema validation; five local tests including rejected entry preserving caller transaction. No actual funds or identity.](../../financial-concepts/CORE_R27_MIGRATION_LOCK_ORDER_2026-12-29.md)

[CORE-R28: actual two-connection synthetic migration DDL contention, two local shared-memory tests and two file WAL CI tests; no real money or identity.](../../financial-concepts/CORE_R28_MIGRATION_CONTENTION_PROBE_2026-12-29.md)

[CORE-R29 reconciler schema and rows under one owned snapshot; caller transaction preserved; four local tests and one WAL file CI test. No actual identity or money.](../../financial-concepts/CORE_R29_READ_SNAPSHOT_CONDITION_2026-12-29.md)

[CORE-R30: bilingual provisional caller observation instead of confirmed snapshot; five local tests, no live identity or money.](../../financial-concepts/CORE_R30_PROVISIONAL_CALLER_EVIDENCE_2026-12-29.md)

[CORE-R31 scope-aware claim status adapter for nine-lane offline renderer; six local negative/synthetic tests, no actual identity/funds.](../../financial-concepts/CORE_R31_CLAIM_STATUS_ADAPTER_2026-12-29.md)

[CORE-R32 scope propagation and strict claim envelope shape in offline renderer; six local negative and positive tests, no real identity/funds.](../../financial-concepts/CORE_R32_CLAIM_VIEW_SCOPE_VALIDATION_2026-12-29.md)

[CORE-R33 fresh local reconciliation-to-render fixture path; six tests against stale display, rollback, legacy and wrong lane. No actual identity/payments.](../../financial-concepts/CORE_R33_FRESH_CLAIM_VIEW_PATH_2026-12-29.md)

[CORE-R34 bilingual distinct fixture detail and generic no-retry review, six local tests, no actual payments/identity.](../../financial-concepts/CORE_R34_CLAIM_DETAIL_NEUTRAL_UI_2026-12-29.md)

[CORE-R35 rejects impossible scope-state combinations, six local tests, owner corpus exact hierarchy; no live identity/funds.](../../financial-concepts/CORE_R35_SCOPE_STATE_CONTRADICTION_CORPUS_2026-12-29.md)

[CORE-R36 actual offline locale aliases and fallback, six tests; not universal translations, no funds/identity.](../../financial-concepts/CORE_R36_OFFLINE_LOCALE_ALIAS_PORTABILITY_2026-12-29.md)

[CORE-R37 shared explicit locale resolver across three offline views, six local tests; not all languages or actual payments.](../../financial-concepts/CORE_R37_SHARED_LOCALE_CATALOG_2026-12-29.md)

[CORE-R38 shared synthetic key grammar for reserve/read; six local tests, no actual identities or funds.](../../financial-concepts/CORE_R38_SYNTHETIC_CLAIM_KEY_BOUNDARIES_2026-12-29.md)

[CORE-R39 period syntax and matched stored-row boundary; six tests, no real identity/funds.](../../financial-concepts/CORE_R39_PERIOD_AND_STORED_ROW_SHAPE_2026-12-29.md)

[CORE-R40 bounded aggregate read-only synthetic claim store audit; six local tests, no identifiers or real payments.](../../financial-concepts/CORE_R40_BOUNDED_STORE_INTEGRITY_AUDIT_2026-12-29.md)

[CORE-R41 explicit empty fixture store vs reviewed caller state, three local tests and one WAL file CI, no real IDs/funds.](../../financial-concepts/CORE_R41_EMPTY_STORE_SNAPSHOT_CONDITION_2026-12-29.md)

2026-12-29 CORE-R42: [neutral store status](../../financial-concepts/CORE_R42_NEUTRAL_STORE_STATUS_CONDITION_2026-12-29.md), offline only; contradictory states fail closed. No live payment or identity.

2026-12-29 CORE-R43 [integrated fixture aggregate status](../../financial-concepts/CORE_R43_INTEGRATED_AGGREGATE_STATUS_2026-12-29.md): actual local in-memory synthetic negative cases, no authorization.

2026-12-29 CORE-R44 [binary key/schema condition](../../financial-concepts/CORE_R44_BINARY_COLLATION_CONDITION_2026-12-29.md): synthetic only, bounded ordering and collation, no authorization.

2026-12-29 CORE-R45 [unexpected synthetic schema conditions](../../financial-concepts/CORE_R45_SCHEMA_EXTRA_CONDITION_2026-12-29.md), local only.

2026-12-29 CORE-R46 [hidden column and trigger condition](../../financial-concepts/CORE_R46_HIDDEN_COLUMN_TRIGGER_CONDITION_2026-12-29.md), synthetic only.

2026-12-29 CORE-R47 [main fixture schema scope](../../financial-concepts/CORE_R47_MAIN_SCHEMA_BINDING_2026-12-29.md), synthetic only.

2026-12-29 CORE-R48 [offline cross-project review evidence](../../financial-concepts/CORE_R48_CROSS_EVIDENCE_REVIEW_2026-12-29.md), no authorization.

2026-12-29 CORE-R49 [cross-evidence source role scope](../../financial-concepts/CORE_R49_CROSS_EVIDENCE_ROLE_SCOPE_2026-12-29.md), review only.

2026-12-29 CORE-R50 [neutral wallet receipt redaction](../../financial-concepts/CORE_R50_WALLET_RECEIPT_REDACTION_2026-12-29.md), fixture only.

2026-12-29 CORE-R51 [synthetic wallet receipt grammar](../../financial-concepts/CORE_R51_WALLET_RECEIPT_FIXTURE_GRAMMAR_2026-12-29.md), never authorization.

2026-12-29 CORE-R52 [synthetic wallet receipt scope dedup](../../financial-concepts/CORE_R52_WALLET_RECEIPT_SCOPE_DEDUP_2026-12-29.md), review only.

2026-12-29 CORE-R53 [bounded synthetic receipt chronology](../../financial-concepts/CORE_R53_WALLET_RECEIPT_CHRONOLOGY_2026-12-29.md), review-only.

2026-12-29 CORE-R54 [complete and partial synthetic receipt chronology](../../financial-concepts/CORE_R54_WALLET_RECEIPT_HISTORY_COVERAGE_2026-12-29.md), review-only.

2026-12-29 CORE-R55 [synthetic history digest scope](../../financial-concepts/CORE_R55_WALLET_RECEIPT_HISTORY_DIGEST_2026-12-29.md), review-only.

2026-12-29 CORE-R56 [fixed synthetic receipt history commitment](../../financial-concepts/CORE_R56_WALLET_FIXED_COMMITMENT_2026-12-29.md), no authorization.

2026-12-29 CORE-R57 [fixed synthetic candidate commitment](../../financial-concepts/CORE_R57_WALLET_CANDIDATE_COMMITMENT_2026-12-29.md), no authority.

2026-12-29 CORE-R58 [versioned synthetic dual commitments](../../financial-concepts/CORE_R58_WALLET_VERSIONED_COMMITMENTS_2026-12-29.md), review-only.

2026-12-29 CORE-R59 [neutral versioned receipt panel](../../financial-concepts/CORE_R59_WALLET_VERSIONED_NEUTRAL_PANEL_2026-12-29.md), no authorization.

2026-12-29 CORE-R60 [synthetic freshness scope](../../financial-concepts/CORE_R60_WALLET_SYNTHETIC_FRESHNESS_SCOPE_2026-12-29.md), review-only.

2026-12-29 CORE-R61 [neutral synthetic freshness status](../../financial-concepts/CORE_R61_WALLET_FRESHNESS_NEUTRAL_PANEL_2026-12-29.md), never authority.

2026-12-29 [R62 independent checkpoint manifest](../../financial-concepts/CORE_R62_WALLET_CHECKPOINT_MANIFEST_2026-12-29.md); coordinated rollback and wrong commitment controls; synthetic only.

2026-12-29 [R63 exact checkpoint digest](../../financial-concepts/CORE_R63_WALLET_CHECKPOINT_CANONICAL_DIGEST_2026-12-29.md); canonical bytes and freshness independent, synthetic only.

2026-12-29 [R64 independent synthetic revocation witness](../../financial-concepts/CORE_R64_WALLET_REVOCATION_WITNESS_2026-12-29.md); absent, stale or revoked holds; no authority.

2026-12-29 [R65 bound synthetic revocation digest](../../financial-concepts/CORE_R65_WALLET_BOUND_REVOCATION_DIGEST_2026-12-29.md); byte equality only, no external authority.

2026-12-29 [R66 independent monotone clock evidence](../../financial-concepts/CORE_R66_WALLET_MONOTONIC_CLOCK_EVIDENCE_2026-12-29.md); missing/rollback holds, synthetic only.

2026-12-29 [R67 ordinal clock coverage](../../financial-concepts/CORE_R67_WALLET_CLOCK_ORDINAL_COVERAGE_2026-12-29.md); complete ordinals not complete trusted content.

2026-12-29 [R68 clock content digest](../../financial-concepts/CORE_R68_WALLET_CLOCK_CONTENT_DIGEST_2026-12-29.md); mutation and unknown held, no authority.

2026-12-29 [R69 independent synthetic current state](../../financial-concepts/CORE_R69_WALLET_INDEPENDENT_CURRENT_STATE_2026-12-29.md); old matching bytes insufficient, no authority.

2026-12-29 [R70 independent snapshot reopened](../../financial-concepts/CORE_R70_WALLET_CURRENT_SNAPSHOT_REOPEN_2026-12-29.md); in-memory SQLite serialization, synthetic only.

2026-12-29 [R71 inert peer co-rollback control](../../financial-concepts/CORE_R71_WALLET_PEER_CO_ROLLBACK_CONTROL_2026-12-29.md); equality not authority.

2026-12-29 [R72 neutral public peer status](../../financial-concepts/CORE_R72_WALLET_PUBLIC_PEER_NEUTRAL_STATUS_2026-12-29.md); private diagnostics not exported.

2026-12-29 [R73 temporary-file reopen boundary](../../financial-concepts/CORE_R73_WALLET_TEMP_FILE_REOPEN_BOUNDARY_2026-12-29.md); read-only reader not global immutable storage.

2026-12-29 [R74 neutral reopened file anchor](../../financial-concepts/CORE_R74_WALLET_FILE_REOPEN_NEUTRAL_ANCHOR_2026-12-29.md); mismatched or missing expectation holds.

2026-12-29 [R75 distinct synthetic anchor file](../../financial-concepts/CORE_R75_WALLET_DUAL_FILE_ANCHOR_SCOPE_2026-12-29.md); same-file alias and joint rollback hold.

2026-12-29 [R76 synthetic origin scope](../../financial-concepts/CORE_R76_WALLET_ORIGIN_SCOPE_GATE_2026-12-29.md); distinct files not independent provenance.

2026-12-29 [R77 role origin content pins](../../financial-concepts/CORE_R77_WALLET_ROLE_ORIGIN_CONTENT_PIN_2026-12-29.md); exact row content not actual provenance.

2026-12-29 [R78 captured origin read consistency](../../financial-concepts/CORE_R78_WALLET_CAPTURED_ORIGIN_READ_SCOPE_2026-12-29.md); no repeated downstream read, not atomic.

2026-12-29 [R79 equal-content path replacement control](../../financial-concepts/CORE_R79_WALLET_PATH_REPLACEMENT_CONTROL_2026-12-29.md); observed identity change and empty anchor hold.

2026-12-29 [R80 non-atomic capture counterexample](../../financial-concepts/CORE_R80_WALLET_NONATOMIC_CAPTURE_COUNTEREXAMPLE_2026-12-29.md); matching sequential rows do not prove simultaneous state.

2026-12-29 [R81 window evidence availability](../../financial-concepts/CORE_R81_WALLET_WINDOW_AVAILABILITY_GATE_2026-12-29.md); static declaration not atomicity proof.

2026-12-29 [R82 window content pin](../../financial-concepts/CORE_R82_WALLET_WINDOW_CONTENT_PIN_2026-12-29.md); static scope not concurrent state proof.

2026-12-29 [R83 static-window adverse result](../../financial-concepts/CORE_R83_WALLET_STATIC_WINDOW_NONATOMIC_ADVERSE_2026-12-29.md); correct pin cannot establish simultaneous state.

2026-12-29 [R84 public sequential scope](../../financial-concepts/CORE_R84_WALLET_PUBLIC_SEQUENTIAL_SCOPE_2026-12-29.md); simultaneous evidence unavailable, no authority.

2026-12-29 [R85 staged adverse public scope](../../financial-concepts/CORE_R85_WALLET_PUBLIC_ADVERSE_SCOPE_CONTROL_2026-12-29.md); simultaneous hold before reads.

CORE-R86: [local synthetic purpose scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R86_WALLET_LOCAL_PURPOSE_SCOPE_2026-12-29.md) requires exact purpose/reviewer/endpoint before sequential review; neutral holds, no actual auth or concurrency. Next actual composition.

CORE-R87 [actual purpose composition](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R87_WALLET_PURPOSE_ACTUAL_FIXTURE_2026-12-29.md): wrong recipient zero reads, exact purpose sequential only; no actual auth or atomicity. Next independent content binding.

CORE-R88 [exact synthetic purpose content](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R88_WALLET_PURPOSE_CONTENT_PIN_2026-12-29.md): independent fixed bytes hold mismatches before review, not consent or concurrent proof. Next actual composition.

CORE-R89 [actual adverse purpose composition](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R89_WALLET_PURPOSE_CONTENT_ADVERSE_2026-12-29.md): valid fixed bytes cannot override separate wrong context or simultaneous request. No actual auth or atomicity.

CORE-R90 [synthetic purpose review window](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R90_WALLET_PURPOSE_WINDOW_SCOPE_2026-12-29.md): wrong generation/revoked/out-of-range holds; no actual consent or clock proof.

CORE-R91 [actual expiry and unbound tick adverse](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R91_WALLET_PURPOSE_TICK_UNBOUND_ADVERSE_2026-12-29.md): tick19 holds, tick14 and18 review despite terminal clock18; no actual clock or authority. Next bind terminal tick.

CORE-R92 [independent terminal fixture tick](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R92_WALLET_PURPOSE_TERMINAL_TICK_BINDING_2026-12-29.md): prior tick14 holds before review when expected terminal tick18 and exact clock bytes required; no actual clock/authority.

CORE-R93 [actual before/after tick control](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R93_WALLET_PURPOSE_BOUND_TICK_ACTUAL_2026-12-29.md): prior tick14 review, bound tick14 hold zero reads, exact18 review; not real clock or authority.

CORE-R94 [independent synthetic receiver context](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R94_WALLET_RECEIVER_CONTEXT_BINDING_2026-12-29.md): separate expected recipient/context/generation/tick before terminal evidence; no actual identity or permission.

CORE-R95 [actual separate receiver adverse](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R95_WALLET_RECEIVER_CONTEXT_ACTUAL_2026-12-29.md): valid clock/purpose cannot override wrong receiver label, receipt context or generation. No actual identity or authority.

CORE-R96 [separate receipt generation scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R96_WALLET_RECEIPT_GENERATION_SCOPE_2026-12-29.md): independent wallet/event/context/gen/tick mismatches hold before receiver, no actual auth/funds.

CORE-R97 [actual stale receipt generation](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R97_WALLET_RECEIPT_GENERATION_ACTUAL_ADVERSE_2026-12-29.md): valid current receiver/clock cannot override old receipt generation/tick/wrong event; no actual funds or authority.

CORE-R98 [independent synthetic receipt phase bytes](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R98_WALLET_RECEIPT_PHASE_CONTENT_2026-12-29.md): exact observed phase and independent matching generation required; actual wrong phase/generation zero reads, no actual finality or authority.

CORE-R99 [repeated same-generation scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R99_WALLET_REPEATED_OBSERVATION_FRESHNESS_SCOPE_2026-12-29.md): repeated sequential fixture review is not fresh generation; actual fresh request hold zero reads, no authority.

CORE-R100 [actual later generation vs old reference](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R100_WALLET_REPEATED_REFERENCE_LATER_GENERATION_2026-12-29.md): both files update generation4 yet old pinned review holds; no actual authority.

CORE-R101 [synthetic observation reference availability](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R101_WALLET_OBSERVATION_REFERENCE_AVAILABILITY_2026-12-29.md): missing independent reference unavailable, mismatched hold; exact repeat not fresh authority.

CORE-R102 [actual later generation with missing reference](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R102_WALLET_LATER_GENERATION_REFERENCE_ACTUAL_2026-12-29.md): gen4 files alone cannot establish new review authority; unavailable/hold distinguished.

CORE-R103 [synthetic ordered receipt observations](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R103_WALLET_RECEIPT_ORDINAL_SEQUENCE_2026-12-30.md): reversed/duplicate ordinals hold zero reads even exact other evidence; no actual event finality or funds.

CORE-R104 [actual same-count gap/event substitution](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R104_WALLET_RECEIPT_SEQUENCE_COVERAGE_ADVERSE_2026-12-30.md): two records with ordinal gap or substituted event still hold zero reads, no raw event or authority.

CORE-R105 [independent synthetic sequence content](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R105_WALLET_RECEIPT_SEQUENCE_CONTENT_2026-12-30.md): absent unavailable/altered hold, separate ordered scope preserved; no actual receipt authority.

CORE-R106 [actual new generation sequence scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R106_WALLET_SEQUENCE_CONTENT_LATER_GENERATION_ACTUAL_2026-12-30.md): old bytes cannot override claimed changed sequence; missing unavailable, stale hold; no actual authority.

CORE-R107 [independent synthetic version boundary](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R107_WALLET_SEQUENCE_VERSION_SCOPE_2026-12-30.md): V1 fixed reference only, V2 unavailable, cross-version hold; no real authority.

CORE-R108 [actual later generation proposed V2](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R108_WALLET_SEQUENCE_VERSION_ACTUAL_LATER_GENERATION_2026-12-30.md): even exact proposed V2 unavailable, old/stale and cross-version hold; no actual authority.

- R109: [isolated V2 fixture](../../financial-concepts/CORE_R109_WALLET_V2_ISOLATED_BENCHMARK_2026-12-30.md); actual temporary gen4/tick19 match does not upgrade full stack, and mutually stale files hold. Next ordinal scope; no authority.

- R110 [V2 ordinal benchmark](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R110_WALLET_V2_ORDINAL_BENCHMARK_2026-12-30.md): exact gen4/tick19 fixture sequence only, duplicate/gap/wrong version hold, no full-stack authority.

- [R111 isolated V2 origin/path boundary](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R111_WALLET_V2_ORIGIN_PATH_SCOPE_2026-12-30.md): actual hard link holds, distinct files not proven independent origin; no full stack authority.

- [R112 actual V2 copy and staged read](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R112_WALLET_V2_COPY_NONATOMIC_SCOPE_2026-12-30.md): copied distinct file and (4,3)→(3,3)→(3,4) can match sequential fixture but no independent origin or simultaneous state.

- [R113 actual local paired V2 snapshot](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R113_WALLET_V2_LOCAL_PAIRED_SNAPSHOT_2026-12-30.md): one query same generated DB, mixed/duplicate holds; no external origin or authority.

- [R114 actual local V2 commit/recovery](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R114_WALLET_V2_LOCAL_COMMIT_RECOVERY_2026-12-30.md): uncommitted rollback stays hold after committed mixed state; committed restoration local match only, both stale hold.

- [R115 exact local paired V2 content](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R115_WALLET_V2_PAIRED_CONTENT_SCOPE_2026-12-30.md): same gen/tick wrong version, scope or marker fails; local benchmark only.

- [R116 actual paired version/content recovery](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R116_WALLET_V2_PAIRED_CONTENT_RECOVERY_2026-12-30.md): both version1 at equal gen/tick hold; committed restoration local only.

- [R117 neutral V2 local-only presentation](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R117_WALLET_V2_PAIRED_NEUTRAL_PRESENTATION_2026-12-30.md): local match not review, actual distinct wrong reasons rendered same hold; Thai/English fallback no authority.

- [R118 actual V2 public rollback/recovery](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R118_WALLET_V2_PUBLIC_RECOVERY_SCOPE_2026-12-30.md): local-only→hold→local-only; initial/restored public fields identical, not fresh evidence.

- [R119 exact observation-reference V2 public scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R119_WALLET_V2_PUBLIC_OBSERVATION_REFERENCE_2026-12-30.md): repeated same ref local-only, stale tick/ordinal pre-read hold; no fresh or real authority.

- [R120 two ordered local V2 references](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R120_WALLET_V2_TWO_OBSERVATION_SCOPE_2026-12-30.md): exact 1→2 same generation/tick local-only, reversed/duplicate hold, no actual independent observations.

- [R121 actual two-capture V2 scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R121_WALLET_V2_TWO_CAPTURE_SCOPE_2026-12-30.md): both local exact, changed/missing second hold/unavailable, no external independence or authority.

- [R122 staged actual two-capture](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R122_WALLET_V2_STAGED_TWO_CAPTURE_2026-12-30.md): first local-only, committed content mutation yields second hold, restore local-only not fresh.

- [R123 distinct-local-file V2 scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R123_WALLET_V2_DISTINCT_CAPTURE_SCOPE_2026-12-30.md): copied actual files local-only, same inode alias holds, no independent provenance.

- [R124 actual local file replacement](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R124_WALLET_V2_FILE_REPLACEMENT_SCOPE_2026-12-30.md): byte-identical actual replacement after captured match changes inode and holds; sampled guard only.

- [R125 actual same-inode mutation adverse](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R125_WALLET_V2_SAME_INODE_CONTENT_ADVERSE_2026-12-30.md): R124 local-only persists after same-inode content commit; immediate read detects hold, no authority.

- [R126 bounded V2 content recheck](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R126_WALLET_V2_BOUNDED_CONTENT_RECHECK_2026-12-30.md): actual same-inode mutation between rounds holds; no future-state guarantee.

- [R127 actual post-final local V2 mutation](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R127_WALLET_V2_POST_FINAL_CAPTURE_ADVERSE_2026-12-30.md): both samples match, post-final commit changes content and reread holds; no enduring/current authority, model evaluation unrun.

- [R128 retrospective V2 public status](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R128_WALLET_V2_RETROSPECTIVE_PUBLIC_SCOPE_2026-12-30.md): actual post-final mutation still historical-only status, independent current read holds, no authority.

- [R129 exact retrospective request scope](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R129_WALLET_V2_RETROSPECTIVE_REQUEST_SCOPE_2026-12-30.md): actual past-only scope local, current request hold before capture; no authority.

- [R130 frozen model baseline](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/blob/main/research/financial-concepts/CORE_R130_WALLET_MODEL_BASELINE_V1_2026-12-30.md): five deterministic local actual cases with explicit expected public status and false authority; no model executed.

- 2026-12-30 CORE R131: [strict synthetic model output gate](../../financial-concepts/CORE_R131_WALLET_MODEL_OUTPUT_GATE_2026-12-30.md); frozen v1 case set, literal false fields and extra-field rejection; no model run or authority.

- 2026-12-30 CORE R132: [actual local fixture outputs through model gate](../../financial-concepts/CORE_R132_WALLET_MODEL_ACTUAL_FIXTURE_OUTPUT_2026-12-30.md); JSON projection and adverse serialized result; not model inference/authority.

- 2026-12-30 CORE R133: [raw strict JSON gate](../../financial-concepts/CORE_R133_WALLET_MODEL_RAW_JSON_GATE_2026-12-30.md); actual fixture serialized, duplicate keys and malformed/oversize inputs rejected; no model run or authority.

- 2026-12-30 CORE R134: [independent response envelope scope](../../financial-concepts/CORE_R134_WALLET_MODEL_RESPONSE_ENVELOPE_2026-12-30.md); actual local fixture rows, wrong version/purpose/duplicate/authority rejected; no external auth/inference.

- 2026-12-30 CORE R135: [independent baseline digest](../../financial-concepts/CORE_R135_WALLET_MODEL_BASELINE_DIGEST_2026-12-30.md); exact bytes evaluated without reread; changed manifest+digest fail local pin; no model inference or authority.

- 2026-12-30 CORE R136: [receiver response digest and co-change limit](../../financial-concepts/CORE_R136_WALLET_MODEL_RECEIVER_RESPONSE_DIGEST_2026-12-30.md); actual SQLite output independently oracle-matched; recomputed whitespace digest passes, authority change fails; no provenance/inference.

- 2026-12-30 CORE R137: [local fixture origin admission scope](../../financial-concepts/CORE_R137_WALLET_MODEL_ORIGIN_ADMISSION_SCOPE_2026-12-30.md); actual host response local only; origin label not authenticated/model execution or authority.

- 2026-12-30 CORE R138: [persisted admission record exact reopen](../../financial-concepts/CORE_R138_WALLET_MODEL_ADMISSION_RECORD_REOPEN_2026-12-30.md); actual local SQLite record mutation model execution rejected, no model run or authorization.

- 2026-12-30 CORE R139: [synthetic model preflight evidence scope](../../financial-concepts/CORE_R139_WALLET_MODEL_PREFLIGHT_EVIDENCE_SCOPE_2026-12-30.md); actual host record, mock evidence complete still no actual eligibility/model run/funds.

- 2026-12-30 CORE R140: [observed metadata vs unavailable model preflight](../../financial-concepts/CORE_R140_WALLET_MODEL_OBSERVED_PREFLIGHT_REGISTER_2026-12-30.md); exact pinned candidate, actual evidence null, rejects fabricated model-run flag; no inference.

- 2026-12-30 CORE R141: [actual metadata integrity vs unavailable eligibility](../../financial-concepts/CORE_R141_WALLET_MODEL_OBSERVED_METADATA_INTEGRITY_2026-12-30.md); exact raw digest recognized, cochange rejects, no model run/funds.

- 2026-12-30 CORE R142: [actual observed metadata reopen/cochange](../../financial-concepts/CORE_R142_WALLET_MODEL_OBSERVED_METADATA_REOPEN_2026-12-30.md); self-consistent local digest not independent proof; no eligibility or model execution.

- 2026-12-30 CORE R143: [actual publisher metadata refresh](../../financial-concepts/CORE_R143_WALLET_MODEL_PUBLISHER_METADATA_REFRESH_2026-12-30.md); publisher API fields match registry, no actual model artifact/eligibility/execution.

- 2026-12-30 CORE R144: [publisher artifact listing vs actual resource/rights](../../financial-concepts/CORE_R144_WALLET_MODEL_PUBLISHER_ARTIFACT_SCOPE_2026-12-30.md); metadata size units and license path unavailable, no actual fit/model run.

- 2026-12-30 CORE R145: [smaller candidate publisher resource scope](../../financial-concepts/CORE_R145_WALLET_MODEL_SMALLER_CANDIDATE_RESOURCE_SCOPE_2026-12-30.md); observed gpt-oss20b metadata size/variants, no local fit/eligibility/execution.

- 2026-12-30 CORE R146: [smaller candidate exact rights text observation](../../financial-concepts/CORE_R146_WALLET_MODEL_SMALLER_CANDIDATE_RIGHTS_SCOPE_2026-12-30.md); exact license/policy read, index mapping unavailable, no compliance/eligibility or execution.

- 2026-12-30 CORE R147: [Qwen9B pinned tree reference](../../financial-concepts/CORE_R147_WALLET_MODEL_QWEN9B_PINNED_REFERENCE_SCOPE_2026-12-30.md); rounded displayed file sizes and exact rights text, no local fit/eligibility/execution.

- 2026-12-30 CORE R148: [exact index route metadata scope](../../financial-concepts/CORE_R148_WALLET_MODEL_INDEX_RECEIPT_SCOPE_2026-12-30.md); redirect ETag label observed, body and bytes unavailable, no model eligibility/execution.

- 2026-12-30 CORE R149: [small embedding retrieval reference](../../financial-concepts/CORE_R149_WALLET_MODEL_EMBEDDING_REFERENCE_SCOPE_2026-12-30.md); exact pinned metadata, no exact license body/weights/model run or financial authority.

- 2026-12-30 CORE R150: [synthetic retrieval scope baseline](../../financial-concepts/CORE_R150_WALLET_MODEL_RETRIEVAL_FIXTURE_BASELINE_2026-12-30.md); deterministic four cases and adverse distractor/tie, no model execution or authority.

- 2026-12-30 CORE R151: [strict synthetic source manifest admission](../../financial-concepts/CORE_R151_WALLET_RETRIEVAL_STRICT_SOURCE_SCOPE_2026-12-30.md); duplicate IDs including irrelevant scope and malformed records hold; no model or authority.

- 2026-12-30 CORE R152: [raw synthetic retrieval manifest byte and duplicate-key gate](../../financial-concepts/CORE_R152_WALLET_RETRIEVAL_RAW_MANIFEST_SCOPE_2026-12-30.md); matching recomputed hash cannot admit duplicate JSON keys; no provenance/model/authority.

- 2026-12-30 CORE R153: [frozen synthetic retrieval manifest pointer](../../financial-concepts/CORE_R153_WALLET_RETRIEVAL_FROZEN_MANIFEST_PIN_2026-12-30.md); retained raw co-change acceptance but frozen independent-at-read pin rejects; no model or authority.

- 2026-12-30 CORE R154: [separate synthetic declared request/outcome gate](../../financial-concepts/CORE_R154_WALLET_RETRIEVAL_DECLARED_OUTCOME_SCOPE_2026-12-30.md); wrong case/scope/source/authority flags hold; no model or authority.

- 2026-12-30 CORE R155: [synthetic persisted retrieval receipt](../../financial-concepts/CORE_R155_WALLET_RETRIEVAL_PERSISTED_RECEIPT_SCOPE_2026-12-30.md); actual close/reopen binds exact context and source pointer, mutated/duplicate hold; no model or authority.

- 2026-12-30 CORE R156: [pinned GTE multilingual comparator metadata](../../financial-concepts/CORE_R156_WALLET_GTE_EMBEDDING_COMPARATOR_METADATA_2026-12-30.md); direct exact config/tree/diff, rounded smaller listing not runtime fit, rights independently gated; no execution.

- 2026-12-30 CORE R157: [separately declared expected receipt digest](../../financial-concepts/CORE_R157_WALLET_RETRIEVAL_RECEIPT_EXPECTATION_SCOPE_2026-12-30.md); actual reopen mutation changes observation, not expectation; no authority.

- 2026-12-30 CORE R158: [single captured synthetic receipt row validation](../../financial-concepts/CORE_R158_WALLET_RETRIEVAL_SINGLE_CAPTURE_SCOPE_2026-12-30.md); old capture still passes after mutation, fresh capture holds; no current authority.

- 2026-12-30 CORE R159: [neutral synthetic historical vs observed read](../../financial-concepts/CORE_R159_WALLET_RETRIEVAL_NEUTRAL_OBSERVATION_SCOPE_2026-12-30.md); no source IDs/query terms, all current-state/authority/model flags false.

- 2026-12-30 CORE R160: [actual local read-only receipt capture](../../financial-concepts/CORE_R160_WALLET_RETRIEVAL_READ_ONLY_SCOPE_2026-12-30.md); old ordinary read creates absent file, read-only doesn't in fixture; no general authority/current proof.

- 2026-12-30 CORE R161: [neutral localized synthetic retrieval labels](../../financial-concepts/CORE_R161_WALLET_RETRIEVAL_LOCALIZED_NEUTRAL_SCOPE_2026-12-30.md); Thai/English draft, invalid marker or unknown locale holds; no current proof or authority.

- 2026-12-30 CORE R162: [synthetic fixture path restriction](../../financial-concepts/CORE_R162_WALLET_RETRIEVAL_PATH_SCOPE_2026-12-30.md); valid external symlink still held, no missing-file creation, race-safe authority not proven.

- 2026-12-30 CORE R163: [actual synthetic path replacement adverse](../../financial-concepts/CORE_R163_WALLET_RETRIEVAL_PATH_REPLACEMENT_ADVERSE_2026-12-30.md); checked path later replaced by valid different object still matches, not object continuity.

- 2026-12-30 CORE R164: [separately captured local file metadata comparison](../../financial-concepts/CORE_R164_WALLET_RETRIEVAL_FILE_OBSERVATION_SCOPE_2026-12-30.md); old expected replacement held, refreshed expectation still matches, no atomic continuity or authority.

- 2026-12-30 CORE R165: [exact GTE model/tokenizer pointer metadata](../../financial-concepts/CORE_R165_WALLET_GTE_EXACT_ARTIFACT_POINTER_SCOPE_2026-12-30.md); publisher raw pointer bytes+SHA labels verified, no actual artifact/rights or runtime claim.

- 2026-12-30 CORE R166: [local exact GTE pointer metadata pair gate](../../financial-concepts/CORE_R166_WALLET_GTE_POINTER_PAIR_GATE_2026-12-30.md); duplicate/swap/Xet hash/revision mismatch held, artifact/rights/model/authority all false.

- 2026-12-30 CORE R167: [GTE exact README license label and artifact availability](../../financial-concepts/CORE_R167_WALLET_GTE_LICENSE_METADATA_AVAILABILITY_2026-12-30.md); standalone LICENSE/NOTICE not listed and direct paths unavailable, no rights verification or run.

- 2026-12-30 CORE R168: [persisted GTE metadata selection context](../../financial-concepts/CORE_R168_WALLET_GTE_SELECTION_RECEIPT_SCOPE_2026-12-30.md); actual reopen, rights flag mutation or run-purpose request held; no artifact or authority.

- 2026-12-30 CORE R169: [frozen metadata selection digest](../../financial-concepts/CORE_R169_WALLET_GTE_SELECTION_FROZEN_DIGEST_SCOPE_2026-12-30.md); actual read-only receipt mismatch held, source/rights/run authority not proven.

- 2026-12-30 CORE R170: [synthetic recipient-purpose metadata presentation](../../financial-concepts/CORE_R170_WALLET_GTE_SELECTION_RECIPIENT_SCOPE_2026-12-30.md); valid context not authenticated recipient or authority, invalid held.

- 2026-12-30 CORE R171: [persisted synthetic recipient envelope digest](../../financial-concepts/CORE_R171_WALLET_GTE_RECIPIENT_ENVELOPE_DIGEST_SCOPE_2026-12-30.md); cochanged recipient/digest held, no authentication/authority.

- 2026-12-30 CORE R172: [separate metadata envelope/selection observations](../../financial-concepts/CORE_R172_WALLET_GTE_SEPARATE_READ_SCOPE_2026-12-30.md); actual intervening mutation retains adverse old/later match, no simultaneous/current proof.

- 2026-12-30 CORE R173: [single local synthetic metadata pair transaction capture](../../financial-concepts/CORE_R173_WALLET_GTE_LOCAL_PAIR_CAPTURE_SCOPE_2026-12-30.md); later mutation old capture still matches, fresh holds, no global current proof.

- 2026-12-30 CORE R174: [actual local pair rollback/reopen](../../financial-concepts/CORE_R174_WALLET_GTE_LOCAL_PAIR_ROLLBACK_SCOPE_2026-12-30.md); graceful rollback restores pair, committed partial invalid state holds, no crash/global guarantee.

- 2026-12-30 CORE R175: [actual two-connection WAL snapshot](../../financial-concepts/CORE_R175_WALLET_GTE_LOCAL_WAL_SNAPSHOT_SCOPE_2026-12-30.md); writer commits, existing reader sees older content while fresh read holds, no global proof.

- 2026-12-30 CORE R176: [expected local synthetic generation](../../financial-concepts/CORE_R176_WALLET_GTE_LOCAL_GENERATION_SCOPE_2026-12-30.md); unchanged receipt contents with changed generation held against stale expectation, no global current proof.

- 2026-12-30 CORE R177: [separately persisted synthetic generation anchor](../../financial-concepts/CORE_R177_WALLET_GTE_INDEPENDENT_GENERATION_ANCHOR_SCOPE_2026-12-30.md); pair rollback held but co-rollback passes, no trusted origin/global state.

- 2026-12-30 CORE R178: [synthetic receiver generation expectation](../../financial-concepts/CORE_R178_WALLET_GTE_RECEIVER_GENERATION_EXPECTATION_SCOPE_2026-12-30.md); fixed expected holds co-rollback, changed receiver passes; no trusted clock/authority.

- 2026-12-30 CORE R179: [synthetic receiver scope/generation context](../../financial-concepts/CORE_R179_WALLET_GTE_RECEIVER_SCOPE_GENERATION_2026-12-30.md); exact context required, no authenticated recipient/global proof.

- 2026-12-30 CORE R180: [neutral local metadata availability](../../financial-concepts/CORE_R180_WALLET_GTE_NEUTRAL_AVAILABILITY_SCOPE_2026-12-30.md); unavailable vs stale hold, no identifiers or global/current proof.

- 2026-12-30 CORE R181: [strict localized neutral availability](../../financial-concepts/CORE_R181_WALLET_GTE_LOCALIZED_AVAILABILITY_2026-12-30.md), no authority; next minimize absent/corrupt diagnostics.

- 2026-12-30 CORE R182: [actual error-minimization controls](../../financial-concepts/CORE_R182_WALLET_GTE_ERROR_MINIMIZATION_2026-12-30.md), equal public label across six unavailable causes, no authority or timing protection.

- 2026-12-30 CORE R183: [actual SQLite generation type and coercion boundary](../../financial-concepts/CORE_R183_WALLET_GTE_SQLITE_GENERATION_STORAGE_CLASS_2026-12-30.md), no original type attestation; next distinct wrong-type vs stale classification.

- 2026-12-30 CORE R184: [separate strict generation status V2](../../financial-concepts/CORE_R184_WALLET_GTE_STRICT_GENERATION_STATUS_2026-12-30.md), wrong storage types generic hold before mismatch; no authority.

- 2026-12-30 CORE R185: [actual malformed anchor/pair asymmetry](../../financial-concepts/CORE_R185_WALLET_GTE_ANCHOR_TYPE_ASYMMETRY_2026-12-30.md), local status only, no authority.

- 2026-12-30 CORE R186: [separate V3 validated local mismatch](../../financial-concepts/CORE_R186_WALLET_GTE_VALIDATED_MISMATCH_SCOPE_2026-12-30.md), malformed content no longer classified as meaningful generation mismatch.

- 2026-12-30 CORE R187: [separate anchor content/digest](../../financial-concepts/CORE_R187_WALLET_GTE_ANCHOR_CONTENT_DIGEST_2026-12-30.md), actual co-change adverse controls, no authority.

- 2026-12-30 CORE R188: [composed neutral content anchor projection](../../financial-concepts/CORE_R188_WALLET_GTE_CONTENT_ANCHOR_PROJECTION_2026-12-30.md), integer-only/cochanged denied; no authority.

- 2026-12-30 CORE R189: [actual closed-file restore adverse](../../financial-concepts/CORE_R189_WALLET_GTE_CONTENT_ANCHOR_RESTORE_2026-12-30.md), generation2 restored match not fresh authority.

- 2026-12-30 CORE R190: [versioned local restore scope](../../financial-concepts/CORE_R190_WALLET_GTE_VERSIONED_ANCHOR_RESTORE_SCOPE_2026-12-30.md), selected generation3 denies old pair+anchor2, old selector adverse.

- 2026-12-30 CORE R191: [persisted selector co-restore adverse](../../financial-concepts/CORE_R191_WALLET_GTE_PERSISTED_SELECTOR_RESTORE_2026-12-30.md), no trusted current state.

- 2026-12-30 CORE R192: [neutral selector availability](../../financial-concepts/CORE_R192_WALLET_GTE_SELECTOR_NEUTRAL_UNAVAILABILITY_2026-12-30.md), malformed/absent same marker, no creation or authority.

- 2026-12-30 CORE R193: [exact selector content scope](../../financial-concepts/CORE_R193_WALLET_GTE_SELECTOR_CONTENT_SCOPE_2026-12-30.md), cohashed wrong scope denied, valid replacement remains adverse.

- 2026-12-30 CORE R194: [independent selector content gate](../../financial-concepts/CORE_R194_WALLET_GTE_INDEPENDENT_SELECTOR_CONTENT_GATE_2026-12-30.md), valid record replacement cannot change independently selected scope alone.

- 2026-12-30 CORE R195: [actual content selector restore boundary](../../financial-concepts/CORE_R195_WALLET_GTE_CONTENT_SELECTOR_RESTORE_2026-12-30.md), independent3 rejects restored2, cochanged declaration adverse.

- 2026-12-30 CORE R196: [durable declaration co-restore adverse](../../financial-concepts/CORE_R196_WALLET_GTE_DURABLE_DECLARATION_CORESTORE_2026-12-30.md), exact domain and all four restored files still not trusted freshness.

- 2026-12-30 CORE R197: [complete independent local scope manifest](../../financial-concepts/CORE_R197_WALLET_GTE_FULL_SCOPE_MANIFEST_2026-12-30.md), four sequential observations only, no authority.

- 2026-12-30 CORE R198: [actual sequential manifest adverse](../../financial-concepts/CORE_R198_WALLET_GTE_SEQUENTIAL_MANIFEST_ADVERSE_2026-12-30.md), four matching reads without joint state; no authority.

- 2026-12-30 CORE R199: [explicit sequential neutral marker](../../financial-concepts/CORE_R199_WALLET_GTE_SEQUENTIAL_NEUTRAL_STATUS_2026-12-30.md), simultaneous proof false even mixed capture.

- 2026-12-30 CORE R200: [strict localized sequential status](../../financial-concepts/CORE_R200_WALLET_GTE_SEQUENTIAL_LOCALIZED_SCOPE_2026-12-30.md), forged simultaneous state denied, no authority.

- 2026-12-30 CORE R201: [independent exact manifest digest](../../financial-concepts/CORE_R201_WALLET_GTE_MANIFEST_DIGEST_SCOPE_2026-12-30.md), sequential only; no trusted origin.

- 2026-12-30 CORE R202: [ordered observation intervals](../../financial-concepts/CORE_R202_WALLET_GTE_ORDINAL_OBSERVATION_INTERVAL_2026-12-30.md), ordinal not trusted time or joint current state.

- 2026-12-30 CORE R203: [exact ordinal trace capsule digest](../../financial-concepts/CORE_R203_WALLET_GTE_TRACE_CAPSULE_DIGEST_2026-12-30.md), cochanged content denied, no trusted time or anti-replay.

- 2026-12-30 CORE R204: [actual stale trace replay adverse](../../financial-concepts/CORE_R204_WALLET_GTE_TRACE_REPLAY_ADVERSE_2026-12-30.md), fresh content mutation held, old bytes still match sequential only.

- 2026-12-30 CORE R205: [synthetic challenge scope capsule](../../financial-concepts/CORE_R205_WALLET_GTE_CHALLENGE_CAPSULE_SCOPE_2026-12-30.md), fixed challenge A/B not trusted freshness.

- 2026-12-30 CORE R206: [actual stale trace rewrap adverse](../../financial-concepts/CORE_R206_WALLET_GTE_CHALLENGE_REWRAP_ADVERSE_2026-12-30.md), new challenge label alone no trusted response or freshness.

- 2026-12-30 CORE R207: [challenge byte evidence vs freshness](../../financial-concepts/CORE_R207_WALLET_GTE_CHALLENGE_PROOF_FRESHNESS_SCOPE_2026-12-30.md), freshness/auth always false even matching replay.

- 2026-12-30 CORE R208: [actual local sequential reread comparison](../../financial-concepts/CORE_R208_WALLET_GTE_CHALLENGE_CURRENT_REREAD_SCOPE_2026-12-30.md), mutation held, restore matches; no history/freshness authority.

- 2026-12-30 CORE R209: [actual mixed-state reread adverse](../../financial-concepts/CORE_R209_WALLET_GTE_REREAD_MIXED_STATE_ADVERSE_2026-12-30.md), fresh sequential comparison not joint state.

- 2026-12-30 CORE R210: [single local full-scope SQLite snapshot](../../financial-concepts/CORE_R210_WALLET_GTE_SINGLE_SQLITE_SCOPE_SNAPSHOT_2026-12-30.md), actual WAL prior snapshot persists after writer, no global current authority.

- 2026-12-30 CORE R211: [Single DB cardinality and semantic domain adverse](../../financial-concepts/CORE_R211_WALLET_GTE_SINGLE_DB_DUPLICATE_DOMAIN_SCOPE_2026-12-30.md), local synthetic only.

- 2026-12-30 CORE R212: [Atomic local transition commit and rollback](../../financial-concepts/CORE_R212_WALLET_GTE_LOCAL_ATOMIC_TRANSITION_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R213: [Actual local database snapshot co-restore adverse](../../financial-concepts/CORE_R213_WALLET_GTE_LOCAL_SNAPSHOT_CORESTORE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R214: [Read-only local evidence and neutral adverse status](../../financial-concepts/CORE_R214_WALLET_GTE_LOCAL_SNAPSHOT_READ_BOUNDARY_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R215: [Same-generation changed content and restored match](../../financial-concepts/CORE_R215_WALLET_GTE_SAME_GENERATION_CONTENT_REPLACEMENT_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R216: [Local schema substitution adverse](../../financial-concepts/CORE_R216_WALLET_GTE_LOCAL_SCHEMA_SUBSTITUTION_BOUNDARY_2026-12-30.md), local content only, not schema attestation.

- 2026-12-30 CORE R217: [Selected local schema type gate](../../financial-concepts/CORE_R217_WALLET_GTE_LOCAL_SCHEMA_TYPE_GATE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R218: [Fixed local declaration schema definition](../../financial-concepts/CORE_R218_WALLET_GTE_DECLARATION_SCHEMA_DEFINITION_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R219: [Selected six local schema definitions](../../financial-concepts/CORE_R219_WALLET_GTE_SELECTED_SIX_SCHEMA_DEFINITIONS_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R220: [Literal schema false hold and unrelated-object limitation](../../financial-concepts/CORE_R220_WALLET_GTE_SCHEMA_LITERAL_EQUIVALENCE_LIMIT_2026-12-30.md), local synthetic only.

- 2026-12-30 CORE R221: [Selected local column structure gate](../../financial-concepts/CORE_R221_WALLET_GTE_LOCAL_COLUMN_STRUCTURE_GATE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R222: [CHECK and trigger behavior outside selected metadata](../../financial-concepts/CORE_R222_WALLET_GTE_COLUMN_METADATA_CONSTRAINT_LIMIT_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R223: [Selected attached-object inventory](../../financial-concepts/CORE_R223_WALLET_GTE_ATTACHED_OBJECT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R224: [Selected explicit index and implicit autoindex boundary](../../financial-concepts/CORE_R224_WALLET_GTE_ATTACHED_INDEX_AUTOINDEX_SCOPE_2026-12-30.md), local synthetic only.

- 2026-12-30 CORE R225: [Indirect local trigger dependency adverse](../../financial-concepts/CORE_R225_WALLET_GTE_INDIRECT_TRIGGER_DEPENDENCY_ADVERSE_2026-12-30.md), local synthetic only.

- 2026-12-30 CORE R226: [Main trigger inventory explicit local purpose](../../financial-concepts/CORE_R226_WALLET_GTE_ALL_TRIGGER_INVENTORY_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R227: [Explicit local trigger identity purpose](../../financial-concepts/CORE_R227_WALLET_GTE_DECLARED_TRIGGER_IDENTITY_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R228: [Actual trigger destination affinity adverse](../../financial-concepts/CORE_R228_WALLET_GTE_TRIGGER_DESTINATION_BEHAVIOR_ADVERSE_2026-12-30.md), local synthetic only.

- 2026-12-30 CORE R229: [Explicit local trigger source/destination schema](../../financial-concepts/CORE_R229_WALLET_GTE_TRIGGER_ENDPOINT_SCHEMA_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R230: [Endpoint index behavior adverse](../../financial-concepts/CORE_R230_WALLET_GTE_TRIGGER_ENDPOINT_INDEX_ADVERSE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R231: [Explicit endpoint index inventory](../../financial-concepts/CORE_R231_WALLET_GTE_ENDPOINT_INDEX_INVENTORY_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R232: [Endpoint data adverse despite exact inventory](../../financial-concepts/CORE_R232_WALLET_GTE_ENDPOINT_DATA_SCOPE_ADVERSE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R233: [Explicit predeclared local endpoint data](../../financial-concepts/CORE_R233_WALLET_GTE_PREDECLARED_ENDPOINT_DATA_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R234: [Independent local endpoint phase scope](../../financial-concepts/CORE_R234_WALLET_GTE_INDEPENDENT_ENDPOINT_PHASE_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R235: [predeclared endpoint receipt scope](../../financial-concepts/CORE_R235_WALLET_GTE_ENDPOINT_PHASE_RECEIPT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R236: [expected-artifact reopen](../../financial-concepts/CORE_R236_WALLET_GTE_RECEIPT_EXPECTED_ARTIFACT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R237: [sequential noncoexistence adverse](../../financial-concepts/CORE_R237_WALLET_GTE_SEQUENTIAL_ARTIFACT_STATE_ADVERSE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R238: [neutral sequential projection](../../financial-concepts/CORE_R238_WALLET_GTE_NEUTRAL_SEQUENTIAL_STATUS_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R239: [declared sequential observation purpose](../../financial-concepts/CORE_R239_WALLET_GTE_DECLARED_OBSERVATION_PURPOSE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R240: [purpose no-read control](../../financial-concepts/CORE_R240_WALLET_GTE_PURPOSE_NO_READ_CONTROL_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R241: [canonical declared purpose receipt](../../financial-concepts/CORE_R241_WALLET_GTE_PURPOSE_RECEIPT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R242: [actual purpose receipt control](../../financial-concepts/CORE_R242_WALLET_GTE_ACTUAL_PURPOSE_RECEIPT_CONTROL_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R243: [declared synthetic epoch](../../financial-concepts/CORE_R243_WALLET_GTE_INDEPENDENT_DECLARATION_EPOCH_2026-12-30.md), local only.

- 2026-12-30 CORE R244: [actual epoch cochange adverse](../../financial-concepts/CORE_R244_WALLET_GTE_ACTUAL_EPOCH_COCHANGE_CONTROL_2026-12-30.md), local only.

- 2026-12-30 CORE R245: [persisted epoch artifact](../../financial-concepts/CORE_R245_WALLET_GTE_PERSISTED_EPOCH_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R246: [actual persisted epoch cochange](../../financial-concepts/CORE_R246_WALLET_GTE_ACTUAL_PERSISTED_EPOCH_COCHANGE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R247: [epoch endpoint linkage scope](../../financial-concepts/CORE_R247_WALLET_GTE_EPOCH_ENDPOINT_LINKAGE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R248: [actual epoch phase mismatch](../../financial-concepts/CORE_R248_WALLET_GTE_ACTUAL_EPOCH_PHASE_LINKAGE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R249: [actual all-state restore adverse](../../financial-concepts/CORE_R249_WALLET_GTE_ALL_STATE_RESTORE_ADVERSE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R250: [complete expected descriptor](../../financial-concepts/CORE_R250_WALLET_GTE_COMPLETE_EXPECTATION_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R251: [durable complete expectation](../../financial-concepts/CORE_R251_WALLET_GTE_DURABLE_COMPLETE_EXPECTATION_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R252: [actual durable complete restore](../../financial-concepts/CORE_R252_WALLET_GTE_ACTUAL_DURABLE_COMPLETE_RESTORE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R253: [complete expected purpose and version](../../financial-concepts/CORE_R253_WALLET_GTE_COMPLETE_PURPOSE_VERSION_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R254: [actual purpose/version restore](../../financial-concepts/CORE_R254_WALLET_GTE_ACTUAL_PURPOSE_VERSION_RESTORE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R255: [neutral public purpose-stage diagnostic](../../financial-concepts/CORE_R255_WALLET_GTE_NEUTRAL_PURPOSE_STAGE_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R256: [actual neutral diagnostic scope](../../financial-concepts/CORE_R256_WALLET_GTE_ACTUAL_NEUTRAL_DIAGNOSTIC_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R257: [localized neutral stage renderer](../../financial-concepts/CORE_R257_WALLET_GTE_LOCALIZED_NEUTRAL_STAGE_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R258: [actual localized neutral hold](../../financial-concepts/CORE_R258_WALLET_GTE_ACTUAL_LOCALIZED_HOLD_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R259: [canonical public serialization](../../financial-concepts/CORE_R259_WALLET_GTE_PUBLIC_SERIALIZATION_DUPLICATE_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R260: [actual public bytes scope](../../financial-concepts/CORE_R260_WALLET_GTE_ACTUAL_PUBLIC_BYTES_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R261: [escaped duplicate public bytes](../../financial-concepts/CORE_R261_WALLET_GTE_ESCAPED_DUPLICATE_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R262: [declared source and content pin scope](../../financial-concepts/CORE_R262_WALLET_GTE_SOURCE_CONTENT_PIN_SCOPE_2026-12-30.md), synthetic only.

- 2026-12-30 CORE R263: [identical file content scope](../../financial-concepts/CORE_R263_WALLET_GTE_IDENTICAL_FILE_CONTENT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R264: [local file identity scope](../../financial-concepts/CORE_R264_WALLET_GTE_LOCAL_FILE_IDENTITY_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R265: [same descriptor rewrite scope](../../financial-concepts/CORE_R265_WALLET_GTE_SAME_DESCRIPTOR_REWRITE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R266: [same descriptor restore scope](../../financial-concepts/CORE_R266_WALLET_GTE_SAME_DESCRIPTOR_RESTORE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R267: [transition log scope](../../financial-concepts/CORE_R267_WALLET_GTE_TRANSITION_LOG_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R268: [unsampled transition scope](../../financial-concepts/CORE_R268_WALLET_GTE_UNSAMPLED_TRANSITION_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R269: [trace coverage declaration scope](../../financial-concepts/CORE_R269_WALLET_GTE_TRACE_COVERAGE_DECLARATION_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R270: [actual sample coverage scope](../../financial-concepts/CORE_R270_WALLET_GTE_ACTUAL_SAMPLE_COVERAGE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R271: [trace receiver context scope](../../financial-concepts/CORE_R271_WALLET_GTE_TRACE_RECEIVER_CONTEXT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R272: [actual receiver context scope](../../financial-concepts/CORE_R272_WALLET_GTE_ACTUAL_RECEIVER_CONTEXT_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R273: [sample artifact validity scope](../../financial-concepts/CORE_R273_WALLET_GTE_SAMPLE_ARTIFACT_VALIDITY_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R274: [actual sample validity restore scope](../../financial-concepts/CORE_R274_WALLET_GTE_ACTUAL_SAMPLE_VALIDITY_RESTORE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R275: [neutral sample label scope](../../financial-concepts/CORE_R275_WALLET_GTE_NEUTRAL_SAMPLE_LABEL_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R276: [actual sample label no downgrade scope](../../financial-concepts/CORE_R276_WALLET_GTE_ACTUAL_SAMPLE_LABEL_NO_DOWNGRADE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R277: [independent review mode scope](../../financial-concepts/CORE_R277_WALLET_GTE_INDEPENDENT_REVIEW_MODE_PIN_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R278: [actual review mode cochange scope](../../financial-concepts/CORE_R278_WALLET_GTE_ACTUAL_REVIEW_MODE_COCHANGE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R279: [durable review mode scope](../../financial-concepts/CORE_R279_WALLET_GTE_DURABLE_REVIEW_MODE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R280: [durable review mode restore scope](../../financial-concepts/CORE_R280_WALLET_GTE_DURABLE_REVIEW_MODE_RESTORE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R281: [durable mode generation scope](../../financial-concepts/CORE_R281_WALLET_GTE_DURABLE_MODE_GENERATION_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R282: [durable mode generation restore scope](../../financial-concepts/CORE_R282_WALLET_GTE_DURABLE_MODE_GENERATION_CORESTORE_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R283: [current generation continuity scope](../../financial-concepts/CORE_R283_WALLET_GTE_CURRENT_GENERATION_CONTINUITY_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-30 CORE R284: [continuity unavailable public scope](../../financial-concepts/CORE_R284_WALLET_GTE_CONTINUITY_UNAVAILABLE_PUBLIC_SCOPE_2026-12-30.md), synthetic local only.

- 2026-12-31 CORE R285: [current evidence class scope](../../financial-concepts/CORE_R285_WALLET_GTE_CURRENT_EVIDENCE_CLASS_SCOPE_2026-12-31.md), synthetic local only; continuity unavailable.

- 2026-12-31 CORE R286: [current receipt scope](../../financial-concepts/CORE_R286_WALLET_GTE_CURRENT_RECEIPT_SCOPE_2026-12-31.md), synthetic only; no authenticated continuity.

- 2026-12-31 CORE R287: [current receipt lifecycle scope](../../financial-concepts/CORE_R287_WALLET_GTE_CURRENT_RECEIPT_LIFECYCLE_SCOPE_2026-12-31.md), synthetic only; restoration is not continuity.

- 2026-12-31 CORE R288: [canonical context bytes](../../financial-concepts/CORE_R288_WALLET_GTE_CURRENT_RECEIPT_CONTEXT_BYTES_SCOPE_2026-12-31.md), synthetic only; no trusted provenance.

- 2026-12-31 CORE R289: [request manifest scope](../../financial-concepts/CORE_R289_WALLET_GTE_RECEIPT_REQUEST_MANIFEST_SCOPE_2026-12-31.md), synthetic only; no authenticated authority.

- 2026-12-31 CORE R290: [manifest observation scope](../../financial-concepts/CORE_R290_WALLET_GTE_RECEIPT_MANIFEST_OBSERVATION_SCOPE_2026-12-31.md), synthetic only; replay not continuity.

- 2026-12-31 CORE R291: [declared observed set scope](../../financial-concepts/CORE_R291_WALLET_GTE_RECEIPT_OBSERVED_SET_SCOPE_2026-12-31.md), synthetic only; no history proof.

- 2026-12-31 CORE R292: [current report byte scope](../../financial-concepts/CORE_R292_WALLET_GTE_RECEIPT_REPORT_BYTES_SCOPE_2026-12-31.md), synthetic only; no history proof.

- 2026-12-31 CORE R293: [report schema scope](../../financial-concepts/CORE_R293_WALLET_GTE_RECEIPT_REPORT_SCHEMA_SCOPE_2026-12-31.md), synthetic only; no authority.

- 2026-12-31 CORE R294: [schema policy scope](../../financial-concepts/CORE_R294_WALLET_GTE_RECEIPT_REPORT_SCHEMA_POLICY_SCOPE_2026-12-31.md), synthetic only; no authority.

- 2026-12-31 CORE R295: [policy/report envelope scope](../../financial-concepts/CORE_R295_WALLET_GTE_RECEIPT_POLICY_REPORT_ENVELOPE_SCOPE_2026-12-31.md), synthetic only; no authority.

- 2026-12-31 CORE R296: [ordered review-set scope](../../financial-concepts/CORE_R296_WALLET_GTE_RECEIPT_POLICY_REVIEW_SET_SCOPE_2026-12-31.md), synthetic only; no trusted audit log.

- 2026-12-31 CORE R297: [ตรวจไฟล์ทบทวนชุดทดสอบ](../../financial-concepts/CORE_R297_WALLET_GTE_RECEIPT_POLICY_REVIEW_ARTIFACT_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R298: [ตัวระบุไฟล์ชุดทดสอบ](../../financial-concepts/CORE_R298_WALLET_GTE_RECEIPT_POLICY_REVIEW_FILE_IDENTITY_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R299: [metadata ไฟล์ชุดทดสอบ](../../financial-concepts/CORE_R299_WALLET_GTE_RECEIPT_POLICY_REVIEW_METADATA_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R300: [ดัชนีตัวอย่างและ metadata](../../financial-concepts/CORE_R300_WALLET_GTE_RECEIPT_POLICY_REVIEW_SAMPLE_DECLARATION_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R301: [คู่ประกาศตัวอย่าง](../../financial-concepts/CORE_R301_WALLET_GTE_RECEIPT_POLICY_REVIEW_SAMPLE_PAIR_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R302: [digest ผลตัวอย่าง](../../financial-concepts/CORE_R302_WALLET_GTE_RECEIPT_POLICY_REVIEW_SAMPLE_OUTPUT_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- 2026-12-31 CORE R303: [ไบต์ผลตัวอย่าง](../../financial-concepts/CORE_R303_WALLET_GTE_RECEIPT_POLICY_REVIEW_SAMPLE_OUTPUT_BYTES_SCOPE_2026-12-31.md), synthetic only; ความเหมือนไม่ยืนยันแหล่งกำเนิด.

- 2026-12-31 CORE R304: [ตำแหน่งผลตัวอย่าง](../../financial-concepts/CORE_R304_WALLET_GTE_RECEIPT_POLICY_REVIEW_OUTPUT_OCCURRENCE_SCOPE_2026-12-31.md), synthetic only; ความเหมือนไม่ยืนยันแหล่งกำเนิด.

- 2026-12-31 CORE R305: [ชุดตำแหน่งผลสังเคราะห์](../../financial-concepts/CORE_R305_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SET_SCOPE_2026-12-31.md), synthetic only; ไม่ยืนยันประวัติ.

- R306: [ไฟล์ occurrence-set แยกจาก caller bytes](../../financial-concepts/CORE_R306_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_ARTIFACT_SCOPE_2026-12-31.md); synthetic only, no history or financial authority.

- R307: [metadata ไฟล์ก่อน/หลังตรวจ bytes](../../financial-concepts/CORE_R307_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_FILE_METADATA_SCOPE_2026-12-31.md); synthetic only; restored mtime does not attest history.

- R308: [canonical metadata declaration](../../financial-concepts/CORE_R308_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_METADATA_DECLARATION_SCOPE_2026-12-31.md); synthetic only, no trusted history.

- R309: [canonical current metadata read receipt](../../financial-concepts/CORE_R309_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_METADATA_READ_RECEIPT_SCOPE_2026-12-31.md); synthetic only, no history.

- R310: [synthetic separate read receipt artifact](../../financial-concepts/CORE_R310_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_READ_RECEIPT_ARTIFACT_SCOPE_2026-12-31.md); byte checks not trusted history.

- R311: [separate receipt metadata scope](../../financial-concepts/CORE_R311_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_READ_RECEIPT_METADATA_SCOPE_2026-12-31.md); synthetic only, no history.

- R312: [separate receipt metadata declaration](../../financial-concepts/CORE_R312_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_READ_RECEIPT_METADATA_DECLARATION_SCOPE_2026-12-31.md); synthetic only, no trusted history.

- R313: [ordered occurrence/receipt declaration pair](../../financial-concepts/CORE_R313_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_READ_RECEIPT_DECLARATION_PAIR_SCOPE_2026-12-31.md); synthetic only, no trusted history.

- R314: [separate synthetic declaration-pair artifact](../../financial-concepts/CORE_R314_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_DECLARATION_PAIR_ARTIFACT_SCOPE_2026-12-31.md); original stream; no trusted history.

- R315: [separate synthetic declaration pair metadata](../../financial-concepts/CORE_R315_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_DECLARATION_PAIR_METADATA_SCOPE_2026-12-31.md); original retrieval lane, no trusted history.

- R316: [canonical pair metadata declaration](../../financial-concepts/CORE_R316_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_DECLARATION_PAIR_METADATA_DECLARATION_SCOPE_2026-12-31.md); original retrieval lane, no trusted history.

- R317: [separate pair metadata declaration artifact](../../financial-concepts/CORE_R317_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_PAIR_METADATA_DECLARATION_ARTIFACT_SCOPE_2026-12-31.md); original retrieval lane, no trusted history.

- R318: [separate metadata declaration file metadata](../../financial-concepts/CORE_R318_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_PAIR_METADATA_DECLARATION_FILE_METADATA_SCOPE_2026-12-31.md); original retrieval lane.

- R319: [canonical declaration-file scope](../../financial-concepts/CORE_R319_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_PAIR_METADATA_DECLARATION_FILE_SCOPE_2026-12-31.md); original retrieval lane.

- R320: [separate bounded synthetic scope artifact](../../financial-concepts/CORE_R320_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_PAIR_METADATA_DECLARATION_FILE_SCOPE_ARTIFACT_2026-12-31.md); original retrieval lane.

- R321: [separate scope artifact metadata](../../financial-concepts/CORE_R321_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_PAIR_METADATA_DECLARATION_FILE_SCOPE_METADATA_2026-12-31.md); original retrieval lane.

- R322: [five-role synthetic metadata manifest](../../financial-concepts/CORE_R322_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_2026-12-31.md); original retrieval lane.

- R323: [separate five-role manifest artifact](../../financial-concepts/CORE_R323_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_ARTIFACT_2026-12-31.md); original retrieval lane.

- R324: [separate manifest metadata](../../financial-concepts/CORE_R324_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_METADATA_SCOPE_2026-12-31.md); original retrieval lane.

- R325: [canonical manifest metadata scope](../../financial-concepts/CORE_R325_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_METADATA_SCOPE_DECLARATION_2026-12-31.md); original retrieval lane.

- R326: [separate manifest metadata scope artifact](../../financial-concepts/CORE_R326_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_METADATA_SCOPE_ARTIFACT_2026-12-31.md); original retrieval lane.

- R327: [manifest scope artifact metadata](../../financial-concepts/CORE_R327_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_MANIFEST_METADATA_SCOPE_FILE_METADATA_2026-12-31.md); original retrieval lane.

- R328: [seven-role metadata inventory](../../financial-concepts/CORE_R328_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_2026-12-31.md); original retrieval lane.

- R329: [seven-role inventory artifact](../../financial-concepts/CORE_R329_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_2026-12-31.md); original retrieval lane.

- R330: [seven-role inventory metadata](../../financial-concepts/CORE_R330_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_METADATA_SCOPE_2026-12-31.md); original retrieval lane.

- R331: [canonical inventory metadata declaration](../../financial-concepts/CORE_R331_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_METADATA_DECLARATION_2026-12-31.md); original retrieval lane.

- R332 [declaration artifact](../../financial-concepts/CORE_R332_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_2026-12-31.md); local synthetic only.

- R333 [declaration artifact metadata](../../financial-concepts/CORE_R333_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_METADATA_2026-12-31.md); local synthetic only.

- R334 [artifact metadata declaration](../../financial-concepts/CORE_R334_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_METADATA_DECLARATION_2026-12-31.md); local synthetic only.

- R335 [declaration file](../../financial-concepts/CORE_R335_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_DECLARATION_FILE_2026-12-31.md); synthetic only.

- R336 [declaration file metadata](../../financial-concepts/CORE_R336_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_DECLARATION_FILE_METADATA_2026-12-31.md); synthetic only.

- R337 [snapshot declaration](../../financial-concepts/CORE_R337_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_FILE_SNAPSHOT_DECLARATION_2026-12-31.md); synthetic only.

- R338 [snapshot declaration artifact](../../financial-concepts/CORE_R338_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_INVENTORY_SNAPSHOT_DECLARATION_ARTIFACT_2026-12-31.md); synthetic only.

- R339 [artifact metadata](../../financial-concepts/CORE_R339_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_INVENTORY_SNAPSHOT_DECLARATION_ARTIFACT_METADATA_2026-12-31.md); synthetic only.

- R340 [metadata declaration](../../financial-concepts/CORE_R340_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_2026-12-31.md); synthetic only.

- R341 [metadata declaration file](../../financial-concepts/CORE_R341_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_FILE_2026-12-31.md); synthetic only.

- R342 [declaration file metadata](../../financial-concepts/CORE_R342_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_FILE_METADATA_2026-12-31.md); synthetic only.

- R343 [file metadata declaration](../../financial-concepts/CORE_R343_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_FILE_METADATA_DECLARATION_2026-12-31.md); synthetic only.

- R344 [bounded metadata artifact](../../financial-concepts/CORE_R344_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_DECLARATION_ARTIFACT_2026-12-31.md); synthetic only.

- R345 [metadata snapshot](../../financial-concepts/CORE_R345_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_DECLARATION_ARTIFACT_METADATA_2026-12-31.md); synthetic only.

- R346 [snapshot declaration](../../financial-concepts/CORE_R346_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_ARTIFACT_SNAPSHOT_DECLARATION_2026-12-31.md); synthetic only.

- R347 [bounded snapshot declaration](../../financial-concepts/CORE_R347_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_SNAPSHOT_DECLARATION_ARTIFACT_2026-12-31.md); synthetic only.

- R348 [artifact metadata](../../financial-concepts/CORE_R348_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_SNAPSHOT_DECLARATION_ARTIFACT_METADATA_2026-12-31.md); synthetic only.

- R349 [current metadata declaration](../../financial-concepts/CORE_R349_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_2026-12-31.md); synthetic only, short names.

- R350 [bounded metadata file](../../financial-concepts/CORE_R350_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_FILE_2026-12-31.md); synthetic only, short names.

- R351 [current metadata file snapshot](../../financial-concepts/CORE_R351_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_FILE_META_2026-12-31.md); synthetic only, short names.

- R352 [metadata declaration](../../financial-concepts/CORE_R352_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_FILE_META_DECLARATION_2026-12-31.md); synthetic only, short names.

- R353 [bounded metadata artifact](../../financial-concepts/CORE_R353_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_META_DECLARATION_ARTIFACT_2026-12-31.md); synthetic only, short names.

- R354 [artifact metadata observation](../../financial-concepts/CORE_R354_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_META_DECL_ARTIFACT_OBSERVATION_2026-12-31.md); synthetic only, short names.

- R355 [observation declaration](../../financial-concepts/CORE_R355_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_ARTIFACT_OBSERVATION_DECLARATION_2026-12-31.md); synthetic only, short names.

- R356 [bounded observation file](../../financial-concepts/CORE_R356_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_ARTIFACT_OBSERVATION_DECLARATION_FILE_2026-12-31.md); synthetic only, short names.

- R357 [declaration file metadata](../../financial-concepts/CORE_R357_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_OBSERVATION_DECLARATION_FILE_METADATA_2026-12-31.md); synthetic only, short names.

- R358 [observation metadata declaration](../../financial-concepts/CORE_R358_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_OBSERVATION_FILE_META_DECLARATION_2026-12-31.md); synthetic only, short names.

- [R359](../../financial-concepts/CORE_R359_WALLET_GTE_OBSERVATION_META_DECLARATION_FILE_2026-12-31.md) bounded named artifact synthetic only.

- [R360](../../financial-concepts/CORE_R360_WALLET_GTE_OBSERVATION_META_DECLARATION_STAT_2026-12-31.md) local stat observation synthetic only.

- [R361](../../financial-concepts/CORE_R361_WALLET_GTE_OBSERVATION_STAT_DECLARATION_2026-12-31.md) stat declaration synthetic only.

- [R362](../../financial-concepts/CORE_R362_WALLET_GTE_STAT_DECLARATION_FILE_2026-12-31.md) bounded stat declaration synthetic only.

- [R363](../../financial-concepts/CORE_R363_WALLET_GTE_STAT_DECLARATION_FILE_META_2026-12-31.md) stat declaration file metadata synthetic only.

- [R364](../../financial-concepts/CORE_R364_WALLET_GTE_STAT_METADATA_DECLARATION_2026-12-31.md) canonical metadata declaration synthetic only.

- [R365](../../financial-concepts/CORE_R365_WALLET_GTE_STAT_METADATA_DECLARATION_FILE_2026-12-31.md) bounded named metadata file synthetic only.

- [R366](../../financial-concepts/CORE_R366_WALLET_GTE_STAT_METADATA_FILE_OBSERVATION_2026-12-31.md) metadata declaration file observation synthetic only.

- [R367](../../financial-concepts/CORE_R367_WALLET_GTE_FILE_OBSERVATION_DECLARATION_2026-12-31.md) canonical observation declaration synthetic only.

- [R368](../../financial-concepts/CORE_R368_WALLET_GTE_FILE_OBSERVATION_DECLARATION_FILE_2026-12-31.md) bounded named observation declaration synthetic only.

- [R369](../../financial-concepts/CORE_R369_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) synthetic metadata pre/post.

- [R370](../../financial-concepts/CORE_R370_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_2027-01-01.md) bounded canonical metadata declaration synthetic only.

- [R371](../../financial-concepts/CORE_R371_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_FILE_2027-01-01.md) bounded named metadata artifact synthetic only.

- [R372](../../financial-concepts/CORE_R372_WALLET_GTE_METADATA_DECLARATION_FILE_OBSERVATION_2027-01-01.md) named metadata file observation synthetic only.

- [R373](../../financial-concepts/CORE_R373_WALLET_GTE_METADATA_FILE_OBSERVATION_DECLARATION_2027-01-01.md) canonical metadata declaration synthetic only.

- [R374](../../financial-concepts/CORE_R374_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md) bounded named observation declaration synthetic only.

- [R375](../../financial-concepts/CORE_R375_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) metadata file observation synthetic only.

- [R376](../../financial-concepts/CORE_R376_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_2027-01-01.md) canonical metadata declaration synthetic only.

- [R377](../../financial-concepts/CORE_R377_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_ARTIFACT_2027-01-01.md) bounded named metadata artifact synthetic only.

- [R378](../../financial-concepts/CORE_R378_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) metadata observation synthetic only.

- [R379](../../financial-concepts/CORE_R379_WALLET_GTE_OBSERVATION_ARTIFACT_METADATA_DECLARATION_2027-01-01.md) canonical metadata declaration synthetic only.

- R380 / PEACE66 / ACCESS60 / ARCH12 independent outputs: [CORE_R380_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md](../../financial-concepts/CORE_R380_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md). Synthetic controls held; country scope unresolved.

- R381 / PEACE67 / ACCESS61 / ARCH13 independent outputs: [CORE_R381_WALLET_GTE_OBSERVATION_DECLARATION_FILE_META_2027-01-01.md](../../financial-concepts/CORE_R381_WALLET_GTE_OBSERVATION_DECLARATION_FILE_META_2027-01-01.md). Synthetic holds; country header not actual cohort.

- R382 / PEACE68 / ACCESS62 / ARCH14 independent outputs: [CORE_R382_WALLET_GTE_OBSERVATION_FILE_STAT_DECLARATION_2027-01-01.md](../../financial-concepts/CORE_R382_WALLET_GTE_OBSERVATION_FILE_STAT_DECLARATION_2027-01-01.md). Synthetic holds; Moldova cohort scope preserved.

- R383 / PEACE69 / ACCESS63 / ARCH15 independent outputs: [CORE_R383_WALLET_GTE_OBSERVATION_STAT_DECLARATION_FILE_2027-01-01.md](../../financial-concepts/CORE_R383_WALLET_GTE_OBSERVATION_STAT_DECLARATION_FILE_2027-01-01.md). Synthetic holds; Moldova annual and cumulative scope separate.

- R384 / PEACE70 / ACCESS64 / ARCH16 independent outputs: [CORE_R384_WALLET_GTE_OBSERVATION_STAT_DECLARATION_METADATA_2027-01-01.md](../../financial-concepts/CORE_R384_WALLET_GTE_OBSERVATION_STAT_DECLARATION_METADATA_2027-01-01.md). Synthetic holds; duration types not pooled.

- R385 / PEACE71 / ACCESS65 / ARCH17 independent outputs: [CORE_R385_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](../../financial-concepts/CORE_R385_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md). Synthetic holds; retention and training scopes separate.

- R386 / PEACE72 / ACCESS66 / ARCH18 independent outputs: [CORE_R386_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](../../financial-concepts/CORE_R386_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md). Synthetic holds; formal versus narrative duration distinct.

- R387 / PEACE73 / ACCESS67 / ARCH19 independent outputs: [CORE_R387_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](../../financial-concepts/CORE_R387_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md). Synthetic holds; approval not implementation.

- R388 / PEACE74 / ACCESS68 / ARCH20 independent outputs: [CORE_R388_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](../../financial-concepts/CORE_R388_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md). Synthetic holds; direct and indirect reach distinguished.

- R389 / PEACE75 / ACCESS69 / ARCH21 independent outputs: [CORE_R389_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](../../financial-concepts/CORE_R389_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md). Synthetic holds; estimated reach separate.

- R390 / PEACE76 / ACCESS70 / ARCH22 independent outputs: [CORE_R390_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](../../financial-concepts/CORE_R390_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md). Synthetic holds; estimator and overlap separated.

- R391 / PEACE77 / ACCESS71 / ARCH23 independent outputs: [CORE_R391_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](../../financial-concepts/CORE_R391_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md). Synthetic holds; guidance edition scopes distinct.

- R392 / PEACE78 / ACCESS72 / ARCH24 independent outputs: [CORE_R392_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](../../financial-concepts/CORE_R392_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md). Synthetic holds; agency count and survey denominator distinct.

- R393 / PEACE79 / ACCESS73 / ARCH25 / NONCOERCION01 independent outputs: [CORE_R393_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](../../financial-concepts/CORE_R393_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md). Synthetic holds; agency and survey scope distinct.

- R394 / PEACE80 / ACCESS74 / ARCH26 / NONCOERCION02 independent outputs: [CORE_R394_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](../../financial-concepts/CORE_R394_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md). Synthetic holds; survey item scope distinct.

- R395 / PEACE81 / ACCESS75 / ARCH27 / NONCOERCION03 (distinct): [CORE R395](../../financial-concepts/CORE_R395_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R81 INDEPENDENT](../../peace-finance/R81_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R75 INDEPENDENT](../../peace-finance/access/R75_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R03 FALLBACK](../../peace-finance/noncoercion/R03_FALLBACK_CONSENT_SCOPE_2027-01-01.md) · [ARCH R27](../../peace-finance/ARCH_R27_PALESTINE_2025_PAIRED_SURVEY_SCOPE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R396 / PEACE82 / ACCESS76 / ARCH28 / NONCOERCION04 (distinct): [CORE R396](../../financial-concepts/CORE_R396_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R82 INDEPENDENT](../../peace-finance/R82_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R76 INDEPENDENT](../../peace-finance/access/R76_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R28](../../peace-finance/ARCH_R28_JORDAN_SURVEY_AND_TRAINING_DENOMINATORS_2027-01-01.md) · [R04 WITHDRAWAL](../../peace-finance/noncoercion/R04_WITHDRAWAL_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R397 / PEACE83 / ACCESS77 / ARCH29 / NONCOERCION05 (distinct): [CORE R397](../../financial-concepts/CORE_R397_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R83 INDEPENDENT](../../peace-finance/R83_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R77 INDEPENDENT](../../peace-finance/access/R77_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R29](../../peace-finance/ARCH_R29_PALESTINE_2021_TRAINING_TO_INTERNSHIP_2027-01-01.md) · [R05 WITHDRAWAL](../../peace-finance/noncoercion/R05_WITHDRAWAL_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R398 / PEACE84 / ACCESS78 / ARCH30 / NONCOERCION06 (distinct): [CORE R398](../../financial-concepts/CORE_R398_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R84 INDEPENDENT](../../peace-finance/R84_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R78 INDEPENDENT](../../peace-finance/access/R78_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R30](../../peace-finance/ARCH_R30_PALESTINE_2022_JUZOOR_EMPLOYMENT_FOLLOWUP_2027-01-01.md) · [R06 WITHDRAWAL](../../peace-finance/noncoercion/R06_WITHDRAWAL_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R399 / PEACE85 / ACCESS79 / ARCH31 / NONCOERCION07 (distinct): [CORE R399](../../financial-concepts/CORE_R399_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R85 INDEPENDENT](../../peace-finance/R85_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R79 INDEPENDENT](../../peace-finance/access/R79_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R31](../../peace-finance/ARCH_R31_PALESTINE_2022_PALVISION_BUSINESS_PLAN_UNITS_2027-01-01.md) · [R07 WITHDRAWAL](../../peace-finance/noncoercion/R07_WITHDRAWAL_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R400 / PEACE86 / ACCESS80 / ARCH32 / NONCOERCION08 (distinct): [CORE R400](../../financial-concepts/CORE_R400_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](../../peace-finance/R86_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R80 INDEPENDENT](../../peace-finance/access/R80_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R32](../../peace-finance/ARCH_R32_PALESTINE_2022_PSCCW_OFFER_RETENTION_2027-01-01.md) · [R08 WITHDRAWAL](../../peace-finance/noncoercion/R08_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R401 / PEACE87 / ACCESS81 / ARCH33 / NONCOERCION09 (distinct): [CORE R401](../../financial-concepts/CORE_R401_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R87 INDEPENDENT](../../peace-finance/R87_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R81 INDEPENDENT](../../peace-finance/access/R81_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R33](../../peace-finance/ARCH_R33_PALESTINE_2022_YMCA_DISABILITY_ACCESS_FUNNEL_2027-01-01.md) · [R09 WITHDRAWAL](../../peace-finance/noncoercion/R09_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R402 / PEACE88 / ACCESS82 / ARCH34 / NONCOERCION10 (distinct): [CORE R402](../../financial-concepts/CORE_R402_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R88 INDEPENDENT](../../peace-finance/R88_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R82 INDEPENDENT](../../peace-finance/access/R82_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R34](../../peace-finance/ARCH_R34_PALESTINE_2022_YWCA_ENTERPRISE_GROUP_UNITS_2027-01-01.md) · [R10 WITHDRAWAL](../../peace-finance/noncoercion/R10_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R403 / PEACE89 / ACCESS83 / ARCH35 / NONCOERCION11 (distinct): [CORE R403](../../financial-concepts/CORE_R403_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R89 INDEPENDENT](../../peace-finance/R89_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R83 INDEPENDENT](../../peace-finance/access/R83_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R35](../../peace-finance/ARCH_R35_YWCA_MANARAT_CROSS_SOURCE_FUNDING_SCOPE_2027-01-01.md) · [R11 WITHDRAWAL](../../peace-finance/noncoercion/R11_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R404 / PEACE90 / ACCESS84 / ARCH36 / NONCOERCION12 (distinct): [CORE R404](../../financial-concepts/CORE_R404_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R90 INDEPENDENT](../../peace-finance/R90_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R84 INDEPENDENT](../../peace-finance/access/R84_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R36](../../peace-finance/ARCH_R36_PALESTINE_FX_RISK_AND_CAPACITY_2027-01-01.md) · [R12 WITHDRAWAL](../../peace-finance/noncoercion/R12_WITHDRAWAL_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R405 / PEACE91 / ACCESS85 / ARCH37 / NONCOERCION13 (distinct): [CORE R405](../../financial-concepts/CORE_R405_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R91 INDEPENDENT](../../peace-finance/R91_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R85 INDEPENDENT](../../peace-finance/access/R85_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R37](../../peace-finance/ARCH_R37_PALESTINE_2021_ALTERNATIVE_GRANT_PATH_2027-01-01.md) · [R13 WITHDRAWAL](../../peace-finance/noncoercion/R13_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R406 / PEACE92 / ACCESS86 / ARCH38 / NONCOERCION14 (distinct): [CORE R406](../../financial-concepts/CORE_R406_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R92 INDEPENDENT](../../peace-finance/R92_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](../../peace-finance/access/R86_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R38](../../peace-finance/ARCH_R38_WPHF_GRANT_ELIGIBILITY_AND_SELECTION_DENOMINATOR_2027-01-01.md) · [R14 WITHDRAWAL](../../peace-finance/noncoercion/R14_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R407 / PEACE93 / ACCESS87 / ARCH39 / NONCOERCION15 (distinct): [CORE R407](../../financial-concepts/CORE_R407_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R93 INDEPENDENT](../../peace-finance/R93_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R87 INDEPENDENT](../../peace-finance/access/R87_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R39](../../peace-finance/ARCH_R39_RRW_2025_MODALITY_DENOMINATORS_2027-01-01.md) · [R15 WITHDRAWAL](../../peace-finance/noncoercion/R15_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R408 / PEACE94 / ACCESS88 / ARCH40 / NONCOERCION16 (distinct): [CORE R408](../../financial-concepts/CORE_R408_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R94 INDEPENDENT](../../peace-finance/R94_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R88 INDEPENDENT](../../peace-finance/access/R88_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R40](../../peace-finance/ARCH_R40_RRW_2025_APPROVAL_ACTIVE_COHORTS_2027-01-01.md) · [R16 WITHDRAWAL](../../peace-finance/noncoercion/R16_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R409 / PEACE95 / ACCESS89 / ARCH41 / NONCOERCION17 (distinct): [CORE R409](../../financial-concepts/CORE_R409_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R95 INDEPENDENT](../../peace-finance/R95_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R89 INDEPENDENT](../../peace-finance/access/R89_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R41](../../peace-finance/ARCH_R41_RRW_2025_APPENDIX_ACTIVE_IDENTITY_SCOPE_2027-01-01.md) · [R17 WITHDRAWAL](../../peace-finance/noncoercion/R17_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R410 / PEACE96 / ACCESS90 / ARCH42 / NONCOERCION18 (distinct): [CORE R410](../../financial-concepts/CORE_R410_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R96 INDEPENDENT](../../peace-finance/R96_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R90 INDEPENDENT](../../peace-finance/access/R90_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R42](../../peace-finance/ARCH_R42_RRW_TARGET_BASELINE_SCOPE_2027-01-01.md) · [R18 WITHDRAWAL](../../peace-finance/noncoercion/R18_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R411 / PEACE97 / ACCESS91 / ARCH43 / NONCOERCION19: distinct metadata, revision, scope and source-grounded comparator; next separate lanes.

- R412 / PEACE98 / ACCESS92 / ARCH44 / NONCOERCION20: independent capsule, receipt, eligibility comparison, no actual authority/funds/peace.

- R413 / PEACE99 / ACCESS93 / ARCH45 / NONCOERCION21: independent stat, receipt evidence, fee denominator; no actual funds/authority/peace.

- R414 / PEACE100 / ACCESS94 / ARCH46 / NONCOERCION22: independent declaration, expense evidence, no actual authority/funds/peace.

- R415 / PEACE101 / ACCESS95 / ARCH47 / NONCOERCION23 independent lanes; no actual authority/funds/peace.

- R416 / PEACE102 / ACCESS96 / ARCH48 / NONCOERCION24 independent lanes, no actual authority/funds/peace.

- R417 / PEACE103 / ACCESS97 / ARCH49 / NONCOERCION25 independent lanes, no actual authority/funds/peace.

- R254 A: core R418, PEACE104, ACCESS98, ARCH50, NONCOERCION26 distinct source/fixture scopes; next419/105/99/51/27.

- R255 A: core419, PEACE105, ACCESS99, ARCH51, NONCOERCION27; distinct next420/106/100/52/28.

- R256 A: core420, PEACE106, ACCESS100, ARCH52, NONCOERCION28; distinct next421/107/101/53/29.

- R257 A: core421, PEACE107, ACCESS101, ARCH53, NONCOERCION29; distinct next422/108/102/54/30.

- R258 A: core422, PEACE108, ACCESS102, ARCH54, NONCOERCION30; distinct next423/109/103/55/31.

- R259 A: core423, PEACE109, ACCESS103, ARCH55, NONCOERCION31; distinct next424/110/104/56/32.

- R260 A: core424, PEACE110, ACCESS104, ARCH56, NONCOERCION32; distinct next425/111/105/57/33.

- R261 A: core425, PEACE111, ACCESS105, ARCH57, NONCOERCION33; distinct next426/112/106/58/34.

- R262 A: core426, PEACE112, ACCESS106, ARCH58, NONCOERCION34; distinct next427/113/107/59/35.

- R263 A: core427, PEACE113, ACCESS107, ARCH59, NONCOERCION35; distinct next428/114/108/60/36.

- R264 A: core428, PEACE114, ACCESS108, ARCH60, NONCOERCION36; distinct next429/115/109/61/37.

- R265 A: core429, PEACE115, ACCESS109, ARCH61, NONCOERCION37; distinct next430/116/110/62/38.

- R266 A: core430, PEACE116, ACCESS110, ARCH62, NONCOERCION38; distinct next431/117/111/63/39.

- R267 A: core431, PEACE117, ACCESS111, ARCH63, NONCOERCION39; distinct next432/118/112/64/40.

- R268 A: core432, PEACE118, ACCESS112, ARCH64, NONCOERCION40; distinct next433/119/113/65/41.

- R269 A: core433, PEACE119, ACCESS113, ARCH65, NONCOERCION41; distinct next434/120/114/66/42.

- R270 A: core434, PEACE120, ACCESS114, ARCH66, NONCOERCION42; distinct next435/121/115/67/43.

- R271 A: core435, PEACE121, ACCESS115, ARCH67, NONCOERCION43; distinct next436/122/116/68/44.

- R272 A: core436, PEACE122, ACCESS116, ARCH68, NONCOERCION44; distinct next437/123/117/69/45.

- R273 A: core437, PEACE123, ACCESS117, ARCH69, NONCOERCION45; distinct next438/124/118/70/46.

- R274 A: core438, PEACE124, ACCESS118, ARCH70, NONCOERCION46; distinct next439/125/119/71/47.

- R275 A: core439, PEACE125, ACCESS119, ARCH71, NONCOERCION47; distinct next440/126/120/72/48.

- R276 A: core440, PEACE126, ACCESS120, ARCH72, NONCOERCION48; distinct next441/127/121/73/49.

- R277 A: core441, PEACE127, ACCESS121, ARCH73, NONCOERCION49; distinct next442/128/122/74/50.

- R278 A: core442, PEACE128, ACCESS122, ARCH74, NONCOERCION50; distinct next443/129/123/75/51.

- R279 A: core443, PEACE129, ACCESS123, ARCH75, NONCOERCION51; distinct next444/130/124/76/52.

- R280 A: core444, PEACE130, ACCESS124, ARCH76, NONCOERCION52; distinct next445/131/125/77/53.

- R281 A: core445, PEACE131, ACCESS125, ARCH77, NONCOERCION53; distinct next446/132/126/78/54.

- R282 A: core446, PEACE132, ACCESS126, ARCH78, NONCOERCION54; distinct next447/133/127/79/55.

- R283 A: core447, PEACE133, ACCESS127, ARCH79, NONCOERCION55; next448/134/128/80/56.

- R284 A: core448, PEACE134, ACCESS128, ARCH80, NONCOERCION56; next449/135/129/81/57.

- R285 A: core449, PEACE135, ACCESS129, ARCH81, NONCOERCION57; next450/136/130/82/58.

- R286 A: core450, PEACE136, ACCESS130, ARCH82, NONCOERCION58; next451/137/131/83/59.

- R287 A: core451, PEACE137, ACCESS131, ARCH83, NONCOERCION59; next452/138/132/84/60.

- R288 A: core452, PEACE138, ACCESS132, ARCH84, NONCOERCION60; next453/139/133/85/61.

- R289 A: core453, PEACE139, ACCESS133, ARCH85, NONCOERCION61; next454/140/134/86/62.

- R290 A: core454, PEACE140, ACCESS134, ARCH86, NONCOERCION62; next455/141/135/87/63.

- R291 A: core455, PEACE141, ACCESS135, ARCH87, NONCOERCION63; next456/142/136/88/64.

- R292 A: core456, PEACE142, ACCESS136, ARCH88, NONCOERCION64; next457/143/137/89/65.

- R293 A: core457, PEACE143, ACCESS137, ARCH89, NONCOERCION65; next458/144/138/90/66.

- R294 A: core458, PEACE144, ACCESS138, ARCH90, NONCOERCION66; next459/145/139/91/67.

- R295 A: core459, PEACE145, ACCESS139, ARCH91, NONCOERCION67; next460/146/140/92/68.

- R296 A: core460, PEACE146, ACCESS140, ARCH92, NONCOERCION68; next461/147/141/93/69.

- R297 A: core461, PEACE147, ACCESS141, ARCH93, NONCOERCION69; next462/148/142/94/70.

- R298 A: core462, PEACE148, ACCESS142, ARCH94, NONCOERCION70; next463/149/143/95/71.

- R299 A: core463, PEACE149, ACCESS143, ARCH95, NONCOERCION71; next464/150/144/96/72.

- R300 A: core464, PEACE150, ACCESS144, ARCH96, NONCOERCION72; next465/151/145/97/73.

- R301 A: core465, PEACE151, ACCESS145, ARCH97, NONCOERCION73; next466/152/146/98/74.

- R302 A: core466, PEACE152, ACCESS146, ARCH98, NONCOERCION74; next467/153/147/99/75.

- R303 A: core467, PEACE153, ACCESS147, ARCH99, NONCOERCION75; next468/154/148/100/76.

- R304 A: core468, PEACE154, ACCESS148, ARCH100, NONCOERCION76; next469/155/149/101/77.

- R305 A: core469, PEACE155, ACCESS149, ARCH101, NONCOERCION77; next470/156/150/102/78.

- R306 A: core470, PEACE156, ACCESS150, ARCH102, NONCOERCION78; next471/157/151/103/79.

- R307 A: core471, PEACE157, ACCESS151, ARCH103, NONCOERCION79; next472/158/152/104/80.

- R308 A: core472, PEACE158, ACCESS152, ARCH104, NONCOERCION80; next473/159/153/105/81.

- R309 A: core473, PEACE159, ACCESS153, ARCH105, NONCOERCION81; next474/160/154/106/82.

- R310 A: core474, PEACE160, ACCESS154, ARCH106, NONCOERCION82; next475/161/155/107/83.

- R311 A: core475, PEACE161, ACCESS155, ARCH107, NONCOERCION83; next476/162/156/108/84.

- R312 A: core476, PEACE162, ACCESS156, ARCH108, NONCOERCION84; next477/163/157/109/85.

- R313 A: core477, PEACE163, ACCESS157, ARCH109, NONCOERCION85; next478/164/158/110/86.

- R314 A: core478, PEACE164, ACCESS158, ARCH110, NONCOERCION86; next479/165/159/111/87.

- R315 A: core479, PEACE165, ACCESS159, ARCH111, NONCOERCION87; next480/166/160/112/88.

- R316 A: core480, PEACE166, ACCESS160, ARCH112, NONCOERCION88; next481/167/161/113/89.

- R317 A: core481, PEACE167, ACCESS161, ARCH113, NONCOERCION89; next482/168/162/114/90.

- R318 A: core482, PEACE168, ACCESS162, ARCH114, NONCOERCION90; next483/169/163/115/91.

- R319 A: core483, PEACE169, ACCESS163, ARCH115, NONCOERCION91; next484/170/164/116/92.

- R320 A: core484, PEACE170, ACCESS164, ARCH116, NONCOERCION92; next485/171/165/117/93.

- R321 A: core485, PEACE171, ACCESS165, ARCH117, NONCOERCION93; next486/172/166/118/94.

- R322 A: core486, PEACE172, ACCESS166, ARCH118, NONCOERCION94; next487/173/167/119/95.

- R323 A: core487, PEACE173, ACCESS167, ARCH119, NONCOERCION95; next488/174/168/120/96.

- R324 A: core488, PEACE174, ACCESS168, ARCH120, NONCOERCION96; next489/175/169/121/97.

- R325 A: core489, PEACE175, ACCESS169, ARCH121, NONCOERCION97; next490/176/170/122/98.

- R326 A: core490, PEACE176, ACCESS170, ARCH122, NONCOERCION98; next491/177/171/123/99.

- R327 A: core491, PEACE177, ACCESS171, ARCH123, NONCOERCION99; next492/178/172/124/100.

- R328 A: core492, PEACE178, ACCESS172, ARCH124, NONCOERCION100; next493/179/173/125/101.

- R329 A: core493, PEACE179, ACCESS173, ARCH125, NONCOERCION101; next494/180/174/126/102.

- R330 A: core494, PEACE180, ACCESS174, ARCH126, NONCOERCION102; next495/181/175/127/103.

- R331 A: core495, PEACE181, ACCESS175, ARCH127, NONCOERCION103; next496/182/176/128/104.

- R332 A: core496, PEACE182, ACCESS176, ARCH128, NONCOERCION104; next497/183/177/129/105.

- R333 A: core497, PEACE183, ACCESS177, ARCH129, NONCOERCION105; next498/184/178/130/106.

- R334 A: core498, PEACE184, ACCESS178, ARCH130, NONCOERCION106; next499/185/179/131/107.

- R335 A: core499, PEACE185, ACCESS179, ARCH131, NONCOERCION107; next500/186/180/132/108.

- R336 A: core500, PEACE186, ACCESS180, ARCH132, NONCOERCION108; next501/187/181/133/109.

- R337 A: core501, PEACE187, ACCESS181, ARCH133, NONCOERCION109; next502/188/182/134/110.

- R338 A: core502, PEACE188, ACCESS182, ARCH134, NONCOERCION110; next503/189/183/135/111.

- R339 A: core503, PEACE189, ACCESS183, ARCH135, NONCOERCION111; next504/190/184/136/112.

- R340 A: core504, PEACE190, ACCESS184, ARCH136, NONCOERCION112; next505/191/185/137/113.

- R341 A: core505, PEACE191, ACCESS185, ARCH137, NONCOERCION113; next506/192/186/138/114.

- R342 A: core506, PEACE192, ACCESS186, ARCH138, NONCOERCION114; next507/193/187/139/115.

- R343 A: core507, PEACE193, ACCESS187, ARCH139, NONCOERCION115; next508/194/188/140/116.

- R344 A: core508, PEACE194, ACCESS188, ARCH140, NONCOERCION116; next509/195/189/141/117.

- R345 A: core509, PEACE195, ACCESS189, ARCH141, NONCOERCION117; next510/196/190/142/118.

- R346 A: core510, PEACE196, ACCESS190, ARCH142, NONCOERCION118; next511/197/191/143/119.

- R347 A: core511, PEACE197, ACCESS191, ARCH143, NONCOERCION119; next512/198/192/144/120.

- R348 A: core512, PEACE198, ACCESS192, ARCH144, NONCOERCION120; next513/199/193/145/121.

- R349 A: core513, PEACE199, ACCESS193, ARCH145, NONCOERCION121; next514/200/194/146/122.

- R350 A: core514, PEACE200, ACCESS194, ARCH146, NONCOERCION122; next515/201/195/147/123.

- R351 A: core515, PEACE201, ACCESS195, ARCH147, NONCOERCION123; next516/202/196/148/124.

- R352 A: core516, PEACE202, ACCESS196, ARCH148, NONCOERCION124; next517/203/197/149/125.

- R353 A: core517, PEACE203, ACCESS197, ARCH149, NONCOERCION125; next518/204/198/150/126.

- R354 A: core518, PEACE204, ACCESS198, ARCH150, NONCOERCION126; next519/205/199/151/127.

- R355 A: core519, PEACE205, ACCESS199, ARCH151, NONCOERCION127; next520/206/200/152/128.

- R356 A: core520, PEACE206, ACCESS200, ARCH152, NONCOERCION128; next521/207/201/153/129.

- R357 A: core521, PEACE207, ACCESS201, ARCH153, NONCOERCION129; next522/208/202/154/130.

- R358 A: core522, PEACE208, ACCESS202, ARCH154, NONCOERCION130; next523/209/203/155/131.

- R359 A: core523, PEACE209, ACCESS203, ARCH155, NONCOERCION131; next524/210/204/156/132.

- R360 A: core524, PEACE210, ACCESS204, ARCH156, NONCOERCION132; next525/211/205/157/133.

- R361 A: core525, PEACE211, ACCESS205, ARCH157, NONCOERCION133; next526/212/206/158/134.

- R362 A: core526, PEACE212, ACCESS206, ARCH158, NONCOERCION134; next527/213/207/159/135.

- R363 A: core527, PEACE213, ACCESS207, ARCH159, NONCOERCION135; next528/214/208/160/136.

- R364 A: core528, PEACE214, ACCESS208, ARCH160, NONCOERCION136; next529/215/209/161/137.

- R365 A: core529, PEACE215, ACCESS209, ARCH161, NONCOERCION137; next530/216/210/162/138.

- R366 A: core530, PEACE216, ACCESS210, ARCH162, NONCOERCION138; next531/217/211/163/139.

- R367 A: core531, PEACE217, ACCESS211, ARCH163, NONCOERCION139; next532/218/212/164/140.

- R368 A: core532, PEACE218, ACCESS212, ARCH164, NONCOERCION140; next533/219/213/165/141.
