# Financial Research Taxonomy

Use this taxonomy to organize all work under this repository. Research areas are connected; cross-link work rather than duplicating it.

| ID | Research domain | Core subjects | Main dependencies |
|---|---|---|---|
| F01 | Monetary systems and economic design | money, units of account, issuance, monetary policy, incentives | F02, F03, F12 |
| F02 | Financial primitives and ledger | accounts, balances, double-entry, events, reconciliation | F03-F09 |
| F03 | Payment rails and settlement | invoices, routing, clearing, finality, refunds | F04-F08 |
| F04 | Bitcoin and Taproot | Bitcoin transactions, Taproot, proofs, fees, finality | F05-F08 |
| F05 | Taproot Assets and tokenization | issuance, supply, proofs, transfer, redemption | F02-F08 |
| F06 | Lightning infrastructure | nodes, channels, liquidity, routing, invoices | F03, F07 |
| F07 | Wallets and custody | key management, signing, recovery, access, UX | F03-F06, F09 |
| F08 | Merchant and payment gateway systems | merchant APIs, billing, webhooks, refunds, accounting | F02, F03, F06, F07 |
| F09 | Exchange, bridge, and atomic swap | pricing, conversion, cross-chain, escrow, HTLCs | F02-F07, F10 |
| F10 | Liquidity and market structure | order books, AMMs, market making, spreads, depth | F09, F11 |
| F11 | Multi-asset trading and investment research | FX, crypto, equities, fixed income, commodities, derivatives | F02, F10, F13 |
| F12 | Open economy and service marketplaces | host economy, provider pricing, revenue sharing, reputation | F01-F03, F08, F14 |
| F13 | Quantitative and AI-assisted systems | data, backtesting, execution, agents, risk | F11, F14 |
| F14 | Identity, privacy, security, and governance | proofs, Sybil resistance, authorization, audit, dispute | all domains |
| F15 | Interoperability and system operations | APIs, adapters, portability, observability, resilience | all domains |

## Required cross-cutting dimensions

Every research area must examine:
- Security and threat model.
- Economic incentives and possible adversarial behavior.
- Privacy and data minimization.
- Legal and regulatory uncertainty by jurisdiction.
- User experience and accessibility.
- Operational failure, recovery, and continuity.
- Interoperability and portability.
- Cost, latency, throughput, and scalability.
- Environmental and infrastructure costs where material.
- Evidence quality and reproducibility.

## Suggested folder layout

```text
research/
  financial-concepts/
  monetary-systems/
  ledger-and-accounting/
  payment-settlement/
  bitcoin-taproot/
  taproot-assets/
  lightning/
  wallets-custody/
  merchant-gateway/
  exchange-bridge-atomic-swap/
  liquidity-market-structure/
  multi-asset-trading/
  quantitative-ai/
  open-economy-marketplaces/
  identity-privacy-security/
  interoperability-operations/
  legal-compliance-jurisdictions/
  datasets-and-benchmarks/
  experiments/
  repository-audits/
```

The taxonomy is a research filing system, not a mandate to split the GitHub repository. Keep all work inside this central repository unless the owner explicitly changes that rule.
