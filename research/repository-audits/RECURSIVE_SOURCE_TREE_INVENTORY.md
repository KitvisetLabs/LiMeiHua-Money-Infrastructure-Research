# Recursive Source Tree Inventory

**Review date:** 2026-12-28  
**Method:** GitHub Git Trees API with `recursive=1` for each repository's default branch. All 12 tree responses reported `truncated=false`. Counts below are tracked tree entries, including directories; code-like file counts include JS/JSX/TS/TSX/Python/PHP/Solidity/JSON/YAML files and are not counts of executable application logic.

| Repository | Branch | Tree commit SHA | Entries | Code-like files | Notable structure / test signals |
|---|---|---|---:|---:|---|
| [Forex Auto Trading MetaAPI Skill](https://github.com/kanutsanan1988/Forex-Auto-Trading-MetaAPI-Skill-for-OpenClaw-by-Kanutsanan-Pongpanna) | main | `c19f1e6440402872c62ac808e4414ee1f0c9aa5c` | 2,103 | 1,486 | Large Python/JSON research and runtime archive; multiple unit-test modules under MT5 bridge; duplicated top-level and `trading-system/` paths appear in tree. |
| [Taproot Payment Gateway](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Payment-Gateway) | master | `87fc98be15dd688190cc9d0129130914794553eb` | 12 | 3 | Small Express backend + React frontend; no test-like paths detected. |
| [Taproot Assets WP Plugin](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets-WP-Plugin) | main | `76ab29e69f2a55d672c205a9bc9515e5ab6d1d0c` | 17 | 10 | PHP plugin/admin/includes; no test-like paths detected. |
| [Lightning Wallet](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet) | master | `de060a66d980a1b48bfcb04cc774897e035c5e26` | 16 | 5 | Backend, desktop, mobile, web; no test-like paths detected. |
| [Lightning Node](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Node) | master | `e305ce4fe4807ea85ca1d32f0c444a4d49407443` | 12 | 3 | Express backend + React frontend; no test-like paths detected. |
| [Lightning Wallet in World App](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet-in-WorldApp) | master | `8ad32071940353d7028c48ad4a03124bcb6ddc66` | 12 | 3 | Express backend + React frontend; no test-like paths detected. |
| [Taproot All Bridge](https://github.com/kanutsanan1988/LiMeiHua-Taproot-All-Bridge) | master | `f2d469820ccabe8e89451b7a97bbab3786f7d1c7` | 15 | 5 | Solidity bridge contract, JS relayer/backend, React frontend; no test-like paths detected. |
| [KanutsananFX Application](https://github.com/kanutsanan1988/KanutsananFX-Application) | main | `408cd54a7d63a9ed7868999ac7b7935e53a69504` | 128 | 68 | Expo/React Native TypeScript app, 43 markdown files, i18n locale files; no test suites detected in tree. |
| [Lightning Exchange Atomic Swap](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Exchange-Atomic-Swap) | main | `a8fbb444ee054bd98d9af84bbe65f630ab0f16e3` | 307 | 79 | TypeScript web service with many UI components and pages; no meaningful test suite detected (one UI component path matched a broad test-name filter). |
| [Taproot Airdrop in World App](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-in-WorldApp) | master | `a220524956cc795bf4e670d036380b78fdc588d7` | 12 | 3 | Express backend + React frontend; no test-like paths detected. |
| [Taproot Airdrop Zone](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-Zone) | master | `8a6025eb7bdb85f4bfbb1cf139afd289aed654f2` | 12 | 3 | Express backend + React frontend; no test-like paths detected. |
| [Create Taproot Assets](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets) | main | `4db67f21e5d9e94464c2e97db650a55200673ad7` | 155 | 118 | Vite/TypeScript client/server/shared app, SQL migrations, Vitest config and one auth logout test. |

## Initial test-coverage signal

- The Forex engine contains the largest visible automated test footprint, including mode-contract, position-protection, runtime-lock, strategy-engine, and AI-dependency tests.
- The Create Taproot Assets application includes a Vitest configuration and `server/auth.logout.test.ts`.
- The other nine repositories did not expose conventional test files in the recursive tree scan. This does not prove that no external/manual testing exists; it means no repository-tracked test suite was detected by this scan.

## Inventory interpretation

- The Forex repository's 2,103 entries and large JSON/Python counts include research data, runtime snapshots, and nested duplicated project paths. Separate canonical source from historical/archive/generated data before packaging or refactoring.
- The Atomic Swap and Create Taproot Assets applications contain many generated/shared UI component files. Review business logic and service endpoints separately from UI scaffolding.
- Small Express projects have very small source footprints and should receive focused architecture, auth, persistence, and test scaffolding before feature expansion.
- This inventory is pinned to the listed tree commit SHAs. If a source repository changes, generate a new inventory and compare tree SHAs before applying any conclusions.
