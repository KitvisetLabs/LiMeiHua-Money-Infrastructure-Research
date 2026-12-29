# LMH-CORE-R03 — Synthetic entitlement boundary + locale fallback

Date 2026-12-29 | **Evidence:** offline synthetic test only; no actual human verified, payment, token, issuance, trade, proof request, network API, or biometric data. Pinned reviewed project baseline [0557fd39811637103244324926e128bc64f1d250](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research/tree/0557fd39811637103244324926e128bc64f1d250).

## Source and question

Owner original LM-006 [pp.6–8](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L6-L8) asks for verified-human UBI with configurable distribution cadence and ordinary-person accessibility, [pp.3–9](https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/6a58b3f03d14ec6a11d19d1a5a5c752a460698ad/datasets/drive-import/records/finance/LM-006-financial-infrastructure-prompt.jsonl#L3-L9) asks for multilingual automatic device language and simple reusable GUI/documentation. [LMH-SCOPE-R01](OWNER_INTENT_AND_HANDOFF_2026-12-29.md) records owner intent, not funding or efficacy. [CORE-R02 static trace](CORE_R02_REQUIREMENT_EVIDENCE_MAP_2026-12-29.md) identified mock upstream WorldApp claims, wallet-generated identifiers and missing production proof evidence. No upstream code modified/relicensed.

**Primary protocol reading:** [World's official IDKit integration documentation, 4.x, steps 3/5/6](https://docs.world.org/world-id/idkit/integrate), accessed 2026-12-29, documentation version as displayed. It requires backend verification and rejection of unexpected environments, and describes a uniqueness identifier scoped to app/action; consuming it twice is a separate backend responsibility. This is vendor-described semantics, not experimentally verified and not proof of absolute person uniqueness. Our stable opaque synthetic subject from a preloaded fixture is deliberately **not** a World ID nullifier, does not establish equivalence between actions/periods or across apps, and must not be used to link real identities. A production architecture would need a separately reviewed privacy-preserving period-scoped action/eligibility design, valid expected environment and credential/action binding, expiry, replay protection, proof/authentication validation, consent, inclusion/accessibility review, reviewable retry and recovery, and appropriate security/legal approvals. Neither the specified protocol nor any identity/data-collection API was called. External documentation is summarized and linked only; no code copied, third-party rights remain separate.

## Implemented research fixture

- `core-r03/synthetic_boundaries.py`: consumes only preloaded synthetic assertions, checks synthetic campaign window, configured cadence and period, fixture expiry and campaign binding. An in-memory SQLite primary key on (campaign, period, synthetic subject) reserves one entitlement per subject/period independently of wallet label. Reservation is not an amount, settled payment, token nor payout. Distinct synthetic subjects sharing a wallet are not treated as one individual. This is an intentionally narrow mock verifier boundary, not a cryptographic verifier or a real identity record. No issuer credential or actual personal data stored.
- Cadences: once, daily, weekly and biweekly anchored to campaign start, calendar month; test date-boundary assumptions explicitly. These are provisional research policy choices, not a globally validated time-zone/UBI specification.
- Locale resolver accepts normalized locale tag, explicit manual choice overrides device choice, supported base language fallback, safe declared fallback and visible missing message status. Draft English/Thai strings are authored examples, not reviewed translations nor accessibility certification. No device, UI rendering or network inference tested. Unknown language must never silently be marked supported; language coverage and human/native review remain open.

## Reproducibility and tests

`npm run test:core-boundaries` or `python3 -m unittest discover -s research/financial-concepts/core-r03 -p 'test_*.py' -v`. Local read-only Python 3.12.16 test execution via stdin combining proposed module and exact unittest class with the import removed: **6/6 passed**, no external calls. File-based CI runs the same fixture/test code. Tests cover same synthetic subject with different proof and wallet (duplicate), distinct subjects with one wallet, period-specific proof, rejects missing/unverified/expired/incorrect campaign, requested cadence examples, manual language precedence, normalized fallback and missing translation.

## Nine original research directions — actual evidence this round

Prior [CORE-R02 snapshot inspection](CORE_R02_REQUIREMENT_EVIDENCE_MAP_2026-12-29.md) remains canonical for source blob hashes/rights, not refreshed provider validation.

| Original ID | Actual progress this round | Open next test / blocker |
|---|---|---|
| 01 Token creator | No new token issuance test; recovery reference is an enabling prerequisite | Authenticated tapd/testnet proof, issuer and amount validation, fail closed |
| 02 WP token plugin | No new build or plugin test; locale fallback fixture is shared concept only | Real plugin role/API security, language coverage and user tests |
| 03 Protocol bridge | No bridge execution | Formal protocol and independent proof/reorg/replay security review |
| 04 Merchant gateway | Recovery/redelivery tests in [LEDGER-R03](../../research/payments-custody/ledger-v2/RECOVERY_R03_2026-12-29.md) support future event handling only | Verified Lightning invoice settlement and independent proof, wrong currency/amount and replay fixtures |
| 05 Airdrop zone | Synthetic scoped reservation uniqueness (generic concept) | Real signed claim policy, proof verification, persisted delivery and authorization |
| 06 Lightning wallet | No wallet/custody operation; draft local language fallback only | Independent key recovery, payment status/provider, OS and device tests |
| 07 WorldApp wallet | Official IDKit docs read and synthetic fixture boundary tested | API version/environment/action/credential proof, privacy review and actual sandbox-only plan |
| 08 WorldApp verified-human UBI | Six offline tests including unique synthetic person/period and cadence; locale examples | Real proof verification, period action binding, privacy, inclusion, persistence, no actual distribution |
| 09 Lightning node | Synthetic journal recovery test reference; no real node | Authenticated controlled regtest capabilities, independently verified settlement, replay/restart |

Next **CORE-R04:** design machine-readable synthetic provider evidence adapter contract binding expected network/environment/credential/action to a versioned period, local persistent uniqueness and reorg/delivery recovery; test wrong proof context and provider failure before any sandbox verification plan. Build locale coverage matrix with explicit reviewed/unreviewed messages and accessibility/usability plan for independently operated apps. No real identity data, funds, orders, or authorization to run live actions. Read owner scope and prior source trace before work; update source/version, tests, limitations and next tasks at commit.

## Next round completed — R04
[R04](CORE_R04_ABHIDHAMMA_EVIDENCE_BOUNDARIES_2026-12-29.md) evaluates independent synthetic proof context and separate consent/unavailable states, plus nine-lane Abhidhamma crosswalk. Period clock integration, authentication, locale coverage/review and production evidence remain open.
