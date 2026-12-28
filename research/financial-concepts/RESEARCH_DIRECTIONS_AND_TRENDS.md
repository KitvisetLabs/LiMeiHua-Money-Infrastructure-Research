# Research Directions and Candidate Trends

This roadmap translates the historical concept register into questions and research hypotheses. Trend labels are **areas to investigate**, not predictions or claims of certainty. Contributors must attach dated evidence and compare alternatives.

## Horizon 1 — Foundations and verifiable financial operations (now to 12 months)

### D1. Reliable payment and settlement
Study end-to-end flows from invoice creation through authorization, network/provider submission, independent settlement verification, ledger posting, refund/reversal, and reconciliation.

Questions:
- What evidence is sufficient to mark Bitcoin, Lightning, or provider payments as settled?
- How should idempotency, duplicate callbacks, timeouts, retries, and reorgs work?
- Can a common operation lifecycle represent on-chain, off-chain, and traditional payment rails without hiding important differences?

### D2. Wallet custody and user control
Compare self-custody, hosted wallets, delegated signing, multisig/shared control, and recovery models. Measure usability and loss/security trade-offs.

### D3. Taproot Assets lifecycle
Research asset issuance, proof creation and transport, transfer, supply tracking, backup, redemption, and independent verification.

### D4. Lightning node and liquidity operations
Measure routing success, channel balance constraints, fees, uptime, liquidity management, and failure recovery under repeatable workloads.

### D5. Financial ledger and accounting integrity
Define a ledger model that can reconcile multiple networks and providers while preserving asset-specific units, transaction provenance, and audit history.

### D6. Safety baseline for existing source projects
Replace demo assumptions with provider-backed verification, authorization, persistence, idempotency, rate limits, and strict separation of simulation from real execution.

## Horizon 2 — Interoperable markets and open service economy (1 to 3 years)

### D7. Exchange, bridge, and atomic swap safety
Compare custodial, federated, liquidity-provider, HTLC, adaptor-signature, and proof-based approaches. Quantify trust assumptions, capital lockup, failure recovery, and user complexity.

### D8. Multi-asset market connectivity
Build normalized instrument, market-data, order, execution, and portfolio models across FX, digital assets, equities, bonds, commodities, and derivatives. Compare broker and exchange provider dependence.

### D9. Host-to-host economy and flexible pricing
Model independent hosts setting service terms, offering infrastructure, sharing revenue, and competing for users. Study discoverability, portability, reputation, escrow, dispute resolution, and concentration risk without imposing a universal central fee.

### D10. Identity, eligibility, and privacy-preserving distribution
Research World App/World ID and alternative identity or eligibility systems, focusing on proof verification, uniqueness, privacy, exclusion risks, and appeal mechanisms.

### D11. AI-assisted financial operations
Evaluate agents for research, reconciliation assistance, monitoring, data analysis, and controlled execution support. Establish permissions, auditability, model evaluation, and human approval requirements.

## Horizon 3 — Long-term research frontiers (3+ years)

These are exploratory research themes; they are not commitments to deploy:
- Cross-network settlement abstractions that preserve each protocol's distinct trust and finality model.
- More portable identity, wallet, reputation, and financial history with user-controlled disclosure.
- Federated liquidity and service discovery across independent providers.
- Privacy-preserving audit and compliance evidence.
- Formal verification of critical financial state machines and smart-contract flows.
- AI-assisted market research with measurable uncertainty, provenance, and bounded permissions.
- Resilient infrastructure that can continue operating through provider outages and regional disruptions.
- Interoperable financial primitives for new asset types and programmable claims.

## Trend watchlist

Contributors should monitor and periodically review:
1. Bitcoin and Lightning protocol changes and operational tooling.
2. Taproot Assets implementation maturity and proof ecosystem.
3. Stable-value digital assets and fiat on/off-ramp infrastructure.
4. Tokenization of real-world and financial assets.
5. Atomic swap and cross-chain security research.
6. Self-custody, smart accounts, threshold signing, and recovery methods.
7. Privacy-preserving identity and Sybil-resistance techniques.
8. Exchange/broker API changes and market-data quality.
9. AI agents, tool security, model reliability, and governance.
10. Regulatory and licensing changes affecting custody, payments, exchanges, and automated trading.

## Prioritization rubric

Score each proposal from 1–5 on:
- User and ecosystem value.
- Security or loss-prevention impact.
- Relevance to the owner's established concepts.
- Evidence availability and testability.
- Interoperability benefit.
- Feasibility and cost.
- Legal/regulatory complexity (high complexity requires earlier legal research, not automatic exclusion).

Prioritize foundational safety and settlement correctness before adding more financial side effects or speculative features.
