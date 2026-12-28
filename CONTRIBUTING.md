# Contributing

Everyone may study the public repository, propose questions, and submit contributions. **All research lanes should live as subfolders within this repository by default; do not create a separate repository for a topic or component unless the repository owner explicitly requests it.** Contributions must respect platform rules, applicable law, third-party rights, and this guide.

## Ways to contribute
- Literature reviews, architecture notes, protocol analysis, threat models, and security reviews.
- Repository/source audits, dependency and license inventories.
- Reproducible experiments, simulations, test plans, prototypes, adapters, and documentation.
- Independent reproduction, criticism, negative results, and failure analysis.

## Before starting
1. Search existing issues and research notes.
2. Open an issue for substantial work and state the question, scope, and expected evidence.
3. Work in a focused branch of this repository, such as `research/market-data-normalization` or `security/payment-verification`.
4. Put durable research outputs in the appropriate `research/<workstream>/` subfolder.
5. Keep parallel research lanes modular and link shared assumptions and interfaces.

## Research checklist
- [ ] Question, hypothesis, date, and contributor handle.
- [ ] Scope, assumptions, exclusions, and related work.
- [ ] Method, environment, software versions, and configuration.
- [ ] Data source, provenance, permissions, and known bias.
- [ ] Results, metrics, baseline, and actual tests performed.
- [ ] Limitations, failures, risks, and reproduction steps.
- [ ] Follow-up questions and related workstreams.

## Code checklist
- Add appropriate tests and document dependencies.
- Never commit private keys, seed phrases, passwords, API secrets, or personal financial data.
- Default to sandbox, testnet, and paper-trading environments.
- Make financial side effects explicit; do not silently enable live orders or transfers.
- Include validation, idempotency, auditability, and failure handling where relevant.
- Do not claim security certification or production readiness without evidence.

## AI-assisted work
AI may assist with research, code, and documentation. Contributors remain responsible for verifying sources, licenses, implementation claims, test results, and security. Never invent test results or present generated content as independently verified. Disclose material AI assistance when relevant.

## Pull requests
Explain the problem, link the issue, summarize changes and tests actually run, and identify risks, breaking changes, and licensing implications.

## Sensitive information and third-party rights
Do not publish credentials, private financial records, exploitable vulnerability details, proprietary market data, or restricted SDK material. Preserve upstream notices and comply with applicable licenses and data terms.


## Financial research work

Before opening a new financial research lane, review the [historical concept register](research/financial-concepts/HISTORICAL_CONCEPT_REGISTER.md) and [research taxonomy](research/financial-concepts/RESEARCH_TAXONOMY.md). Use the [contributor research template](research/financial-concepts/CONTRIBUTOR_RESEARCH_TEMPLATE.md) so independent contributors report methods, evidence, limitations, and follow-up questions in a consistent format.
