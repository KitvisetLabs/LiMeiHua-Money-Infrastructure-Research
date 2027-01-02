# Research Roadmap

This is a staged research plan, not a claim that the systems are already implemented.

## Stage 0 — Inventory and evidence
- Inventory related LiMeiHua and Forex repositories, source code, dependencies, branches, and licenses.
- Separate README claims from code evidence, tests, independent reproduction, and operational validation.
- Map system boundaries, dependencies, interfaces, and shared domain concepts.

## Stage 1 — Shared foundations
- Define models for assets, accounts, wallets, payments, orders, trades, and settlement.
- Specify API conventions, events, idempotency, audit logs, and reconciliation.
- Create threat models, secrets-handling guidance, key recovery, and incident-response plans.
- Define data provenance, licensing, privacy, retention, and quality rules.

## Stage 2 — Financial infrastructure
- Wallets, signing, custody/non-custody, backup, and recovery.
- Payment gateways, invoices, settlement, and reconciliation.
- Bitcoin, Taproot, Taproot Assets, Lightning nodes, channels, routing, and liquidity.
- Exchanges, bridges, atomic swaps, interoperability, and asset distribution.

## Stage 3 — Multi-asset market connectivity
- Forex broker and cryptocurrency exchange adapters.
- Equities, bonds, funds, commodities, precious metals, futures, options, and derivatives.
- Normalize symbols, contract specifications, precision, calendars, market data, and order semantics.
- Record provider permissions, rate limits, and data licensing.

## Stage 4 — Quantitative trading
- Versioned historical data and data-quality checks.
- Backtesting with fees, spread, slippage, latency, funding, liquidity, and partial fills.
- Simulation and paper trading.
- Out-of-sample and walk-forward validation; controls for look-ahead, survivorship, leakage, and overfitting.
- Portfolio construction, exposure, leverage, drawdown, and risk controls.
- Order lifecycle, reconciliation, and emergency stop design.

## Stage 5 — AI and multi-agent research
- Agents for literature review, coding, testing, and research reporting.
- Evaluate AI strategies against non-AI baselines.
- Permission boundaries and human approval for consequential actions.
- Track model versions, drift, reproducibility, and audit trails.

## Stage 6 — Integration and validation
- Integrate only after interface and security review.
- Run end-to-end tests in sandbox/testnet/paper environments.
- Seek independent reproduction of key findings.
- Document monitoring, incident response, backup, recovery, and upgrades.
- Any live-funds pilot needs separate explicit authorization, suitable risk controls, and legal review where applicable.

## Cross-cutting lanes
Architecture | Security | Protocols | Payments | Markets | Quantitative research | AI systems | Governance.


## Financial research program and trend horizons

The detailed concept-based program is maintained in [research/financial-concepts/](research/financial-concepts/README.md). Its near-term emphasis is verifiable payment/settlement, custody and ledger integrity, Taproot Assets lifecycle, Lightning liquidity, and remediation of unsafe demo assumptions. The medium-term emphasis is interoperable exchange/bridge/swap research, multi-asset connectivity, host-to-host marketplaces, privacy-preserving identity, and bounded AI assistance. Long-term topics remain exploratory and require evidence before adoption. See [research directions and trends](research/financial-concepts/RESEARCH_DIRECTIONS_AND_TRENDS.md) and [prioritization rubric](research/financial-concepts/RESEARCH_DIRECTIONS_AND_TRENDS.md#prioritization-rubric).


## Controlling completion plan

This roadmap is subordinate to [MASTER_COMPLETION_PLAN.md](MASTER_COMPLETION_PLAN.md), which defines workstreams W0-W13, P0-P5 priorities, completion criteria, and alpha/beta/production release gates. See [COMPLETION_STATUS.md](COMPLETION_STATUS.md) for the current evidence-backed status. The immediate engineering priority is P0 financial correctness and one end-to-end Lightning payment vertical slice; bridge, atomic swap, and live trading remain gated behind protocol/security review.

## Current continuation priority — owner-source alignment (2026-12-29)
Start from [LMH-SCOPE-R01](research/financial-concepts/OWNER_INTENT_AND_HANDOFF_2026-12-29.md) and its next task LMH-CORE-R02: requirement→code→test matrix for original nine deliverables. Keep P0 ledger/security correctness and P1 controlled Lightning payment on their existing gate order. In parallel research synthetic UBI eligibility/unique claims, multilingual usability, and portable interoperable components; do not deploy or infer successful distribution from a simulation.

- LMH-PEACE-R01: [global peace-supportive finance research sublane](research/peace-finance/README.md); separate original A task and roadmap, synthetic scenario comparison only; no peace causality or funds.

- LMH-PEACE-R02: [adverse gates and weighted sensitivity](research/peace-finance/R02_ADVERSE_WEIGHT_GATES_2026-12-31.md) — separate A sublane, synthetic evidence only.

- LMH-PEACE-R03: [draft consent / independent rights review](research/peace-finance/R03_CONSENT_RIGHTS_REVIEW_PROTOCOL_2026-12-31.md) — separate A sublane, no actual human study.

- LMH-PEACE-R04: [tabletop appeals and missingness](research/peace-finance/R04_TABLETOP_APPEALS_MISSINGNESS_2026-12-31.md) — separate original A sublane.

- LMH-PEACE-R05: [conflicting records and aggregate privacy](research/peace-finance/R05_CONFLICTING_RECORDS_PRIVACY_AGGREGATES_2026-12-31.md) — separate A sublane.

- LMH-PEACE-R06: [review receipt and differencing scope](research/peace-finance/R06_REVIEW_RECEIPT_DIFFERENCING_SCOPE_2026-12-31.md) — separate A sublane, no actual release.

- LMH-PEACE-R07: [multi-release lineage](research/peace-finance/R07_MULTI_RELEASE_LINEAGE_2026-12-31.md) — separate A sublane, no actual release.

- LMH-PEACE-ACCESS-R01: [recipient availability and required cost](research/peace-finance/access/README.md); distinct A peace sublane; R07 and R321 unchanged.

- LMH-PEACE-R08: [peer completeness scope](research/peace-finance/R08_LINEAGE_PEER_COMPLETENESS_SCOPE_2026-12-31.md) — separate A lineage sublane.

- LMH-PEACE-ACCESS-R02: [cashout and missing denominators](research/peace-finance/access/R02_CASHOUT_MISSING_DENOMINATORS_2026-12-31.md); original A access lane, R08/R322 unaffected.

- LMH-PEACE-R09: [release request and evidence pins](research/peace-finance/R09_RELEASE_REQUEST_EVIDENCE_ROLE_PINS_2026-12-31.md) — separate A lineage sublane.

- LMH-PEACE-ACCESS-R03: [deadline and necessary cashout](research/peace-finance/access/R03_DEADLINE_NECESSARY_CASHOUT_SCOPE_2026-12-31.md); separate A access sublane.

- LMH-PEACE-R10: [review freshness](research/peace-finance/R10_REVIEW_FRESHNESS_SCOPE_2026-12-31.md) — separate A lineage sublane.

- LMH-PEACE-ACCESS-R04: [stage receipt denominator](research/peace-finance/access/R04_MULTISTAGE_RECEIPT_DENOMINATOR_2026-12-31.md); original A separate access scope.

- LMH-PEACE-R11: [changed evidence freshness](research/peace-finance/R11_CHANGED_EVIDENCE_FRESHNESS_2026-12-31.md) — separate A lineage sublane.

- LMH-PEACE-ACCESS-R05: [integrated cashout/fee/rights](research/peace-finance/access/R05_CASHOUT_STAGE_FEE_RIGHTS_2026-12-31.md); separate A access scope.

- LMH-PEACE-R12: [peer evidence vector](research/peace-finance/R12_PEER_EVIDENCE_REVISION_VECTOR_2026-12-31.md) — separate A lineage.

- LMH-PEACE-ACCESS-R06: [cost-known/rights-held bounds](research/peace-finance/access/R06_COST_KNOWN_RIGHTS_HELD_BOUNDS_2026-12-31.md); separate A access scope.

- LMH-PEACE-R13: [stale vector role pins](research/peace-finance/R13_STALE_VECTOR_REQUESTER_REVIEWER_PINS_2026-12-31.md) — separate A lineage.

- LMH-PEACE-ACCESS-R07: [hypothetical unknown cost intervals](research/peace-finance/access/R07_HYPOTHETICAL_UNKNOWN_COST_INTERVALS_2026-12-31.md); separate A access scope.

- LMH-PEACE-R14: [pre/post request vector](research/peace-finance/R14_PRE_POST_REQUEST_VECTOR_2026-12-31.md) — independent A lineage lane.

- LMH-PEACE-ACCESS-R08: [unbounded cost / denominator](research/peace-finance/access/R08_UNBOUNDED_COST_COMPARABLE_DENOMINATOR_2026-12-31.md); separate A access scope.

- LMH-PEACE-R15: [partial vector / change notice](research/peace-finance/R15_PARTIAL_VECTOR_CHANGE_NOTICE_2026-12-31.md) — separate A lineage.

- LMH-PEACE-ACCESS-R09: [comparable interval uncertainty](research/peace-finance/access/R09_COMPARABLE_SCOPE_INTERVAL_UNCERTAINTY_2026-12-31.md); separate A access scope.

- LMH-PEACE-R16: [canonical notice desk scope](research/peace-finance/R16_CANONICAL_NOTICE_DESK_SCOPE_2026-12-31.md) — independent A lineage, no send.

- LMH-PEACE-ACCESS-R10: [group mix interval sensitivity](research/peace-finance/access/R10_WIDENING_INTERVAL_GROUP_MIX_2026-12-31.md); separate A access scope.

- LMH-PEACE-R17: [notice provenance](research/peace-finance/R17_NOTICE_PROVENANCE_VECTOR_CHANGE_2026-12-31.md) — independent A lineage, no actual communications.

- LMH-PEACE-ACCESS-R11: [group mix denominator scope](research/peace-finance/access/R11_GROUP_MIX_COMPARABILITY_2026-12-31.md); separate A access scope.

- [R332 declaration artifact](research/financial-concepts/CORE_R332_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_2026-12-31.md) original retrieval; [PEACE-R18](research/peace-finance/R18_NOTICE_DESK_REVIEW_REFERENCE_2026-12-31.md) independent local review reference; [ACCESS-R12](research/peace-finance/access/R12_COMMON_TARGET_STANDARDIZATION_2026-12-31.md) common target mix. Three distinct A sublanes, no actual funds, approval, access or peace.

- [R333 artifact metadata](research/financial-concepts/CORE_R333_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_METADATA_2026-12-31.md) original retrieval; [PEACE-R19](research/peace-finance/R19_REVIEW_REVISION_HISTORY_2026-12-31.md) revision history; [ACCESS-R13](research/peace-finance/access/R13_TARGET_SENSITIVITY_ABSENT_STRATUM_2026-12-31.md) target sensitivity. Three distinct synthetic A tasks.

- [R334 metadata declaration](research/financial-concepts/CORE_R334_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_DECLARATION_ARTIFACT_METADATA_DECLARATION_2026-12-31.md) original retrieval; [PEACE-R20](research/peace-finance/R20_HISTORY_CHECKPOINT_2026-12-31.md) checkpoint; [ACCESS-R14](research/peace-finance/access/R14_UNOBSERVED_STRATUM_TARGET_BOUNDS_2026-12-31.md) partial bounds. Three separate synthetic A tasks.

- [R335 declaration file](research/financial-concepts/CORE_R335_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_DECLARATION_FILE_2026-12-31.md) original retrieval; [PEACE-R21](research/peace-finance/R21_EXPECTED_PREFIX_2026-12-31.md) prefix; [ACCESS-R15](research/peace-finance/access/R15_COMMON_SUPPORT_PARTIAL_TARGET_2026-12-31.md) partial target. Three distinct synthetic A tasks.

- [R336 declaration file metadata](research/financial-concepts/CORE_R336_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_DECLARATION_FILE_METADATA_2026-12-31.md) original retrieval; [PEACE-R22](research/peace-finance/R22_PREFIX_REVISION_CHANGES_2026-12-31.md) prefix changes; [ACCESS-R16](research/peace-finance/access/R16_SELECTED_TARGET_COVERAGE_UNCERTAINTY_2026-12-31.md) uncertain coverage. Three distinct synthetic A tasks.

- [R337 snapshot declaration](research/financial-concepts/CORE_R337_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_ROLE_INVENTORY_ARTIFACT_METADATA_FILE_SNAPSHOT_DECLARATION_2026-12-31.md) original retrieval; [PEACE-R23](research/peace-finance/R23_REVISION_LABEL_IMMUTABLE_EXPECTATION_2026-12-31.md) expected label; [ACCESS-R17](research/peace-finance/access/R17_UNKNOWN_COVERAGE_COMPARABILITY_2026-12-31.md) scope comparability. Three distinct synthetic A tasks.

- [R338 snapshot declaration artifact](research/financial-concepts/CORE_R338_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_INVENTORY_SNAPSHOT_DECLARATION_ARTIFACT_2026-12-31.md) retrieval; [PEACE-R24](research/peace-finance/R24_REVISION_LABEL_CONFLICT_2026-12-31.md) label conflict; [ACCESS-R18](research/peace-finance/access/R18_SHARED_TARGET_COVERAGE_LOWER_BOUND_2026-12-31.md) shared coverage bounds. Distinct synthetic A tasks.

- [R339 artifact metadata](research/financial-concepts/CORE_R339_WALLET_GTE_RECEIPT_POLICY_REVIEW_OCCURRENCE_SCOPE_INVENTORY_SNAPSHOT_DECLARATION_ARTIFACT_METADATA_2026-12-31.md) retrieval; [PEACE-R25](research/peace-finance/R25_CONFLICT_LABEL_SET_INDEPENDENT_SCOPE_2026-12-31.md) label set and distinct UN/IDA architecture direction; [ACCESS-R19](research/peace-finance/access/R19_OVERLAP_KNOWN_EXCLUSION_BOUNDS_2026-12-31.md) common exclusion bounds. Distinct A tasks.

- [R340 metadata declaration](research/financial-concepts/CORE_R340_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_2026-12-31.md) retrieval; [PEACE-R26](research/peace-finance/R26_LABEL_SCOPE_AND_CATEGORY_NEEDS_2026-12-31.md) declared scope and separate civilian-needs architecture toy; [ACCESS-R20](research/peace-finance/access/R20_ASYMMETRIC_EXCLUSION_OVERLAP_2026-12-31.md) asymmetric exclusion. Distinct A tasks.

- [R341 metadata declaration file](research/financial-concepts/CORE_R341_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_FILE_2026-12-31.md) retrieval; [PEACE-R27](research/peace-finance/R27_SCOPE_DECLARATION_AND_NEEDS_SENSITIVITY_2026-12-31.md) separate scope and needs sensitivity; [ACCESS-R21](research/peace-finance/access/R21_ASYMMETRIC_EXCLUSION_RELATION_REPORTING_2026-12-31.md) exclusion relation. Distinct A tasks.

- [R342 declaration file metadata](research/financial-concepts/CORE_R342_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_METADATA_DECLARATION_FILE_METADATA_2026-12-31.md) retrieval; [PEACE-R28](research/peace-finance/R28_REVIEW_SCOPE_RESERVE_ACTIVATION_DESK_2026-12-31.md) scoped review and reserve desk; [ACCESS-R22](research/peace-finance/access/R22_EXCLUSION_RELATION_UNCERTAINTY_2026-12-31.md) relation uncertainty. Distinct A tasks.

- [R343 file metadata declaration](research/financial-concepts/CORE_R343_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_INVENTORY_SNAPSHOT_ARTIFACT_FILE_METADATA_DECLARATION_2026-12-31.md) retrieval; [PEACE-R29](research/peace-finance/R29_REVIEW_SCOPE_RESERVE_UNCERTAINTY_2026-12-31.md) scope and bounded reserve desk; [ACCESS-R23](research/peace-finance/access/R23_EVIDENCE_SCOPE_INTERVAL_REFINEMENT_2026-12-31.md) evidence refinement. Distinct A tasks.

- [R344 bounded metadata artifact](research/financial-concepts/CORE_R344_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_DECLARATION_ARTIFACT_2026-12-31.md) retrieval; [PEACE-R30](research/peace-finance/R30_RESERVE_CEILING_INDEPENDENT_EVIDENCE_2026-12-31.md) reserve ceiling and independent evidence desk; [ACCESS-R24](research/peace-finance/access/R24_CONFLICTING_RELATION_EVIDENCE_2026-12-31.md) conflicting constraints. Distinct A tasks.

- [R345 metadata snapshot](research/financial-concepts/CORE_R345_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_DECLARATION_ARTIFACT_METADATA_2026-12-31.md) retrieval; [PEACE-R31](research/peace-finance/R31_RECONCILED_RESERVE_EVIDENCE_LOCAL_REVIEW_2026-12-31.md) reconciled reserve desk; [ACCESS-R25](research/peace-finance/access/R25_EVIDENCE_ROLE_INDEPENDENCE_CONFLICT_2026-12-31.md) evidence role scope. Distinct A tasks.

- [R346 snapshot declaration](research/financial-concepts/CORE_R346_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_ARTIFACT_SNAPSHOT_DECLARATION_2026-12-31.md) retrieval; [PEACE-R32](research/peace-finance/R32_LOCAL_REVIEW_REQUEST_CATEGORY_RESERVE_BOUNDS_2026-12-31.md) local review request scope; [ACCESS-R26](research/peace-finance/access/R26_ROLE_PROVENANCE_MISSING_EVIDENCE_2026-12-31.md) role provenance. Distinct A tasks.

- [R347 bounded snapshot declaration](research/financial-concepts/CORE_R347_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_SNAPSHOT_DECLARATION_ARTIFACT_2026-12-31.md) retrieval; [PEACE-R33](research/peace-finance/R33_LOCAL_REVIEW_VERSION_PROTECTED_CATEGORY_2026-12-31.md) protected category/version; [ACCESS-R27](research/peace-finance/access/R27_STALE_ROLE_PROVENANCE_REVISION_2026-12-31.md) stale role revisions. Distinct A tasks.

- [R348 artifact metadata](research/financial-concepts/CORE_R348_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_METADATA_SNAPSHOT_DECLARATION_ARTIFACT_METADATA_2026-12-31.md) retrieval; [PEACE-R34](research/peace-finance/R34_CATEGORY_RESERVE_REVISION_CONFLICT_2026-12-31.md) category revision conflict; [ACCESS-R28](research/peace-finance/access/R28_ROLE_REVISION_DIGEST_2026-12-31.md) role digest. Distinct A tasks.

- [R349 current metadata declaration](research/financial-concepts/CORE_R349_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_2026-12-31.md) retrieval; [PEACE-R35](research/peace-finance/R35_INDEPENDENT_CONFLICT_RESOLUTION_DESK_2026-12-31.md) unresolved conflict desk; [ACCESS-R29](research/peace-finance/access/R29_EXPECTED_REVISION_DIGEST_SCOPE_2026-12-31.md) separate expected revision. Distinct A tasks.

- [R350 bounded current metadata file](research/financial-concepts/CORE_R350_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_FILE_2026-12-31.md) retrieval; [PEACE-R36](research/peace-finance/R36_CONFLICT_REVIEW_EVIDENCE_MUTATION_2026-12-31.md) conflict evidence mutation; [ACCESS-R30](research/peace-finance/access/R30_EXPECTED_REVISION_DECLARATION_SOURCE_STALE_2026-12-31.md) independent revision declaration. Distinct A tasks.

- [R351 current metadata file snapshot](research/financial-concepts/CORE_R351_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_METADATA_DECLARATION_FILE_META_2026-12-31.md) retrieval; [PEACE-R37](research/peace-finance/R37_CONFLICT_REVIEW_EVIDENCE_FRESHNESS_2026-12-31.md) freshness; [ACCESS-R31](research/peace-finance/access/R31_DECLARATION_ROLE_CANDIDATE_DIGEST_2026-12-31.md) candidate digest link. Distinct A tasks.

- [R352 metadata declaration](research/financial-concepts/CORE_R352_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_SNAPSHOT_FILE_META_DECLARATION_2026-12-31.md) retrieval; [PEACE-R38](research/peace-finance/R38_CONFLICT_FRESHNESS_DECLARATION_2026-12-31.md) freshness declaration; [ACCESS-R32](research/peace-finance/access/R32_CANDIDATE_RECORD_REVISION_CROSSCHECK_2026-12-31.md) revision crosscheck. Distinct A tasks.

- [R353 bounded metadata declaration artifact](research/financial-concepts/CORE_R353_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_META_DECLARATION_ARTIFACT_2026-12-31.md) retrieval; [PEACE-R39](research/peace-finance/R39_CURRENT_CONFLICT_DECLARATION_ROLE_STALE_2026-12-31.md) current conflict declaration; [ACCESS-R33](research/peace-finance/access/R33_CANDIDATE_SNAPSHOT_REVISION_DECLARATION_2026-12-31.md) candidate snapshot. Distinct A tasks.

- [R354 artifact metadata observation](research/financial-concepts/CORE_R354_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_FILE_META_DECL_ARTIFACT_OBSERVATION_2026-12-31.md) retrieval; [PEACE-R40](research/peace-finance/R40_CURRENT_CONFLICT_REQUEST_RECEIPT_SCOPE_2026-12-31.md) request receipt; [ACCESS-R34](research/peace-finance/access/R34_CANDIDATE_SNAPSHOT_VERSION_STALE_2026-12-31.md) stale snapshot version. Distinct A tasks.

- [R355 observation declaration](research/financial-concepts/CORE_R355_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_ARTIFACT_OBSERVATION_DECLARATION_2026-12-31.md) retrieval; [PEACE-R41](research/peace-finance/R41_REQUEST_RECEIPT_CURRENT_REVISION_SOURCE_2026-12-31.md) receipt revision; [ACCESS-R35](research/peace-finance/access/R35_CANDIDATE_SNAPSHOT_RECEIPT_SCOPE_2026-12-31.md) snapshot receipt. Distinct A tasks.

- [R356 bounded observation file](research/financial-concepts/CORE_R356_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_ARTIFACT_OBSERVATION_DECLARATION_FILE_2026-12-31.md) retrieval; [PEACE-R42](research/peace-finance/R42_RECEIPT_REVISION_EVIDENCE_SCOPE_2026-12-31.md) receipt evidence; [ACCESS-R36](research/peace-finance/access/R36_SNAPSHOT_RECEIPT_REVISION_STALE_2026-12-31.md) receipt revision. Distinct A tasks.

- [R357 declaration file metadata](research/financial-concepts/CORE_R357_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_OBSERVATION_DECLARATION_FILE_METADATA_2026-12-31.md) retrieval; [PEACE-R43](research/peace-finance/R43_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md) independent receipt evidence declaration; [ACCESS-R37](research/peace-finance/access/R37_SNAPSHOT_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md) evidence declaration. Distinct A tasks.

- [R358 observation file metadata declaration](research/financial-concepts/CORE_R358_WALLET_GTE_RECEIPT_POLICY_REVIEW_SCOPE_OBSERVATION_FILE_META_DECLARATION_2026-12-31.md) retrieval; [PEACE-R44](research/peace-finance/R44_INDEPENDENT_EVIDENCE_RECORD_REVISION_2026-12-31.md) independent evidence revision; [ACCESS-R38](research/peace-finance/access/R38_RECEIPT_DECLARATION_REVISION_STALE_2026-12-31.md) receipt declaration revision. Distinct A tasks.

- [Original R359](research/financial-concepts/CORE_R359_WALLET_GTE_OBSERVATION_META_DECLARATION_FILE_2026-12-31.md); [PEACE-R45](research/peace-finance/R45_INDEPENDENT_REVISION_RECEIPT_SCOPE_2026-12-31.md); [ACCESS-R39](research/peace-finance/access/R39_CURRENT_RECEIPT_SCOPE_2026-12-31.md) independent synthetic scopes; all held actual authority.

- [Original R360](research/financial-concepts/CORE_R360_WALLET_GTE_OBSERVATION_META_DECLARATION_STAT_2026-12-31.md); [PEACE-R46](research/peace-finance/R46_CURRENT_REVISION_RECEIPT_DECLARATION_2026-12-31.md); [ACCESS-R40](research/peace-finance/access/R40_RECEIPT_SCOPE_REVISION_FRESHNESS_2026-12-31.md) independent synthetic scopes; no actual authority.

- [Original R361](research/financial-concepts/CORE_R361_WALLET_GTE_OBSERVATION_STAT_DECLARATION_2026-12-31.md); [PEACE-R47](research/peace-finance/R47_CURRENT_DECLARATION_REVISION_FRESHNESS_2026-12-31.md); [ACCESS-R41](research/peace-finance/access/R41_RECEIPT_REVISION_EVIDENCE_SCOPE_2026-12-31.md) distinct synthetic scopes, no actual authority.

- [Original R362](research/financial-concepts/CORE_R362_WALLET_GTE_STAT_DECLARATION_FILE_2026-12-31.md); [PEACE-R48](research/peace-finance/R48_DECLARATION_REVISION_EVIDENCE_RECEIPT_2026-12-31.md); [ACCESS-R42](research/peace-finance/access/R42_INDEPENDENT_EVIDENCE_DECLARATION_2026-12-31.md) independent synthetic scopes.

- [Original R363](research/financial-concepts/CORE_R363_WALLET_GTE_STAT_DECLARATION_FILE_META_2026-12-31.md); [PEACE-R49](research/peace-finance/R49_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md); [ACCESS-R43](research/peace-finance/access/R43_EVIDENCE_DECLARATION_REVISION_2026-12-31.md) separate synthetic scopes.

- [Original R364](research/financial-concepts/CORE_R364_WALLET_GTE_STAT_METADATA_DECLARATION_2026-12-31.md); [PEACE-R50](research/peace-finance/R50_RECEIPT_DECLARATION_REVISION_2026-12-31.md); [ACCESS-R44](research/peace-finance/access/R44_DECLARATION_REVISION_RECEIPT_2026-12-31.md) independent synthetic scopes.

- [Original R365](research/financial-concepts/CORE_R365_WALLET_GTE_STAT_METADATA_DECLARATION_FILE_2026-12-31.md); [PEACE-R51](research/peace-finance/R51_INDEPENDENT_DECLARATION_REVISION_EVIDENCE_2026-12-31.md); [ACCESS-R45](research/peace-finance/access/R45_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2026-12-31.md) independent synthetic scopes.

- [Original R366](research/financial-concepts/CORE_R366_WALLET_GTE_STAT_METADATA_FILE_OBSERVATION_2026-12-31.md); [PEACE-R52](research/peace-finance/R52_INDEPENDENT_REVISION_EVIDENCE_DECLARATION_2026-12-31.md); [ACCESS-R46](research/peace-finance/access/R46_REVISION_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md) independent synthetic scopes.

- [Original R367](research/financial-concepts/CORE_R367_WALLET_GTE_FILE_OBSERVATION_DECLARATION_2026-12-31.md); [PEACE-R53](research/peace-finance/R53_EVIDENCE_DECLARATION_REVISION_2026-12-31.md); [ACCESS-R47](research/peace-finance/access/R47_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2026-12-31.md) independent synthetic scopes.

- [Original R368](research/financial-concepts/CORE_R368_WALLET_GTE_FILE_OBSERVATION_DECLARATION_FILE_2026-12-31.md); [PEACE-R54](research/peace-finance/R54_EVIDENCE_DECLARATION_REVISION_RECEIPT_2026-12-31.md); [ACCESS-R48](research/peace-finance/access/R48_EVIDENCE_DECLARATION_REVISION_RECEIPT_2026-12-31.md) independent synthetic scopes.

- [Original R369](research/financial-concepts/CORE_R369_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md); [PEACE-R55](research/peace-finance/R55_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ACCESS-R49](research/peace-finance/access/R49_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH-R01](research/peace-finance/ARCH_R01_POOLED_FUNDS_DENOMINATORS_2027-01-01.md) independent scopes.

- [Original R370](research/financial-concepts/CORE_R370_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_2027-01-01.md); [PEACE-R56](research/peace-finance/R56_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ACCESS-R50](research/peace-finance/access/R50_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH-R02](research/peace-finance/ARCH_R02_FUNDING_OUTPUT_DENOMINATORS_2027-01-01.md) separate scopes.

- [Original R371](research/financial-concepts/CORE_R371_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_FILE_2027-01-01.md); [PEACE-R57](research/peace-finance/R57_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md); [ACCESS-R51](research/peace-finance/access/R51_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md); [ARCH-R03](research/peace-finance/ARCH_R03_CSO_SURVEY_CONTINUITY_DENOMINATORS_2027-01-01.md) separate scopes.

- [Original R372](research/financial-concepts/CORE_R372_WALLET_GTE_METADATA_DECLARATION_FILE_OBSERVATION_2027-01-01.md); [PEACE-R58](research/peace-finance/R58_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ACCESS-R52](research/peace-finance/access/R52_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH-R04](research/peace-finance/ARCH_R04_EVALUATION_SELECTION_DENOMINATORS_2027-01-01.md) separate scopes.

- [Original R373](research/financial-concepts/CORE_R373_WALLET_GTE_METADATA_FILE_OBSERVATION_DECLARATION_2027-01-01.md); [PEACE-R59](research/peace-finance/R59_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ACCESS-R53](research/peace-finance/access/R53_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH-R05](research/peace-finance/ARCH_R05_GRANT_OUTCOME_COHORT_DENOMINATORS_2027-01-01.md) separate scopes.

- [Original R374](research/financial-concepts/CORE_R374_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md); [PEACE-R60](research/peace-finance/R60_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ACCESS-R54](research/peace-finance/access/R54_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH-R06](research/peace-finance/ARCH_R06_INSTITUTIONAL_CONTINUITY_COHORT_2027-01-01.md) separate scopes.

- [Original R375](research/financial-concepts/CORE_R375_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md); [PEACE-R61](research/peace-finance/R61_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md); [ACCESS-R55](research/peace-finance/access/R55_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ARCH-R07](research/peace-finance/ARCH_R07_INSTITUTIONAL_CAPACITY_VS_SURVIVAL_2027-01-01.md) separate scopes.

- [Original R376](research/financial-concepts/CORE_R376_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_2027-01-01.md); [PEACE-R62](research/peace-finance/R62_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ACCESS-R56](research/peace-finance/access/R56_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH-R08](research/peace-finance/ARCH_R08_2025_CAPACITY_AND_FINANCIAL_DELIVERY_SCOPE_2027-01-01.md) separate scopes.

- [Original R377](research/financial-concepts/CORE_R377_WALLET_GTE_OBSERVATION_FILE_METADATA_DECLARATION_ARTIFACT_2027-01-01.md); [PEACE-R63](research/peace-finance/R63_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ACCESS-R57](research/peace-finance/access/R57_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH-R09](research/peace-finance/ARCH_R09_COUNTRY_INDICATOR_COHORT_RECONCILIATION_2027-01-01.md) separate scopes.

- [Original R378](research/financial-concepts/CORE_R378_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md); [PEACE-R64](research/peace-finance/R64_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ACCESS-R58](research/peace-finance/access/R58_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH-R10](research/peace-finance/ARCH_R10_COUNTRY_RANGE_AND_NOT_APPLICABLE_SCOPE_2027-01-01.md) separate scopes.

- [Original R379](research/financial-concepts/CORE_R379_WALLET_GTE_OBSERVATION_ARTIFACT_METADATA_DECLARATION_2027-01-01.md); [PEACE-R65](research/peace-finance/R65_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ACCESS-R59](research/peace-finance/access/R59_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ARCH-R11](research/peace-finance/ARCH_R11_OBSERVED_DURATION_VS_PROJECTION_2027-01-01.md) separate scopes.

- R380 / PEACE66 / ACCESS60 / ARCH12 independent outputs: [CORE_R380_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md](research/financial-concepts/CORE_R380_WALLET_GTE_OBSERVATION_DECLARATION_FILE_2027-01-01.md); [R66_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/R66_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [R60_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/access/R60_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH_R12_COUNTRY_SCOPE_COHORT_UNCERTAINTY_2027-01-01.md](research/peace-finance/ARCH_R12_COUNTRY_SCOPE_COHORT_UNCERTAINTY_2027-01-01.md). Synthetic controls held; country scope unresolved.

- R381 / PEACE67 / ACCESS61 / ARCH13 independent outputs: [CORE_R381_WALLET_GTE_OBSERVATION_DECLARATION_FILE_META_2027-01-01.md](research/financial-concepts/CORE_R381_WALLET_GTE_OBSERVATION_DECLARATION_FILE_META_2027-01-01.md); [R67_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/R67_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [R61_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/access/R61_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH_R13_COUNTRY_HEADER_OVERLAP_AND_MONTHS_2027-01-01.md](research/peace-finance/ARCH_R13_COUNTRY_HEADER_OVERLAP_AND_MONTHS_2027-01-01.md). Synthetic holds; country header not actual cohort.

- R382 / PEACE68 / ACCESS62 / ARCH14 independent outputs: [CORE_R382_WALLET_GTE_OBSERVATION_FILE_STAT_DECLARATION_2027-01-01.md](research/financial-concepts/CORE_R382_WALLET_GTE_OBSERVATION_FILE_STAT_DECLARATION_2027-01-01.md); [R68_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/R68_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [R62_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/access/R62_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH_R14_MOLDOVA_MATCHED_COHORT_DENOMINATORS_2027-01-01.md](research/peace-finance/ARCH_R14_MOLDOVA_MATCHED_COHORT_DENOMINATORS_2027-01-01.md). Synthetic holds; Moldova cohort scope preserved.

- R383 / PEACE69 / ACCESS63 / ARCH15 independent outputs: [CORE_R383_WALLET_GTE_OBSERVATION_STAT_DECLARATION_FILE_2027-01-01.md](research/financial-concepts/CORE_R383_WALLET_GTE_OBSERVATION_STAT_DECLARATION_FILE_2027-01-01.md); [R69_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/R69_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [R63_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/access/R63_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ARCH_R15_MOLDOVA_REPORTING_HORIZON_AND_MISSINGNESS_2027-01-01.md](research/peace-finance/ARCH_R15_MOLDOVA_REPORTING_HORIZON_AND_MISSINGNESS_2027-01-01.md). Synthetic holds; Moldova annual and cumulative scope separate.

- R384 / PEACE70 / ACCESS64 / ARCH16 independent outputs: [CORE_R384_WALLET_GTE_OBSERVATION_STAT_DECLARATION_METADATA_2027-01-01.md](research/financial-concepts/CORE_R384_WALLET_GTE_OBSERVATION_STAT_DECLARATION_METADATA_2027-01-01.md); [R70_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/R70_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [R64_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/access/R64_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH_R16_IRAQ_JORDAN_DURATION_TYPES_2027-01-01.md](research/peace-finance/ARCH_R16_IRAQ_JORDAN_DURATION_TYPES_2027-01-01.md). Synthetic holds; duration types not pooled.

- R385 / PEACE71 / ACCESS65 / ARCH17 independent outputs: [CORE_R385_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](research/financial-concepts/CORE_R385_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md); [R71_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/R71_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [R65_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/access/R65_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH_R17_NIGERIA_RETENTION_TRAINING_SCOPE_2027-01-01.md](research/peace-finance/ARCH_R17_NIGERIA_RETENTION_TRAINING_SCOPE_2027-01-01.md). Synthetic holds; retention and training scopes separate.

- R386 / PEACE72 / ACCESS66 / ARCH18 independent outputs: [CORE_R386_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](research/financial-concepts/CORE_R386_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md); [R72_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/R72_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [R66_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/access/R66_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH_R18_LEBANON_FORMAL_VS_NARRATIVE_REPORTING_2027-01-01.md](research/peace-finance/ARCH_R18_LEBANON_FORMAL_VS_NARRATIVE_REPORTING_2027-01-01.md). Synthetic holds; formal versus narrative duration distinct.

- R387 / PEACE73 / ACCESS67 / ARCH19 independent outputs: [CORE_R387_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](research/financial-concepts/CORE_R387_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md); [R73_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/R73_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [R67_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/access/R67_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ARCH_R19_SYRIA_APPROVED_VS_IMPLEMENTED_SCOPE_2027-01-01.md](research/peace-finance/ARCH_R19_SYRIA_APPROVED_VS_IMPLEMENTED_SCOPE_2027-01-01.md). Synthetic holds; approval not implementation.

- R388 / PEACE74 / ACCESS68 / ARCH20 independent outputs: [CORE_R388_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](research/financial-concepts/CORE_R388_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md); [R74_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/R74_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [R68_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/access/R68_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH_R20_SYRIA_UNFPA_INDIRECT_MULTIPLIER_SCOPE_2027-01-01.md](research/peace-finance/ARCH_R20_SYRIA_UNFPA_INDIRECT_MULTIPLIER_SCOPE_2027-01-01.md). Synthetic holds; direct and indirect reach distinguished.

- R389 / PEACE75 / ACCESS69 / ARCH21 independent outputs: [CORE_R389_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](research/financial-concepts/CORE_R389_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md); [R75_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/R75_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [R69_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/access/R69_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH_R21_IRAQ_BANGLADESH_INDIRECT_ESTIMATION_2027-01-01.md](research/peace-finance/ARCH_R21_IRAQ_BANGLADESH_INDIRECT_ESTIMATION_2027-01-01.md). Synthetic holds; estimated reach separate.

- R390 / PEACE76 / ACCESS70 / ARCH22 independent outputs: [CORE_R390_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](research/financial-concepts/CORE_R390_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md); [R76_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/R76_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [R70_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/access/R70_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH_R22_WPHF_COUNTING_GUIDANCE_ESTIMATOR_SCOPE_2027-01-01.md](research/peace-finance/ARCH_R22_WPHF_COUNTING_GUIDANCE_ESTIMATOR_SCOPE_2027-01-01.md). Synthetic holds; estimator and overlap separated.

- R391 / PEACE77 / ACCESS71 / ARCH23 independent outputs: [CORE_R391_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](research/financial-concepts/CORE_R391_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md); [R77_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/R77_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [R71_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](research/peace-finance/access/R71_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md); [ARCH_R23_WPHF_GUIDANCE_EDITION_COMPARISON_2027-01-01.md](research/peace-finance/ARCH_R23_WPHF_GUIDANCE_EDITION_COMPARISON_2027-01-01.md). Synthetic holds; guidance edition scopes distinct.

- R392 / PEACE78 / ACCESS72 / ARCH24 independent outputs: [CORE_R392_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md](research/financial-concepts/CORE_R392_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md); [R78_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/R78_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [R72_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](research/peace-finance/access/R72_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md); [ARCH_R24_AGENCY_INDICATOR_VERSION_DENOMINATOR_2027-01-01.md](research/peace-finance/ARCH_R24_AGENCY_INDICATOR_VERSION_DENOMINATOR_2027-01-01.md). Synthetic holds; agency count and survey denominator distinct.

- R393 / PEACE79 / ACCESS73 / ARCH25 / NONCOERCION01 independent outputs: [CORE_R393_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md](research/financial-concepts/CORE_R393_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_STAT_2027-01-01.md); [R79_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/R79_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [R73_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](research/peace-finance/access/R73_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md); [ARCH_R25_BANGLADESH_AGENCY_OBSERVATION_DENOMINATORS_2027-01-01.md](research/peace-finance/ARCH_R25_BANGLADESH_AGENCY_OBSERVATION_DENOMINATORS_2027-01-01.md); [R01_MATCHED_CONSENT_ANTI_REPRISAL_2027-01-01.md](research/peace-finance/noncoercion/R01_MATCHED_CONSENT_ANTI_REPRISAL_2027-01-01.md). Synthetic holds; agency and survey scope distinct.

- R394 / PEACE80 / ACCESS74 / ARCH26 / NONCOERCION02 independent outputs: [CORE_R394_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md](research/financial-concepts/CORE_R394_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md); [R80_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/R80_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [R74_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](research/peace-finance/access/R74_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md); [ARCH_R26_PALESTINE_SURVEY_CONDITIONAL_DENOMINATORS_2027-01-01.md](research/peace-finance/ARCH_R26_PALESTINE_SURVEY_CONDITIONAL_DENOMINATORS_2027-01-01.md); [R02_REVIEWER_CONFLICT_PROTECTED_INTAKE_2027-01-01.md](research/peace-finance/noncoercion/R02_REVIEWER_CONFLICT_PROTECTED_INTAKE_2027-01-01.md). Synthetic holds; survey item scope distinct.

- R395 / PEACE81 / ACCESS75 / ARCH27 / NONCOERCION03 (distinct): [CORE R395](research/financial-concepts/CORE_R395_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R81 INDEPENDENT](research/peace-finance/R81_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R75 INDEPENDENT](research/peace-finance/access/R75_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R03 FALLBACK](research/peace-finance/noncoercion/R03_FALLBACK_CONSENT_SCOPE_2027-01-01.md) · [ARCH R27](research/peace-finance/ARCH_R27_PALESTINE_2025_PAIRED_SURVEY_SCOPE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R396 / PEACE82 / ACCESS76 / ARCH28 / NONCOERCION04 (distinct): [CORE R396](research/financial-concepts/CORE_R396_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R82 INDEPENDENT](research/peace-finance/R82_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R76 INDEPENDENT](research/peace-finance/access/R76_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R28](research/peace-finance/ARCH_R28_JORDAN_SURVEY_AND_TRAINING_DENOMINATORS_2027-01-01.md) · [R04 WITHDRAWAL](research/peace-finance/noncoercion/R04_WITHDRAWAL_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R397 / PEACE83 / ACCESS77 / ARCH29 / NONCOERCION05 (distinct): [CORE R397](research/financial-concepts/CORE_R397_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R83 INDEPENDENT](research/peace-finance/R83_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R77 INDEPENDENT](research/peace-finance/access/R77_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R29](research/peace-finance/ARCH_R29_PALESTINE_2021_TRAINING_TO_INTERNSHIP_2027-01-01.md) · [R05 WITHDRAWAL](research/peace-finance/noncoercion/R05_WITHDRAWAL_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R398 / PEACE84 / ACCESS78 / ARCH30 / NONCOERCION06 (distinct): [CORE R398](research/financial-concepts/CORE_R398_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R84 INDEPENDENT](research/peace-finance/R84_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R78 INDEPENDENT](research/peace-finance/access/R78_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R30](research/peace-finance/ARCH_R30_PALESTINE_2022_JUZOOR_EMPLOYMENT_FOLLOWUP_2027-01-01.md) · [R06 WITHDRAWAL](research/peace-finance/noncoercion/R06_WITHDRAWAL_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R399 / PEACE85 / ACCESS79 / ARCH31 / NONCOERCION07 (distinct): [CORE R399](research/financial-concepts/CORE_R399_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R85 INDEPENDENT](research/peace-finance/R85_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R79 INDEPENDENT](research/peace-finance/access/R79_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R31](research/peace-finance/ARCH_R31_PALESTINE_2022_PALVISION_BUSINESS_PLAN_UNITS_2027-01-01.md) · [R07 WITHDRAWAL](research/peace-finance/noncoercion/R07_WITHDRAWAL_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R400 / PEACE86 / ACCESS80 / ARCH32 / NONCOERCION08 (distinct): [CORE R400](research/financial-concepts/CORE_R400_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](research/peace-finance/R86_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R80 INDEPENDENT](research/peace-finance/access/R80_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R32](research/peace-finance/ARCH_R32_PALESTINE_2022_PSCCW_OFFER_RETENTION_2027-01-01.md) · [R08 WITHDRAWAL](research/peace-finance/noncoercion/R08_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R401 / PEACE87 / ACCESS81 / ARCH33 / NONCOERCION09 (distinct): [CORE R401](research/financial-concepts/CORE_R401_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R87 INDEPENDENT](research/peace-finance/R87_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R81 INDEPENDENT](research/peace-finance/access/R81_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R33](research/peace-finance/ARCH_R33_PALESTINE_2022_YMCA_DISABILITY_ACCESS_FUNNEL_2027-01-01.md) · [R09 WITHDRAWAL](research/peace-finance/noncoercion/R09_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R402 / PEACE88 / ACCESS82 / ARCH34 / NONCOERCION10 (distinct): [CORE R402](research/financial-concepts/CORE_R402_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R88 INDEPENDENT](research/peace-finance/R88_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R82 INDEPENDENT](research/peace-finance/access/R82_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R34](research/peace-finance/ARCH_R34_PALESTINE_2022_YWCA_ENTERPRISE_GROUP_UNITS_2027-01-01.md) · [R10 WITHDRAWAL](research/peace-finance/noncoercion/R10_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R403 / PEACE89 / ACCESS83 / ARCH35 / NONCOERCION11 (distinct): [CORE R403](research/financial-concepts/CORE_R403_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R89 INDEPENDENT](research/peace-finance/R89_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R83 INDEPENDENT](research/peace-finance/access/R83_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R35](research/peace-finance/ARCH_R35_YWCA_MANARAT_CROSS_SOURCE_FUNDING_SCOPE_2027-01-01.md) · [R11 WITHDRAWAL](research/peace-finance/noncoercion/R11_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R404 / PEACE90 / ACCESS84 / ARCH36 / NONCOERCION12 (distinct): [CORE R404](research/financial-concepts/CORE_R404_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R90 INDEPENDENT](research/peace-finance/R90_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R84 INDEPENDENT](research/peace-finance/access/R84_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R36](research/peace-finance/ARCH_R36_PALESTINE_FX_RISK_AND_CAPACITY_2027-01-01.md) · [R12 WITHDRAWAL](research/peace-finance/noncoercion/R12_WITHDRAWAL_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R405 / PEACE91 / ACCESS85 / ARCH37 / NONCOERCION13 (distinct): [CORE R405](research/financial-concepts/CORE_R405_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R91 INDEPENDENT](research/peace-finance/R91_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R85 INDEPENDENT](research/peace-finance/access/R85_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R37](research/peace-finance/ARCH_R37_PALESTINE_2021_ALTERNATIVE_GRANT_PATH_2027-01-01.md) · [R13 WITHDRAWAL](research/peace-finance/noncoercion/R13_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R406 / PEACE92 / ACCESS86 / ARCH38 / NONCOERCION14 (distinct): [CORE R406](research/financial-concepts/CORE_R406_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R92 INDEPENDENT](research/peace-finance/R92_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](research/peace-finance/access/R86_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R38](research/peace-finance/ARCH_R38_WPHF_GRANT_ELIGIBILITY_AND_SELECTION_DENOMINATOR_2027-01-01.md) · [R14 WITHDRAWAL](research/peace-finance/noncoercion/R14_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R407 / PEACE93 / ACCESS87 / ARCH39 / NONCOERCION15 (distinct): [CORE R407](research/financial-concepts/CORE_R407_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R93 INDEPENDENT](research/peace-finance/R93_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R87 INDEPENDENT](research/peace-finance/access/R87_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R39](research/peace-finance/ARCH_R39_RRW_2025_MODALITY_DENOMINATORS_2027-01-01.md) · [R15 WITHDRAWAL](research/peace-finance/noncoercion/R15_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R408 / PEACE94 / ACCESS88 / ARCH40 / NONCOERCION16 (distinct): [CORE R408](research/financial-concepts/CORE_R408_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R94 INDEPENDENT](research/peace-finance/R94_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R88 INDEPENDENT](research/peace-finance/access/R88_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R40](research/peace-finance/ARCH_R40_RRW_2025_APPROVAL_ACTIVE_COHORTS_2027-01-01.md) · [R16 WITHDRAWAL](research/peace-finance/noncoercion/R16_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R409 / PEACE95 / ACCESS89 / ARCH41 / NONCOERCION17 (distinct): [CORE R409](research/financial-concepts/CORE_R409_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R95 INDEPENDENT](research/peace-finance/R95_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R89 INDEPENDENT](research/peace-finance/access/R89_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R41](research/peace-finance/ARCH_R41_RRW_2025_APPENDIX_ACTIVE_IDENTITY_SCOPE_2027-01-01.md) · [R17 WITHDRAWAL](research/peace-finance/noncoercion/R17_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R410 / PEACE96 / ACCESS90 / ARCH42 / NONCOERCION18 (distinct): [CORE R410](research/financial-concepts/CORE_R410_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R96 INDEPENDENT](research/peace-finance/R96_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R90 INDEPENDENT](research/peace-finance/access/R90_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R42](research/peace-finance/ARCH_R42_RRW_TARGET_BASELINE_SCOPE_2027-01-01.md) · [R18 WITHDRAWAL](research/peace-finance/noncoercion/R18_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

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
