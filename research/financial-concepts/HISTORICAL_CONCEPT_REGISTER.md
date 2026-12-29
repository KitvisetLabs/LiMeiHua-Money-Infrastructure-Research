# Historical Financial Concept Register

This register preserves the project owner's previously discussed intentions. Each item is labelled so contributors do not mistake an idea for a completed feature.

## A. Unified financial infrastructure

**Owner-established concept.** LiMeiHua Money Infrastructure is intended as a unified infrastructure for asset issuance and management, custody wallets, transfers/payments, exchange, and interoperability, initially centered on Bitcoin, Taproot Assets, and Lightning, while remaining open to additional financial assets and providers.

Research implications:
- Define common asset, account, payment, transfer, settlement, and ledger abstractions.
- Compare custody and non-custodial models.
- Identify which functions are protocol-native and which require trusted services.
- Specify how traditional payment rails and digital-asset networks interoperate.

## B. Decentralized and open economic model

**Owner-established concept.** The owner accepted a decentralized/open-economy direction with no single mandatory central authority. Hosts and providers can set their own service terms, prices, and revenue arrangements. Users should be able to choose and migrate between providers.

Related accepted ideas:
- Host-to-host economic activity.
- Multiple payment channels, including fiat and digital payments.
- Wallets, billing, and service marketplaces.
- Transparent but flexible revenue sharing, without one mandatory central percentage.
- No universal platform fee or monopoly imposed by the system.

Research implications:
- Compare federated, peer-to-peer, and multi-host governance.
- Study discovery, reputation, escrow, dispute resolution, portability, and provider exit.
- Model incentives and the trade-off between autonomy and consistent user protection.
- Investigate how a service marketplace can prevent fraud and concentration without centralizing control.

## C. Bitcoin, Taproot Assets, and Lightning

**Owner-established concept.** These protocols form a key initial technical foundation.

Topics:
- Bitcoin settlement and transaction verification.
- Taproot and Taproot Assets issuance, proof, transfer, and asset lifecycle.
- Lightning invoices, payments, routing, channels, liquidity, and node operations.
- Wallet integration and merchant payment flows.
- Interoperability between on-chain and off-chain payment paths.

Research implications:
- Define finality and confirmation policy for each protocol.
- Measure fees, latency, liquidity requirements, failure rates, and recovery behavior.
- Study proof transport, backup, recovery, and asset portability.
- Compare node operation and hosted-provider trust assumptions.

## D. Wallets, custody, and payment gateway

**Owner-established concept, reflected in the source projects.** The ecosystem includes Lightning wallets, a node, a payment gateway, a WordPress Taproot Assets plugin, and a wallet integration for World App.

Research implications:
- Separate wallet UX, key custody, signing, payment routing, settlement verification, and accounting.
- Compare self-custody, hosted custody, shared control, and delegated signing.
- Research merchant APIs, invoices, refunds, webhooks, idempotency, and reconciliation.
- Define safe failure behavior when nodes or providers are unavailable.

## E. Asset issuance, exchange, bridge, and atomic swap

**Owner-established concept, reflected in the source projects.** The research portfolio includes Taproot Assets creation, cross-network bridge work, and Lightning exchange/atomic-swap work.

Research implications:
- Model asset metadata, issuance authority, supply controls, proof verification, and redemption.
- Compare custodial exchange, non-custodial swap, and brokered exchange.
- Research cross-chain verification, finality, replay protection, and double-release prevention.
- Specify hashlocks, timelocks, refund paths, counterparty failure, and chain-reorganization handling before implementing atomic swaps.

## F. Airdrops and World App

**Owner-established concept, reflected in the source projects.** Airdrop distribution and World App integration are part of the research portfolio.

Research implications:
- Verify identity or eligibility proofs using the relevant official protocols.
- Study nullifier uniqueness, sybil resistance, privacy, user consent, and fair distribution.
- Separate eligibility decisions from transaction signing and settlement.
- Research claim windows, expired claims, disputes, and unclaimed asset treatment.

## G. Multi-asset markets and trading tools

**Owner-established concept.** The research scope includes Forex, cryptocurrencies, equities, bonds, commodities, precious metals, indices, futures, options, and other derivatives, as well as trading infrastructure.

Related project work includes MetaAPI/MT5, a Forex application, and an automated trading skill/engine.

Research implications:
- Normalize market data and instrument metadata across providers.
- Compare broker/exchange APIs, order types, execution quality, and market microstructure.
- Research portfolio construction, position sizing, leverage, margin, drawdown, liquidity, and risk limits.
- Evaluate algorithmic and quantitative strategies with realistic fees, spreads, slippage, and execution constraints.
- Keep paper/live environments distinct and require explicit authorization for live orders.

## H. AI-assisted financial research and automation

**Owner-established concept within the research portfolio.** AI agents and automated workflows are included as research and development tools.

Research implications:
- Use AI for research assistance, data analysis, monitoring, strategy evaluation, and operational support.
- Measure hallucination, data leakage, model drift, prompt injection, and tool-permission risks.
- Keep high-impact actions behind policy controls and human approval.
- Ensure agents cannot obtain unrestricted custody keys or broker credentials by default.

## I. What is not yet decided

The following are open design choices, not settled owner requirements:
- The exact legal entity, jurisdiction, licensing model, and compliance structure.
- The final custody default and recovery model.
- Whether a shared native token or universal unit of account is needed.
- The exact consensus, governance, dispute-resolution, and reputation mechanisms.
- Which fiat rails, banks, payment processors, exchanges, brokers, and identity providers to support first.
- Whether bridge liquidity is pooled, market-made, provider-specific, or user-supplied.
- A single fee schedule or fixed revenue-sharing percentage. The prior direction explicitly favors flexible provider-set terms over one compulsory central rate.
- Production deployment architecture, service-level targets, and supported jurisdictions.

## Provenance note

This document is a structured synthesis of accessible prior conversation context and the named LiMeiHua project portfolio. It should be extended when older conversation records or source documents reveal additional explicit owner decisions. Do not attribute an unconfirmed design choice to the owner.

## Source reconciliation supplement — 2026-12-29
The later owner-intent re-audit found original source LM-006 explicitly connects the core Bitcoin/Taproot Assets/Lightning architecture to UBI for verified humans through World App, the integration of nine named components, accessible multilingual GUI and documentation, portability and independently reusable code. [LMH-SCOPE-R01](OWNER_INTENT_AND_HANDOFF_2026-12-29.md) records exact pinned source locators and the broader trading relationship. Treat this as preserved owner intent and open research, not proof of funding, a working product or authorization for live operations.
