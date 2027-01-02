# LMH-PEACE-ACCESS-R01 — การเข้าถึงเงินจริงปลายทางเป็นคนละตัวชี้วัดกับเครดิตในระบบ (ตัวอย่างสมมติ)

Kanutsanan Pongpanna · 31 ธันวาคม 2026 · ชุด A สายย่อยเพิ่มเติมของ LMH peace-finance; แยกจาก R07 lineage และ R321 retrieval แล้ว ไม่ทดแทนงานเดิม.

แหล่งทางการ [FSB G20 cross-border targets](https://www.fsb.org/work-of-the-fsb/financial-innovation-and-structural-change/cross-border-payments/g20-targets-for-enhancing-cross-border-payments-2/) (อัปเดต 13 ต.ค. 2026) แยก wholesale credit กับ retail/remittance recipient availability; เป้าหมาย retail/remittance 75% availability ภายใน 1 ชั่วโมงภายใน 2027 ตามขอบเขตตลาด ไม่ใช้เป็นผลของ LMH. [World Bank RPW methodology](https://remittanceprices.worldbank.org/methodology) เก็บราคาเป็น snapshot, sender fee/FX margin และบางค่าใช้จ่ายปลายทางอาจไม่ครบ; ระยะเวลาคือเวลาที่ผู้รับเข้าถึงเงินได้. ตัวเลขต่อไปเป็น fixture แต่งขึ้น ไม่ใช่ข้อมูล RPW หรือประเทศจริง; เคารพสิทธิ FSB/WB อ้างลิงก์และสังเคราะห์ ไม่แจกจ่ายฐานข้อมูล.

## เปรียบเทียบสมมติ
กลุ่มละ 50 attempts, ทุกครั้งใช้ common fictional deadline, หน่วยเงินสมมติ 100. 
|กรณี|rail credit G1/G2|credit รวม|usable G1/G2|usable รวม|gap|
|---|---|---:|---|---:|---:|
|A|48/48|96%|45/25|70%|40pp|
|B|45/45|90%|43/41|84%|4pp|

จัดอันดับเครดิต A>B แต่ usable รวม B>A. G1 usable A90% > B86% จึงไม่อ้าง B เหนือทุกกลุ่ม. แยก rail credit (สถานะระบบ) กับ usability ภายใน deadline (เข้าถึงจริงภายใต้เงื่อนไขสมมติ) และไม่ใช้ receipt อย่างเดียวเป็นหลักฐานการเข้าถึงของผู้รับ. ไม่มีผู้รับเงินจริงหรือการยืนยัน identity.

All-in required cost ต่อ100: A sender 1 + FX margin 0.5 + receiver-required 2.5 =4; B 2+1+0 =3. ไม่คิด FX สองครั้ง; ถ้ารายงานค่ารวม conversion แล้วให้แยกนิยามก่อนรวม. Optional cash withdrawal แยกออกจาก required cost; ถ้าผู้รับจำเป็นต้องถอนเพื่อใช้จริง ให้สร้างสถานการณ์ required cash-out ใหม่พร้อมเงื่อนไขและไม่แทนค่าที่หายเป็น 0. Optional fees ไม่ทราบในทั้งสอง จึงไม่สรุปราคาการถอน. 
สิทธิและ access/appeal/privacy/voluntary gates จาก PEACE ไม่ถูกชดเชยด้วยค่าธรรมเนียมหรือความเร็ว. ไม่มีการเลือกผู้รับตามความเชื่อหรือการบังคับ token. [JSON](r01_access.json), [verifier](verify_r01.py) คำนวณซ้ำ. ต่อ ACCESS-R02 unknown required fees and missing usability denominators, คง R07 เดิมทำต่ออิสระ. No real funds, people, authority or peace causality.

- [ACCESS-R02 cashout and missing denominator](R02_CASHOUT_MISSING_DENOMINATORS_2026-12-31.md) — synthetic sensitivity only.

- [ACCESS-R03 deadline and cashout scope](R03_DEADLINE_NECESSARY_CASHOUT_SCOPE_2026-12-31.md) — fictional only.

- [ACCESS-R04 multistage receipt denominator](R04_MULTISTAGE_RECEIPT_DENOMINATOR_2026-12-31.md) — fictional only.

- [ACCESS-R05 integrated stages, fee and rights](R05_CASHOUT_STAGE_FEE_RIGHTS_2026-12-31.md) — fictional only.

- [ACCESS-R06 cost and rights-held bounds](R06_COST_KNOWN_RIGHTS_HELD_BOUNDS_2026-12-31.md) — fictional arithmetic only.

- [ACCESS-R07 hypothetical cost intervals](R07_HYPOTHETICAL_UNKNOWN_COST_INTERVALS_2026-12-31.md) — actual fee bounds unknown.

- [ACCESS-R08 unbounded cost and comparable denominator](R08_UNBOUNDED_COST_COMPARABLE_DENOMINATOR_2026-12-31.md) — fictional only.

- [ACCESS-R09 interval comparability](R09_COMPARABLE_SCOPE_INTERVAL_UNCERTAINTY_2026-12-31.md) — synthetic only.

- [ACCESS-R10 widening fee interval / group mix](R10_WIDENING_INTERVAL_GROUP_MIX_2026-12-31.md) — synthetic only.

- [ACCESS-R11 group mix comparability](R11_GROUP_MIX_COMPARABILITY_2026-12-31.md) — fictional only.

- [ACCESS-R12](R12_COMMON_TARGET_STANDARDIZATION_2026-12-31.md) common target artificial intervals only.

- [ACCESS-R13](R13_TARGET_SENSITIVITY_ABSENT_STRATUM_2026-12-31.md) target sensitivity toy only.

- [ACCESS-R14](R14_UNOBSERVED_STRATUM_TARGET_BOUNDS_2026-12-31.md) partial target hypothetical bounds only.

- [ACCESS-R15](R15_COMMON_SUPPORT_PARTIAL_TARGET_2026-12-31.md) common support toy only.

- [ACCESS-R16](R16_SELECTED_TARGET_COVERAGE_UNCERTAINTY_2026-12-31.md) coverage uncertainty toy only.

- [ACCESS-R17](R17_UNKNOWN_COVERAGE_COMPARABILITY_2026-12-31.md) coverage comparability toy only.

- [ACCESS-R18](R18_SHARED_TARGET_COVERAGE_LOWER_BOUND_2026-12-31.md) shared coverage toy bounds only.

- [ACCESS-R19](R19_OVERLAP_KNOWN_EXCLUSION_BOUNDS_2026-12-31.md) known exclusion overlap toy only.

- [ACCESS-R20](R20_ASYMMETRIC_EXCLUSION_OVERLAP_2026-12-31.md) asymmetric exclusion overlap toy only.

- [ACCESS-R21](R21_ASYMMETRIC_EXCLUSION_RELATION_REPORTING_2026-12-31.md) asymmetric exclusion relation toy only.

- [ACCESS-R22](R22_EXCLUSION_RELATION_UNCERTAINTY_2026-12-31.md) relation uncertainty toy only.

- [ACCESS-R23](R23_EVIDENCE_SCOPE_INTERVAL_REFINEMENT_2026-12-31.md) evidence refinement toy only.

- [ACCESS-R24](R24_CONFLICTING_RELATION_EVIDENCE_2026-12-31.md) conflicting relation bounds toy only.

- [ACCESS-R25](R25_EVIDENCE_ROLE_INDEPENDENCE_CONFLICT_2026-12-31.md) distinct role conflict toy only.

- [ACCESS-R26](R26_ROLE_PROVENANCE_MISSING_EVIDENCE_2026-12-31.md) role provenance toy only.

- [ACCESS-R27](R27_STALE_ROLE_PROVENANCE_REVISION_2026-12-31.md) stale role records toy only.

- [ACCESS-R28](R28_ROLE_REVISION_DIGEST_2026-12-31.md) separate role digest toy only.

- [ACCESS-R29](R29_EXPECTED_REVISION_DIGEST_SCOPE_2026-12-31.md) expected revision digest toy only.

- [ACCESS-R30](R30_EXPECTED_REVISION_DECLARATION_SOURCE_STALE_2026-12-31.md) independent revision declaration toy only.

- [ACCESS-R31](R31_DECLARATION_ROLE_CANDIDATE_DIGEST_2026-12-31.md) candidate digest link toy only.

- [ACCESS-R32](R32_CANDIDATE_RECORD_REVISION_CROSSCHECK_2026-12-31.md) candidate revision crosscheck toy only.

- [ACCESS-R33](R33_CANDIDATE_SNAPSHOT_REVISION_DECLARATION_2026-12-31.md) candidate snapshot revision toy only.

- [ACCESS-R34](R34_CANDIDATE_SNAPSHOT_VERSION_STALE_2026-12-31.md) stale snapshot version toy only.

- [ACCESS-R35](R35_CANDIDATE_SNAPSHOT_RECEIPT_SCOPE_2026-12-31.md) candidate snapshot receipt toy only.

- [ACCESS-R36](R36_SNAPSHOT_RECEIPT_REVISION_STALE_2026-12-31.md) receipt revision toy only.

- [ACCESS-R37](R37_SNAPSHOT_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md) receipt evidence declaration toy only.

- [ACCESS-R38](R38_RECEIPT_DECLARATION_REVISION_STALE_2026-12-31.md) receipt declaration revision toy only.

- [ACCESS-R39](R39_CURRENT_RECEIPT_SCOPE_2026-12-31.md) current receipt scope toy only.

- [ACCESS-R40](R40_RECEIPT_SCOPE_REVISION_FRESHNESS_2026-12-31.md) receipt scope freshness toy only.

- [ACCESS-R41](R41_RECEIPT_REVISION_EVIDENCE_SCOPE_2026-12-31.md) receipt revision evidence toy only.

- [ACCESS-R42](R42_INDEPENDENT_EVIDENCE_DECLARATION_2026-12-31.md) independent evidence declaration toy only.

- [ACCESS-R43](R43_EVIDENCE_DECLARATION_REVISION_2026-12-31.md) declaration revision toy only.

- [ACCESS-R44](R44_DECLARATION_REVISION_RECEIPT_2026-12-31.md) revision receipt toy only.

- [ACCESS-R45](R45_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2026-12-31.md) revision receipt evidence toy only.

- [ACCESS-R46](R46_REVISION_RECEIPT_EVIDENCE_DECLARATION_2026-12-31.md) independent evidence declaration toy only.

- [ACCESS-R47](R47_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2026-12-31.md) independent evidence declaration revision toy only.

- [ACCESS-R48](R48_EVIDENCE_DECLARATION_REVISION_RECEIPT_2026-12-31.md) evidence declaration revision receipt toy only.

- [ACCESS-R49](R49_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) independent receipt evidence toy only.

- [ACCESS-R50](R50_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) receipt evidence declaration toy only.

- [ACCESS-R51](R51_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) independent declaration revision toy only.

- [ACCESS-R52](R52_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) independent revision receipt toy only.

- [ACCESS-R53](R53_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) independent revision receipt evidence toy only.

- [ACCESS-R54](R54_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) independent evidence declaration toy only.

- [ACCESS-R55](R55_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md) independent declaration revision toy only.

- [ACCESS-R56](R56_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) independent revision receipt toy only.

- [ACCESS-R57](R57_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) independent revision receipt evidence toy only.

- [ACCESS-R58](R58_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) independent receipt evidence declaration toy only.

- [ACCESS-R59](R59_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md) independent declaration revision toy only.

- R380 / PEACE66 / ACCESS60 / ARCH12 independent outputs: [R60_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](R60_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Synthetic controls held; country scope unresolved.

- R381 / PEACE67 / ACCESS61 / ARCH13 independent outputs: [R61_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](R61_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Synthetic holds; country header not actual cohort.

- R382 / PEACE68 / ACCESS62 / ARCH14 independent outputs: [R62_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](R62_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md). Synthetic holds; Moldova cohort scope preserved.

- R383 / PEACE69 / ACCESS63 / ARCH15 independent outputs: [R63_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](R63_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md). Synthetic holds; Moldova annual and cumulative scope separate.

- R384 / PEACE70 / ACCESS64 / ARCH16 independent outputs: [R64_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](R64_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Synthetic holds; duration types not pooled.

- R385 / PEACE71 / ACCESS65 / ARCH17 independent outputs: [R65_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](R65_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Synthetic holds; retention and training scopes separate.

- R386 / PEACE72 / ACCESS66 / ARCH18 independent outputs: [R66_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](R66_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md). Synthetic holds; formal versus narrative duration distinct.

- R387 / PEACE73 / ACCESS67 / ARCH19 independent outputs: [R67_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](R67_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md). Synthetic holds; approval not implementation.

- R388 / PEACE74 / ACCESS68 / ARCH20 independent outputs: [R68_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](R68_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Synthetic holds; direct and indirect reach distinguished.

- R389 / PEACE75 / ACCESS69 / ARCH21 independent outputs: [R69_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](R69_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Synthetic holds; estimated reach separate.

- R390 / PEACE76 / ACCESS70 / ARCH22 independent outputs: [R70_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](R70_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md). Synthetic holds; estimator and overlap separated.

- R391 / PEACE77 / ACCESS71 / ARCH23 independent outputs: [R71_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md](R71_INDEPENDENT_DECLARATION_REVISION_2027-01-01.md). Synthetic holds; guidance edition scopes distinct.

- R392 / PEACE78 / ACCESS72 / ARCH24 independent outputs: [R72_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md](R72_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Synthetic holds; agency count and survey denominator distinct.

- R393 / PEACE79 / ACCESS73 / ARCH25 / NONCOERCION01 independent outputs: [R73_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md](R73_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Synthetic holds; agency and survey scope distinct.

- R394 / PEACE80 / ACCESS74 / ARCH26 / NONCOERCION02 independent outputs: [R74_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md](R74_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md). Synthetic holds; survey item scope distinct.

- R395 / PEACE81 / ACCESS75 / ARCH27 / NONCOERCION03 (distinct): [CORE R395](../../financial-concepts/CORE_R395_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R81 INDEPENDENT](../R81_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R75 INDEPENDENT](R75_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R03 FALLBACK](../noncoercion/R03_FALLBACK_CONSENT_SCOPE_2027-01-01.md) · [ARCH R27](../ARCH_R27_PALESTINE_2025_PAIRED_SURVEY_SCOPE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R396 / PEACE82 / ACCESS76 / ARCH28 / NONCOERCION04 (distinct): [CORE R396](../../financial-concepts/CORE_R396_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R82 INDEPENDENT](../R82_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R76 INDEPENDENT](R76_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R28](../ARCH_R28_JORDAN_SURVEY_AND_TRAINING_DENOMINATORS_2027-01-01.md) · [R04 WITHDRAWAL](../noncoercion/R04_WITHDRAWAL_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R397 / PEACE83 / ACCESS77 / ARCH29 / NONCOERCION05 (distinct): [CORE R397](../../financial-concepts/CORE_R397_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R83 INDEPENDENT](../R83_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R77 INDEPENDENT](R77_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R29](../ARCH_R29_PALESTINE_2021_TRAINING_TO_INTERNSHIP_2027-01-01.md) · [R05 WITHDRAWAL](../noncoercion/R05_WITHDRAWAL_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R398 / PEACE84 / ACCESS78 / ARCH30 / NONCOERCION06 (distinct): [CORE R398](../../financial-concepts/CORE_R398_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R84 INDEPENDENT](../R84_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R78 INDEPENDENT](R78_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R30](../ARCH_R30_PALESTINE_2022_JUZOOR_EMPLOYMENT_FOLLOWUP_2027-01-01.md) · [R06 WITHDRAWAL](../noncoercion/R06_WITHDRAWAL_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R399 / PEACE85 / ACCESS79 / ARCH31 / NONCOERCION07 (distinct): [CORE R399](../../financial-concepts/CORE_R399_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R85 INDEPENDENT](../R85_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R79 INDEPENDENT](R79_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R31](../ARCH_R31_PALESTINE_2022_PALVISION_BUSINESS_PLAN_UNITS_2027-01-01.md) · [R07 WITHDRAWAL](../noncoercion/R07_WITHDRAWAL_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R400 / PEACE86 / ACCESS80 / ARCH32 / NONCOERCION08 (distinct): [CORE R400](../../financial-concepts/CORE_R400_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](../R86_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R80 INDEPENDENT](R80_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R32](../ARCH_R32_PALESTINE_2022_PSCCW_OFFER_RETENTION_2027-01-01.md) · [R08 WITHDRAWAL](../noncoercion/R08_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R401 / PEACE87 / ACCESS81 / ARCH33 / NONCOERCION09 (distinct): [CORE R401](../../financial-concepts/CORE_R401_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R87 INDEPENDENT](../R87_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R81 INDEPENDENT](R81_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R33](../ARCH_R33_PALESTINE_2022_YMCA_DISABILITY_ACCESS_FUNNEL_2027-01-01.md) · [R09 WITHDRAWAL](../noncoercion/R09_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R402 / PEACE88 / ACCESS82 / ARCH34 / NONCOERCION10 (distinct): [CORE R402](../../financial-concepts/CORE_R402_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R88 INDEPENDENT](../R88_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R82 INDEPENDENT](R82_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R34](../ARCH_R34_PALESTINE_2022_YWCA_ENTERPRISE_GROUP_UNITS_2027-01-01.md) · [R10 WITHDRAWAL](../noncoercion/R10_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R403 / PEACE89 / ACCESS83 / ARCH35 / NONCOERCION11 (distinct): [CORE R403](../../financial-concepts/CORE_R403_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R89 INDEPENDENT](../R89_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R83 INDEPENDENT](R83_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R35](../ARCH_R35_YWCA_MANARAT_CROSS_SOURCE_FUNDING_SCOPE_2027-01-01.md) · [R11 WITHDRAWAL](../noncoercion/R11_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R404 / PEACE90 / ACCESS84 / ARCH36 / NONCOERCION12 (distinct): [CORE R404](../../financial-concepts/CORE_R404_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R90 INDEPENDENT](../R90_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R84 INDEPENDENT](R84_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R36](../ARCH_R36_PALESTINE_FX_RISK_AND_CAPACITY_2027-01-01.md) · [R12 WITHDRAWAL](../noncoercion/R12_WITHDRAWAL_DECLARATION_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R405 / PEACE91 / ACCESS85 / ARCH37 / NONCOERCION13 (distinct): [CORE R405](../../financial-concepts/CORE_R405_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R91 INDEPENDENT](../R91_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R85 INDEPENDENT](R85_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R37](../ARCH_R37_PALESTINE_2021_ALTERNATIVE_GRANT_PATH_2027-01-01.md) · [R13 WITHDRAWAL](../noncoercion/R13_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R406 / PEACE92 / ACCESS86 / ARCH38 / NONCOERCION14 (distinct): [CORE R406](../../financial-concepts/CORE_R406_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R92 INDEPENDENT](../R92_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R86 INDEPENDENT](R86_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R38](../ARCH_R38_WPHF_GRANT_ELIGIBILITY_AND_SELECTION_DENOMINATOR_2027-01-01.md) · [R14 WITHDRAWAL](../noncoercion/R14_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R407 / PEACE93 / ACCESS87 / ARCH39 / NONCOERCION15 (distinct): [CORE R407](../../financial-concepts/CORE_R407_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R93 INDEPENDENT](../R93_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [R87 INDEPENDENT](R87_INDEPENDENT_EVIDENCE_DECLARATION_REVISION_2027-01-01.md) · [ARCH R39](../ARCH_R39_RRW_2025_MODALITY_DENOMINATORS_2027-01-01.md) · [R15 WITHDRAWAL](../noncoercion/R15_WITHDRAWAL_EVIDENCE_DECLARATION_REVISION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R408 / PEACE94 / ACCESS88 / ARCH40 / NONCOERCION16 (distinct): [CORE R408](../../financial-concepts/CORE_R408_WALLET_GTE_OBSERVATION_DECLARATION_FILE_METADATA_2027-01-01.md) · [R94 INDEPENDENT](../R94_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [R88 INDEPENDENT](R88_INDEPENDENT_DECLARATION_REVISION_RECEIPT_2027-01-01.md) · [ARCH R40](../ARCH_R40_RRW_2025_APPROVAL_ACTIVE_COHORTS_2027-01-01.md) · [R16 WITHDRAWAL](../noncoercion/R16_WITHDRAWAL_REVISION_RECEIPT_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R409 / PEACE95 / ACCESS89 / ARCH41 / NONCOERCION17 (distinct): [CORE R409](../../financial-concepts/CORE_R409_WALLET_GTE_OBSERVATION_STAT_METADATA_DECLARATION_2027-01-01.md) · [R95 INDEPENDENT](../R95_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [R89 INDEPENDENT](R89_INDEPENDENT_REVISION_RECEIPT_EVIDENCE_2027-01-01.md) · [ARCH R41](../ARCH_R41_RRW_2025_APPENDIX_ACTIVE_IDENTITY_SCOPE_2027-01-01.md) · [R17 WITHDRAWAL](../noncoercion/R17_WITHDRAWAL_REVISION_RECEIPT_EVIDENCE_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

- R410 / PEACE96 / ACCESS90 / ARCH42 / NONCOERCION18 (distinct): [CORE R410](../../financial-concepts/CORE_R410_WALLET_GTE_OBSERVATION_METADATA_DECLARATION_FILE_2027-01-01.md) · [R96 INDEPENDENT](../R96_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [R90 INDEPENDENT](R90_INDEPENDENT_RECEIPT_EVIDENCE_DECLARATION_2027-01-01.md) · [ARCH R42](../ARCH_R42_RRW_TARGET_BASELINE_SCOPE_2027-01-01.md) · [R18 WITHDRAWAL](../noncoercion/R18_WITHDRAWAL_REVISION_EVIDENCE_DECLARATION_2027-01-01.md). Next respective scopes, no actual authority/funds/peace.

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
