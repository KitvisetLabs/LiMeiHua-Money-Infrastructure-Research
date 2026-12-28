# Account Repository Inventory — kanutsanan1988

**Review date:** 2026-12-28  
**Method:** GitHub account-scoped repository search (`user:kanutsanan1988`), root directory listings for each returned repository, and selected source-file reads.  
**Scope:** 12 public repositories returned by that search. Private repositories and inaccessible content are outside this inventory.

## Access boundary

The connected GitHub integration reports read-only access (`push=false`) for the sampled repositories owned by `kanutsanan1988`. It reports write access (`push=true`) for this central research repository. Therefore, source repositories were inspected without modifying their branches. Development work and audit records are being maintained here until upstream write access or an approved pull-request route is available.

## Repository list

| Repository | Default branch | Initial code classification |
|---|---|---|
| [Forex-Auto-Trading-MetaAPI-Skill-for-OpenClaw-by-Kanutsanan-Pongpanna](https://github.com/kanutsanan1988/Forex-Auto-Trading-MetaAPI-Skill-for-OpenClaw-by-Kanutsanan-Pongpanna) | main | Python trading engine, MetaAPI adapter, OpenClaw skill, research archive |
| [LiMeiHua-Taproot-Payment-Gateway](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Payment-Gateway) | master | Payment gateway; backend/frontend; Taproot and Lightning integration project |
| [LiMeiHua-Create-Taproot-Assets-WP-Plugin](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets-WP-Plugin) | main | WordPress/PHP plugin for Taproot Assets |
| [LiMeiHua-Lightning-Wallet](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet) | master | Multi-platform Lightning wallet project |
| [LiMeiHua-Lightning-Node](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Node) | master | Lightning node management application |
| [LiMeiHua-Lightning-Wallet-in-WorldApp](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet-in-WorldApp) | master | World App-oriented wallet integration |
| [LiMeiHua-Taproot-All-Bridge](https://github.com/kanutsanan1988/LiMeiHua-Taproot-All-Bridge) | master | Bridge and interoperability project |
| [KanutsananFX-Application](https://github.com/kanutsanan1988/KanutsananFX-Application) | main | Expo / React Native / TypeScript mobile application |
| [LiMeiHua-Lightning-Exchange-Atomic-Swap](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Exchange-Atomic-Swap) | main | Lightning atomic-swap exchange and web service |
| [LiMeiHua-Taproot-Airdrop-in-WorldApp](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-in-WorldApp) | master | Airdrop distribution integration |
| [LiMeiHua-Taproot-Airdrop-Zone](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-Zone) | master | Airdrop distribution application |
| [LiMeiHua-Create-Taproot-Assets](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets) | main | TypeScript/Vite application with client/server/shared structure |

## Confirmed structural findings

1. Nine LiMeiHua repositories — Payment Gateway, WP Plugin, Lightning Wallet, Lightning Node, World App Wallet, Taproot All Bridge, Airdrop in World App, Airdrop Zone, and Create Taproot Assets — have byte-identical `README.md` blobs (SHA: `eb9135225343653968448d220cf84f71f9a2b333`). The eight of those with `README-EXTENDED.md` also share identical content (SHA: `546362c6a44718e2767507c8b4d776c0935e262b`). These shared documents are not sufficient evidence that each project implements every feature described.
2. The repositories have different code structures and stacks: PHP/WordPress plugin; Node backend/frontend applications; TypeScript/Vite client/server application; atomic-swap web service; Expo/React Native app; and Python/MetaAPI trading engine.
3. Branch names are mixed (`main` and `master`). Cross-repository work must pin exact commits and API versions.
4. Licenses and third-party SDK terms must be reviewed per repository and per dependency before any code is copied or redistributed.

## Next audit actions

- Capture each repository's latest commit SHA and recursively enumerate source files.
- Review backend, frontend, contract, plugin, and trading-engine code paths; identify duplicated code and generated/vendor files.
- Inventory dependencies and licenses (SBOM), then inspect secrets handling and supply-chain risk.
- Run lint, type-check, unit tests, integration tests with mocks, and security scans in isolated environments.
- Verify authentication, authorization, signing/key custody, replay protection, idempotency, rate limits, transaction state machines, and audit logging.
- Build a cross-project architecture map and versioned API/event contracts.
- Keep all audit records and research prototypes inside this central repository; do not create new repositories for individual workstreams.

## Evidence boundary

This is a first-pass inventory based on metadata, root directory listings, and selected file reads. Recursive source review, dependency installation, automated test execution, adversarial testing, and live financial validation have not yet been completed. No claim of production readiness or security certification is made.
