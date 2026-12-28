# Research Log

Record dated decisions and evidence here. Correct historical mistakes with a new entry rather than silently rewriting conclusions.

## 2026-12-28 — Repository foundation
- Established the public workspace `KitvisetLabs/LiMeiHua-Money-Infrastructure-Research`.
- Confirmed public visibility, default branch `main`, and write access for the connected GitHub account.
- Scope includes financial infrastructure and tools for multiple asset classes, not only Bitcoin/Lightning.
- Market research includes Forex, cryptocurrencies, equities, bonds, commodities, precious metals, futures, options, and derivatives.
- Open collaboration is intended for people and AI-assisted contributors through issues, research branches, reproducible experiments, and pull requests.
- Research status must distinguish proposals, designs, implementations, local tests, independent reproduction, and operational validation.
- Apache-2.0 is intended for new project-owned work where explicitly applied; third-party licenses, SDK terms, and data rights remain separate.
- Initial repository documents do not establish that related projects are integrated, secure, or production-ready.

## 2026-12-28 — Account-wide GitHub source inventory and first static review
- Searched the public repositories returned for GitHub account `kanutsanan1988`; 12 public repositories were identified and root directory listings were retrieved.
- Read selected backend, smart-contract, WordPress plugin, Taproot Assets service/router, Forex engine, and mobile MetaAPI integration files.
- Confirmed nine LiMeiHua repositories share byte-identical README content; eight of these also share byte-identical README-EXTENDED content.
- Recorded initial high-priority concerns: client-asserted payment settlement, mock wallet/node behavior, unverified bridge relayer release, simulator-to-confirmed state transitions, mock airdrop claim hashes, and mobile app trade-execution/fallback-sizing risks.
- Corrected the LiMeiHua source repository links in the central README to point to the actual `kanutsanan1988` owner account.
- Added the account inventory, initial development plan, and static code review findings under `research/repository-audits/`.
- **Access limitation:** connected GitHub permissions report `push=false` for sampled upstream source repositories; the central research repository has `push=true`. No upstream source code was changed.
- **Validation boundary:** no dependency installation, automated tests, live transaction, or live broker order was executed. Static findings are preliminary and require full review.
- Ran recursive Git tree inventories for all 12 repositories; all 12 tree responses were complete (`truncated=false`). Recorded pinned tree SHAs, entry counts, code-like file counts, and test-file signals in `research/repository-audits/RECURSIVE_SOURCE_TREE_INVENTORY.md`.
- First tree scan found the largest code/research footprint in the Forex/Pytron repository (2,103 tree entries), and comparatively small Express demo-style repos for several wallet/node/gateway/airdrop projects. The Create Taproot Assets and Atomic Swap apps have larger TypeScript UI/service structures.


## Entry template
### YYYY-MM-DD — Title
- **Question/decision:**
- **Evidence reviewed:**
- **Method/environment:**
- **Result:**
- **Limitations/risks:**
- **Next action:**
- **Related issues/PRs/commits:**
