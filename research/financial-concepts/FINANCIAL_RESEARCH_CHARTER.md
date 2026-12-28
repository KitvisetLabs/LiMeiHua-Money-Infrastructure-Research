# LiMeiHua Financial Research Charter

## 1. Vision

Research and develop an open, interoperable financial infrastructure that can issue, represent, hold, transfer, pay, exchange, settle, account for, and analyze multiple forms of value. The system is intended to connect digital-asset protocols and conventional financial markets while allowing independent participants to build and operate services.

The project owner described LiMeiHua Money Infrastructure as a unified financial-infrastructure concept covering asset issuance and management, custody wallets, transfer and payment, exchange, and interoperability using Bitcoin, Taproot Assets, and Lightning. The broader research workspace also includes tools for trading multiple financial asset classes.

## 2. Economic and governance philosophy

The previously accepted direction is an open, decentralized economy:
- Avoid a single mandatory central authority controlling all participants.
- Allow independent hosts and service providers to set their own service terms and prices.
- Allow participants to provide, consume, buy, sell, develop, host, and exchange services.
- Support user choice and the ability to move between providers.
- Avoid imposing one universal platform fee or a compulsory central revenue-sharing rate.
- Research transparent revenue-sharing mechanisms while allowing local commercial terms.
- Support multiple payment channels, including fiat and digital-asset payment methods.

This is a design philosophy to investigate, not a claim that decentralization automatically guarantees fairness, security, legal compliance, or resilience.

## 3. Research mission

Create an enduring public knowledge base where people worldwide can:
- Study financial protocols, economics, security, and market systems.
- Reproduce experiments and challenge assumptions.
- Build independent implementations and provider adapters.
- Compare centralized, federated, and decentralized architectures.
- Share research, datasets, tools, and evaluation methods subject to rights and privacy constraints.
- Extend the system without requiring permission from a single technical gatekeeper, while respecting security, licensing, and applicable law.

## 4. Research boundaries

The project studies Bitcoin and digital-asset infrastructure as well as traditional finance and multi-asset trading. It does not assume one chain, currency, broker, exchange, wallet, identity provider, or AI model will dominate.

The research does not promise investment returns, financial inclusion outcomes, privacy guarantees, or censorship resistance without evidence. It does not provide a license to operate regulated financial services. Legal, compliance, tax, consumer-protection, and jurisdictional questions must be researched for each deployment.

## 5. Safety and trust principles

1. **Evidence before status:** distinguish concept, prototype, simulation, testnet, independent test, and production operation.
2. **No fake settlement:** a client assertion, generated hash, API acceptance, or broadcast alone is not confirmation of settlement.
3. **Keys and custody:** document threat models, signing authority, recovery, key rotation, and loss scenarios.
4. **Least privilege:** AI agents, hosts, plugins, and service providers receive only the permissions required.
5. **Risk separation:** research, backtesting, paper trading, testnet, and live financial execution must be separate modes.
6. **Reproducibility:** preserve code version, data provenance, environment, assumptions, fees, slippage, and negative results.
7. **Open but responsible:** openness does not override privacy, licensing, security disclosure, or legal duties.
8. **Human accountability:** consequential financial actions need clear authorization, audit trails, and an accountable operator.

## 6. Architecture principles to investigate

- Modular services and documented provider interfaces.
- Interoperability and replaceable service providers.
- Common financial-operation identifiers, lifecycle states, and audit events.
- Integer or fixed-precision monetary representation.
- Idempotent operations and reliable reconciliation.
- Clear separation of custody, payment initiation, settlement verification, and ledger accounting.
- Configurable trust assumptions and explicit trust boundaries.
- Resilience under provider outages, network partitions, chain reorganizations, liquidity shortages, and counterparty failure.

## 7. What success means

Success is not simply a large number of features. It means that independent researchers can understand the design, reproduce claims, compare alternatives, identify limitations, and build interoperable implementations with transparent risks and measurable outcomes.
