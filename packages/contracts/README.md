# Shared Contracts

Initial shared TypeScript contracts for the LiMeiHua financial-infrastructure workspace.

## Modules
- `src/operation.ts`: operation kinds, lifecycle states, integer-string asset amounts, and settlement-evidence checks.
- `src/execution-policy.ts`: environment-specific side-effect policy, mandatory human approval and hard amount cap for production, and integer-safe limit checks.
- `src/providers.ts`: initial provider interfaces for payment, Lightning, Taproot Assets, bridge, and broker adapters.
- `src/*.test.ts`: unit tests for amount validation, lifecycle rules, confirmation evidence, and execution policy.

## Validation
From the repository root:
```bash
npm install
npm run typecheck
npm test
```

GitHub Actions runs type checking and unit tests on pushes and pull requests to `main`.

## Important limitations
These are domain contracts, not a production payment engine, ledger, custody system, or provider integration. A typed interface does not verify a transaction. Provider adapters must authenticate provider responses and independently verify settlement/proofs. Production side effects must remain disabled until the full release gates are satisfied.
