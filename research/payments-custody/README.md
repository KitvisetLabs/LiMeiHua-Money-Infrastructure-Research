# payments-custody

Financial payment and custody research: payment gateways, invoices, wallet models, custody, settlement, reconciliation, refunds, and financial APIs.

## Research record

Add focused reports and experiments here. Each contribution should state its question, scope, evidence sources, method, environment and versions, results, limitations, security and licensing considerations, and next steps. Link related work in other research lanes rather than duplicating canonical reports.

No implementation, integration, security, or production-readiness claim is implied by the existence of this folder.

## Current research handoff

- [LMH-LEDGER-R01: synthetic journal and reconciliation reference](ledger-v1/README.md) — eight executable research vectors. Start here for R02 durable journal/concurrency implementation; this is not a persistent ledger or real-funds integration.

- [LMH-LEDGER-R02](ledger-v2/README.md) — scoped transactional SQLite synthetic tests; explicit read-only local evidence and CI file/concurrency tests; R03 handoff.

- [LMH-LEDGER-R03](ledger-v2/RECOVERY_R03_2026-12-29.md) — synthetic process and redelivery tests; actual provider/release proof remains blocked.
