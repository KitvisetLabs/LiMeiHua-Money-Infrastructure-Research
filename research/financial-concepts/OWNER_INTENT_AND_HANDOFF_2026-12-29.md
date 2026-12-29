# LMH-SCOPE-R01 — Original mission and source-trace handoff

Date: 2026-12-29 | **Evidence class:** owner-intent/source reconciliation, not implementation or an experimental result.  
Repository baseline reviewed: [81bdf7cd5c83af61364747b8be9ddbaf6bebbfdd](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/tree/81bdf7cd5c83af61364747b8be9ddbaf6bebbfdd). This is a correction to emphasis, not a new product requirement invented by a contributor.

## Start with the original purpose

The owner's [LM-006 financial infrastructure prompt, pp.1, 8 and 10](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L1) establishes the originating mission: make token issuance using Bitcoin/Taproot Assets and Lightning accessible to ordinary people; create open-source software components that work together smoothly; and research automated **Universal Basic Income (UBI) distribution with a verified-human entitlement** through World App. An independent developer, business or organization should be able to study, adapt and operate the components, not depend on one mandatory provider.

The owner's aspiration connects this infrastructure to future large-scale flows of wealth under the LiMeiHua/Grand Mother naming and future-civilization concept. [LM-017 p.1](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-017-civilization-financial-infrastructure.jsonl#L1) adds the desired direct-to-person distribution and currency/asset choices; it is an owner aspiration and hypothesis, **not evidence that funding exists, that an asset is backed, that identity technology perfectly identifies humans, that distribution is operational, or that any system can lawfully bypass applicable controls**. Preserve the originating vision while testing the actual technology, accessibility, economics, rights, governance and risks.

The broader multi-asset markets, trading, exchange and AI research remains valid in this repository; it complements this core and must not displace it. The historical concept register and master completion plan were previously broad enough to include payments and airdrops, but did not foreground this origin or explicitly trace the nine original components and multilingual requirements. This record fills that gap. The later central-workspace decision remains in force; the component names below are historical source labels, not authorization to create new repositories.

## Original nine deliverables: source-to-workstream trace

All entries below are **owner-described requirements to investigate**, not proof that the components work. Source: LM-006 at the pinned Love Money dataset commit; page number and JSONL line coincide for this document.

| ID | Owner-described component and intended outcome | Source locator | Existing completion lane |
|---|---|---|---|
| LMH-ORIG-01 | LiMeiHua Create Taproot Assets: accessible web token creation; issuer/ownership, supply, mint/burn permissions, precision, estimated fees, existing asset management; wallet-based sign-in to research. | [LM-006 p.3](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L3) | W3 asset issuance, W1, W2 |
| LMH-ORIG-02 | Create Taproot Assets WP-Plugin: corresponding issuance interface that independent WordPress operators can use and adapt. | [p.3–4](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L3-L4) | W3, W5 |
| LMH-ORIG-03 | Taproot All Bridge: research a protocol-level decentralized bridge for ERC-20 ↔ Taproot Assets, World Chain and Ethereum L2 compatibility; web and WordPress variants. Trust assumptions and applicability remain to verify. | [p.4](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L4) | W8 (security-gated) |
| LMH-ORIG-04 | Taproot Payment Gateway: merchant checkout for Bitcoin Lightning, supported stable-value and issued assets; web and WordPress variants. | [p.4–5](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L4-L5) | W4, W5 |
| LMH-ORIG-05 | Taproot Airdrop Zone: compatible asset distribution; web and WordPress variants. | [p.5](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L5) | W9 |
| LMH-ORIG-06 | Lightning Wallet: on-chain/off-chain Bitcoin, supported assets and transfer interoperability; explicit custody/recovery research and independent endpoint operation; web, plugin, mobile and desktop portability. | [p.5–6](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L5-L6) | W4, W6 |
| LMH-ORIG-07 | Lightning Wallet in WorldApp: Mini App variant, integrated with the rest of the portfolio. | [p.6](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L6) | W6 |
| LMH-ORIG-08 | Taproot Airdrop in WorldApp: owner-configurable amount/cadence (once, daily, weekly, biweekly, monthly) and one eligible verified human entitlement per period. Wallet uniqueness alone does not establish person uniqueness. | [p.6–7](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L6-L7) | W6, W9 |
| LMH-ORIG-09 | Lightning Node: independently operable compatible node backing the other eight components; research hardware/OS support and user-friendly operation. | [p.7](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L7) | W4, W13 |

Cross-cutting owner requirements: very simple GUI; recognize device locale at first use with language choice; aspiration to support every language with detailed, accessible step-by-step documentation; portable component variants with clearly documented front-end/back-end boundaries; reproducible integration testing of all nine components before claiming them ready. See [LM-006 pp.3–9](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L3-L9) and [pp.10–12](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L10-L12) for origin and publication intent. Use translation coverage matrix and verified representative platforms first; do not claim universal coverage from generated strings or a single simulator.

The separate [LM-005 pp.1–2](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-005-kanutsananfx-app.jsonl#L1-L2) records KanutsananFX Android/multilingual trading UI, AI chat, and paper/live execution concepts. Alongside imported atomic-swap and trading artifacts it remains an additional portfolio lane (W7/W8/W10/W11), subject to explicit execution authorization and independent risk review. It is not part of the nine original LM-006 deliverables.

## Evidence and status — what can actually be claimed

- Original source records are references to owner intent. The source assertions about protocol security, liquidity, stablecoin equivalence, support for asset functions or proof-of-personhood require separately verified primary protocol documentation and reproducible tests.
- The controlling [master completion plan](../../MASTER_COMPLETION_PLAN.md), [completion status](../../COMPLETION_STATUS.md), [source inventory](../repository-audits/UPSTREAM_IMPORT_MANIFEST.md), and [integration backlog](../repository-audits/INTEGRATION_BACKLOG.md) remain evidence gates. Current code contains selected upstream snapshots, not complete integrated apps. Imported rights remain separate.
- [LMH-LEDGER-R01](../payments-custody/ledger-v1/README.md) is a P0/W1 enabling research reference; its eight synthetic cases passed locally and exact commit [CI run 52471127946](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/actions/runs/52471127946) passed. Those tests cover neither token issuance, human eligibility, Lightning settlement, a UBI distribution, nor lasting data storage. This scope audit did not run new scientific or provider tests.

## Corrected current priority and handoff

1. **LMH-CORE-R02 (scope/alignment; open):** pin current head, read this trace and the original source locators, inventory actual interfaces and versions for IDs 01–09 from existing source snapshots; record unknown/missing functionality rather than inferring it. Create a requirements-to-code-to-test matrix, with one traceable ID per requirement, readiness state, acceptance criterion, provenance, limitation and next step. Distinguish cross-provider requirements from known implementation gaps.
2. **P0/W1-W2 — enablers, not endpoint:** continue R02 database-backed synthetic reference from [ledger handoff](../payments-custody/ledger-v1/README.md) for scoped persistence/idempotency/reconciliation, evidence authenticity and authorization; no real accounts, funds, or trade.
3. **P1/W4-W5 — first controlled vertical slice:** prepare invoice → verified Lightning settlement (regtest/testnet only) → durable journal → reconciliation → merchant notice. Evaluate explicit fail-closed tests and provider evidence. Define a safe testnet token issue/transfer proof and independently validate before expansion.
4. **Core UBI research in parallel (W6/W9):** develop a threat/eligibility and consent model, cadence/period identifier, uniqueness and replay protocol, a synthetic reproducible entitlement claim and distribution fixture with two eligible synthetic identities, rejection/duplicate cases, privacy and accessibility review; no collection of biometrics or real identities, no real airdrop or funding. Distinguish proof of a human from a wallet address and specify independent proof semantics before connecting a provider.
5. **Accessibility/interoperation in parallel:** map locale selection, fallback, translated docs, platform build coverage, independent-host and component interoperability evidence; test beginner-readable paths using a small representative language/platform matrix with published gaps and accessibility evidence. Expand coverage only when reviewed; broad language support is a long-run target, not a demonstrated result.
6. **Safety gates:** no bridge, swaps, production custody, real distribution or live trading until the appropriate protocol/security/operational/legal and explicit authorization gates pass. A direct person-to-person payment does not confer permission to evade law. Any real participant research requires informed consent and privacy protection.

The next contributor must select a bounded task, cite source version/page and input rights, state method and evidence class, report results/negative results without inventing data, and update README/log/status/backlog and handoff links. Neither scope correction nor running CI alone establishes scientific results or product readiness.

## R02 continuation record — 2026-12-29
[LMH-CORE-R02](CORE_R02_REQUIREMENT_EVIDENCE_MAP_2026-12-29.md) now links all nine source requirements to inspected exact blobs and proposed tests; multilingual usability remains a real evidence gap. [LMH-LEDGER-R02](../payments-custody/ledger-v2/README.md) adds transactional synthetic journal/replay/fault tests; no real provider, proof or distribution verified. Continue R03 and token/gateway/verified-human negative fixture research.

## R03 continuation
[CORE-R03](CORE_R03_SYNTHETIC_ELIGIBILITY_LOCALE_2026-12-29.md) advances synthetic period-scoped entitlement and draft language fallback, compares vendor-described IDKit verification/uniqueness semantics, and reports nine-component evidence and blockers. No live identity or financial operation. [LEDGER-R03 recovery](../payments-custody/ledger-v2/RECOVERY_R03_2026-12-29.md) adds controlled synthetic process interruption and redelivery tests as enabling research.

## 15:10 ICT owner direction — all-lane Abhidhamma integration
[CORE-R04](CORE_R04_ABHIDHAMMA_EVIDENCE_BOUNDARIES_2026-12-29.md) distinguishes canonical doctrine, investigator interpretation and independent domain evidence; all nine original components have ethical/dependency questions and falsifiers. No mandatory belief, spiritual ranking or causal claims. Next period/version migration and proof evidence contract with offline negatives; cite primary texts and actual component evidence in each future round.

## 15:20 ICT
[CORE-R05](CORE_R05_VERSION_PERIOD_MIGRATION_2026-12-29.md): synthetic migration and cadence-bound replay, 8 local pass and 1 file-only probe. Next explicit adapter consent/availability/period and accessibility tests; actual verification blocked.

## 15:30 ICT
[CORE-R06](CORE_R06_POLICY_AND_STORAGE_FAILURE_2026-12-29.md) synthetic policy fingerprint and storage-uncertainty tests; next durable readback/reconciliation and localized warning review. Nine components unchanged, no real deployment.

## 15:40 ICT owner methodological direction
[CORE-R07](CORE_R07_GATEWAY_DEPENDENCY_NEGATIVES_2026-12-29.md) applies Abhidhamma as explicit conditional assumptions, negative tests, revisable inference and non-harm; independent technical evidence remains essential. Next atomic synthetic gateway/journal test and all nine original lane gates.

## 15:50 ICT
[CORE-R08](CORE_R08_TOKEN_STAGE_CONDITIONS_2026-12-29.md) advances original ORIG-01 through dependency removal and explicit no actual chain/issuance, all nine preserved. Next controlled synthetic lifecycle and evidence provenance, no live actions.

## 16:00 ICT
[CORE-R09](CORE_R09_PLUGIN_FALLBACK_CONDITION_TEST_2026-12-29.md) advances ORIG-02 with source and conditional negative tests, no actual WordPress, identity or token. Next fixture-specific reviewed statuses and proof context, all nine retained.

## 16:10 ICT
[CORE-R11](CORE_R11_AIRDROP_ENTITLEMENT_DEPENDENCY_2026-12-29.md) advances original ORIG-05 source-and-negative registration fixture, actual delivery separate. Nine lanes retained; next synthetic persist/rollback and explicit proof provenance.
