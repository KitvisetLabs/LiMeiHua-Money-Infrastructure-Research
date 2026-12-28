# LiMeiHua Money Infrastructure Research

**An open, public research workspace for financial infrastructure, digital assets, and multi-asset trading systems.**

Repository: [KitvisetLabs/LiMeiHua-Money-Infrastructure-Research](https://github.com/KitvisetLabs/LiMeiHua-Money-Infrastructure-Research)

## Mission

Build one open knowledge base and collaborative research environment for designing, studying, prototyping, testing, and documenting infrastructure and tools used to move, hold, issue, exchange, analyze, and trade financial assets.

**All research workstreams belong inside this repository as subfolders by default. Do not create separate repositories for individual research topics, components, or related project investigations unless the repository owner explicitly requests it.** Existing external repositories may be studied and linked as source projects, but their research reports, audit results, architecture maps, experiments, and integration plans should be documented here.

The repository is open for people and AI-assisted research contributors across the internet. It is not limited to Bitcoin, Lightning, a single asset class, chain, vendor, broker, exchange, or trading platform.

## Research scope

- **Financial infrastructure:** payment rails, wallets, custody models, settlement, clearing, payment gateways, financial APIs, identity and access, security, and operational resilience.
- **Bitcoin and Lightning:** Bitcoin integrations, Taproot, Taproot Assets, Lightning nodes and wallets, invoices, liquidity, routing, and channel operations.
- **Digital assets:** token issuance and lifecycle, tokenization, registries, exchanges, bridges, cross-chain interoperability, atomic swaps, and distribution.
- **Multi-asset markets:** Forex, cryptocurrencies, stocks/equities, bonds, funds, indices, commodities, precious metals, futures, options, swaps, and other derivatives.
- **Trading systems:** market-data pipelines, broker/exchange adapters, order management, execution engines, algorithmic and quantitative research, portfolio construction, risk controls, and reporting.
- **AI and automation:** AI research agents, multi-agent collaboration, strategy assistants, automated workflows, model evaluation, and human-in-the-loop controls.
- **Research methods:** market microstructure, economics, security analysis, simulations, reproducible experiments, backtesting, paper trading, and controlled operational evaluation.

## Related projects to investigate

These are external source repositories and research inputs, not separate repositories to create for this initiative. Their README descriptions do not prove that features are implemented, integrated, secure, or production-ready. Each must be reviewed separately, with findings recorded in this repository. See [the account repository inventory](research/repository-audits/ACCOUNT_REPOSITORY_INVENTORY.md) and [initial source review and development plan](research/repository-audits/INITIAL_SOURCE_REVIEW_AND_DEVELOPMENT_PLAN.md).

### LiMeiHua financial infrastructure
- [LiMeiHua Taproot Payment Gateway](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Payment-Gateway)
- [LiMeiHua Create Taproot Assets WP Plugin](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets-WP-Plugin)
- [LiMeiHua Lightning Wallet](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet)
- [LiMeiHua Lightning Node](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Node)
- [LiMeiHua Lightning Wallet in World App](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet-in-WorldApp)
- [LiMeiHua Taproot All Bridge](https://github.com/kanutsanan1988/LiMeiHua-Taproot-All-Bridge)
- [LiMeiHua Lightning Exchange Atomic Swap](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Exchange-Atomic-Swap)
- [LiMeiHua Taproot Airdrop in World App](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-in-WorldApp)
- [LiMeiHua Taproot Airdrop Zone](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-Zone)
- [LiMeiHua Create Taproot Assets](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets)

### Forex and trading applications
- [Forex Auto Trading MetaAPI Skill for OpenClaw](https://github.com/kanutsanan1988/Forex-Auto-Trading-MetaAPI-Skill-for-OpenClaw-by-Kanutsanan-Pongpanna)
- [KanutsananFX Application](https://github.com/kanutsanan1988/KanutsananFX-Application)

## Principles

1. **Open participation:** anyone may study public materials, propose questions, create research branches, submit experiments, and contribute improvements.
2. **Evidence over claims:** distinguish proposed designs, documented code, locally tested behavior, independently reproduced results, and production operation.
3. **Reproducibility:** record assumptions, versions, data provenance, configurations, methods, metrics, and limitations.
4. **Security and user protection:** threat-model financial flows, protect keys and credentials, minimize privileges, and document failure modes.
5. **No guaranteed returns:** backtests and research are not promises of future performance. Account for fees, spread, slippage, liquidity, bias, and overfitting.
6. **Interoperability:** prefer documented interfaces, modular components, and replaceable providers where practical.
7. **Respect licenses and rights:** preserve upstream licenses and comply with SDK, exchange, broker, data, and third-party terms.
8. **Human accountability:** AI-generated contributions must be reviewable; consequential financial actions require explicit authorization and safeguards.

## Repository map

- [RESEARCH_CHARTER.md](RESEARCH_CHARTER.md) — mission, scope, principles, collaboration model.
- [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md) — staged priorities and parallel workstreams.
- [RESEARCH_LOG.md](RESEARCH_LOG.md) — dated decisions, evidence, and progress.
- [CONTRIBUTING.md](CONTRIBUTING.md) — how people and AI contributors can participate.
- [OPEN_RESEARCH_QUESTIONS.md](OPEN_RESEARCH_QUESTIONS.md) — unresolved questions and experiments.
- [research/](research/) — all research workstreams, reports, architecture notes, source audits, and technical reviews.

## How to participate

1. Read the charter and contribution guide.
2. Choose an existing research subfolder or propose a new one inside `research/`.
3. Open a focused issue or create a research branch in this same repository.
4. Document hypothesis, method, evidence, results, and limitations.
5. Submit a pull request and link related work so parallel research lanes can be integrated.

## Research status

This repository is an open research initiative. Unless a result includes reproducible evidence, treat it as a proposal or unverified claim—not a production guarantee, investment recommendation, or security certification.

## License

New original project-owned work may be released under Apache License 2.0 where explicitly applicable. Third-party code, SDKs, datasets, market data, trademarks, and other assets retain their own terms. See [LICENSE](LICENSE) and relevant upstream notices.
