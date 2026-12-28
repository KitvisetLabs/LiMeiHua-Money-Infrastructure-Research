# Open Financial Research Questions

Each question may become an independent research lane. A contributor should state a hypothesis, method, evidence, and limitations.

## Money, ledger, and accounting
- What common ledger model can represent Bitcoin UTXOs, Lightning balances, Taproot Assets, fiat accounts, and broker positions without pretending they share identical settlement semantics?
- How should asset identifiers, decimal precision, fees, exchange rates, and rounding be represented?
- How can every balance be reconciled to verifiable source events?
- What is the correct treatment of pending, failed, expired, reversed, refunded, and disputed operations?

## Payment systems
- Which payment rails should be supported first, and how should routing fallback be chosen?
- How should merchants handle partial payments, overpayments, underpayments, expirations, refunds, and chargebacks?
- What webhook signing, event ordering, deduplication, and retry strategy is robust under provider outages?
- What evidence should be retained for audit without collecting unnecessary personal data?

## Bitcoin, Taproot Assets, and Lightning
- Which confirmations/finality thresholds are appropriate for different risk levels?
- How should Taproot Asset proofs be backed up, transported, verified, and recovered?
- How should Lightning liquidity be forecast, priced, rebalanced, and monitored?
- What operational design best balances self-hosted nodes with hosted infrastructure?

## Custody and identity
- Which custody models best balance user control, recovery, usability, and institutional requirements?
- Can wallet recovery be made resilient without creating a new centralized recovery authority?
- How should World ID or other identity proofs be verified while minimizing personal data?
- How should Sybil resistance, accessibility, false rejection, and appeal be evaluated?

## Exchange, bridge, and swaps
- Which cross-network designs minimize trust and user complexity?
- How should bridge deposits and releases be tied together to prevent replay, double release, or mismatched assets?
- Which atomic-swap protocols are practical for the target networks and assets?
- How should refunds and timeouts behave during chain reorganizations or one-sided counterparty failure?
- How should exchange prices, liquidity, slippage, and fees be disclosed?

## Open economy and service marketplaces
- How can hosts publish service offers, pricing, capacity, and terms in a comparable format?
- What reputation systems resist manipulation while allowing users to leave a provider?
- How can disputes and escrow be handled without introducing a compulsory central arbiter?
- Which revenue-sharing mechanisms preserve local autonomy while making calculations transparent?
- What prevents a small number of infrastructure hosts from becoming unavoidable bottlenecks?

## Multi-asset trading and quantitative research
- What normalized market-data model can support FX, crypto, equities, bonds, commodities, and derivatives?
- How should data quality, stale prices, market closures, corporate actions, and contract rolls be handled?
- Which backtesting controls reduce look-ahead bias, survivorship bias, overfitting, and unrealistic fills?
- How should leverage, margin, counterparty exposure, liquidity, and correlated drawdowns be measured?
- What risk limits should be enforced outside the strategy or AI agent?

## AI and automation
- Which financial tasks can AI perform safely as read-only analysis?
- How should tool permissions, human approvals, and emergency stops be designed?
- How can agents cite data provenance and communicate uncertainty?
- How should prompt injection, malicious market data, credential leakage, and model drift be tested?

## Governance, law, and deployment
- Which functions trigger licensing, custody, money transmission, securities, commodities, derivatives, privacy, or consumer-protection obligations in each target jurisdiction?
- What governance can coordinate interoperability without centralizing control over independent hosts?
- What minimum disclosures and user protections are needed for each service category?
- What are the exit, portability, data export, and service-continuity guarantees?
