# Research Workstreams

**This directory is the home for all research lanes in this repository.** Add subfolders here rather than creating separate GitHub repositories for individual topics. A new repository should only be considered if the owner explicitly asks for one.

## Directory structure

- `architecture/` — system maps, domain models, API and event contracts.
- `security/` — threat models, security reviews, key management, incident response.
- `bitcoin-lightning/` — Bitcoin, Taproot Assets, Lightning, nodes, wallets, liquidity.
- `payments-custody/` — payment gateways, wallets, custody, settlement, reconciliation.
- `digital-assets-interoperability/` — issuance, registries, bridges, atomic swaps, distribution.
- `forex-markets/` — Forex data, broker adapters, trading hours, contract semantics.
- `multi-asset-markets/` — crypto, equities, bonds, commodities, precious metals, derivatives.
- `quant-trading-risk/` — backtesting, execution, portfolio analysis, risk controls.
- `ai-agents/` — research agents, multi-agent workflows, model evaluation, permissions.
- `repository-audits/` — source audits, dependency inventories, license reviews, reproducibility checks.

## Account-wide source audit

- [GitHub account repository inventory](repository-audits/ACCOUNT_REPOSITORY_INVENTORY.md) — 12 public repositories discovered under `kanutsanan1988` and first-pass structure/access notes.
- [Initial source review and development plan](repository-audits/INITIAL_SOURCE_REVIEW_AND_DEVELOPMENT_PLAN.md) — staged audit and development sequence.
- [Static code review findings](repository-audits/STATIC_CODE_REVIEW_FINDINGS.md) — initial code-level findings and production release blockers.
- [Recursive source tree inventory](repository-audits/RECURSIVE_SOURCE_TREE_INVENTORY.md) — pinned commit SHAs, file counts, language signals, and test-file discovery across all 12 repositories.

## Working rules

1. Create a subfolder when a research lane has enough material to justify it.
2. Keep related research, experiment records, code prototypes, diagrams, and reports together.
3. Cross-link work that spans multiple lanes; do not duplicate the same canonical report in several places.
4. Use issues and branches within this repository for coordination and parallel work.
5. Do not imply implementation or validation merely because a folder exists.
6. Record evidence, versions, data rights, limitations, and next steps.
