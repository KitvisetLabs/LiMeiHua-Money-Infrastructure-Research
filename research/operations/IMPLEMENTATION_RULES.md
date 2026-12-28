# Implementation Rules

1. Work in small, reviewable commits on the main project repository; use feature branches/PRs for risky changes.
2. Before editing an imported snapshot, compare it to its recorded upstream tree and blob SHAs. Keep original provenance; implement changes in owned integration packages where possible.
3. Do not claim a build or test passed unless the exact command was run and the output recorded.
4. Every provider adapter must have fake/test fixtures and a real sandbox/testnet integration test where available.
5. Production mode must fail closed if credentials, node sync, provider verification, policy approval, or risk checks are missing.
6. Never trust a client-supplied balance, amount paid, transaction ID, wallet address ownership, identity proof, or order fill as authoritative without verification.
7. Every externally visible financial effect needs idempotency, audit evidence, retry/reconciliation behavior, and duplicate handling.
8. Keep secrets, seed phrases, private keys, API tokens, and personal customer data out of Git history.
9. AI-generated code must be reviewed, tested, and checked for license compatibility; generated code is not self-validating.
10. Record status, blockers, exact evidence, and next steps in COMPLETION_STATUS.md and RESEARCH_LOG.md.
11. Do not activate real-money flows, live broker orders, or production deployments without the owner's explicit authorization and required independent/legal reviews.
