# Static Code Review — First Findings

**Review date:** 2026-12-28  
**Review type:** read-only static inspection of selected source files on each repository's default branch.  
**Not performed:** dependency installation, test execution, dynamic testing, chain simulation, penetration testing, or live financial validation.

## Executive result

The source repositories contain a mix of demo/simulator implementations and components that call real external services. Several payment and asset workflows currently mark transactions as paid/confirmed without independent chain or provider verification. These findings are release blockers for any real-money, mainnet, or production deployment until fixed and tested.

## Findings

### F-001 — Payment Gateway accepts client-submitted payment records as paid

- **Severity:** Critical for production payment use.
- **Source:** [backend/server.js](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Payment-Gateway/blob/master/backend/server.js#L198-L260), [helper functions](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Payment-Gateway/blob/master/backend/server.js#L438-L470).
- **Evidence:** `/api/payments/record` accepts `invoiceId`, `txHash`, and `amount` from the request body, adds the payment to an in-memory invoice, and marks the invoice paid when the supplied amounts reach the invoice total. No transaction lookup or confirmation verification is present in this route. The payment address helper constructs an address-like string using `Math.random()`; webhook delivery is a console simulation.
- **Additional concern:** CORS is enabled without an origin restriction in the inspected server setup; a merchant API key is generated at registration, but the inspected invoice/payment routes do not authenticate it.
- **Required remediation:** use a persistent store, authenticated merchant-scoped APIs, provider/node callbacks or verified chain queries, strict amount/currency matching, confirmation policy, idempotency keys, replay protection, and real webhook signing/retry/SSRF controls. Keep simulated payment paths isolated from production mode.

### F-002 — Lightning Wallet backend is a mock wallet, not a Lightning wallet implementation

- **Severity:** Critical if represented as holding or transferring real funds.
- **Source:** [backend/server.js](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Wallet/blob/master/backend/server.js).
- **Evidence:** The service is explicitly labelled `Mock Implementation`; wallet addresses and transaction hashes are random placeholder strings. The receive endpoint credits balances from request-provided values, and the send endpoint records a pending mock transaction rather than invoking a Lightning node. The inspected routes have no user authentication/authorization middleware and use unrestricted CORS.
- **Required remediation:** integrate a real wallet/node API, authenticate every user and wallet owner, enforce balance and payment state transitions server-side, verify inbound payments from node events, and prevent clients from directly asserting credits or settlement.

### F-003 — Lightning Node backend starts with synthetic node identity and in-memory state

- **Severity:** High for operational claims; critical if used to represent a real node.
- **Source:** [backend/server.js](https://github.com/kanutsanan1988/LiMeiHua-Lightning-Node/blob/master/backend/server.js).
- **Evidence:** The inspected initialization labels the database as mock, generates a local node ID, uses a placeholder public key (`02` followed by zeros), sets a fixed testnet label, and stores channels/peers/routes/transactions in process memory. The inspected channel endpoints operate on those in-memory structures.
- **Required remediation:** connect to a real LND/CLN/LND-compatible RPC with narrowly scoped credentials, verify node identity from the daemon, persist operational state, and make all displayed channel/balance information traceable to node RPC responses.

### F-004 — Bridge release depends on a trusted relayer without on-chain proof verification

- **Severity:** Critical for cross-chain asset custody.
- **Source:** [TaprootBridge.sol](https://github.com/kanutsanan1988/LiMeiHua-Taproot-All-Bridge/blob/master/contracts/TaprootBridge.sol#L219-L270), [relayer.js](https://github.com/kanutsanan1988/LiMeiHua-Taproot-All-Bridge/blob/master/backend/relayer.js#L70-L145).
- **Evidence:** `releaseTokens` checks only that the caller is an authorized relayer and that the user's locked balance is sufficient; the `_txHash` parameter is emitted but not validated against a Bitcoin/Taproot proof. The relayer source explicitly describes its monitoring as simulated and leaves proof verification and the actual release call as commented production work.
- **Required remediation:** define and verify cryptographic proof/finality rules, bind each lock to a unique bridge operation and destination asset, prevent duplicate release, add challenge/dispute and timeout/refund rules, and commission an independent smart-contract audit before deployment.

### F-005 — Taproot Assets WordPress plugin can mark simulated minting as confirmed

- **Severity:** Critical for asset issuance integrity.
- **Source:** [class-taproot-api.php](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets-WP-Plugin/blob/main/includes/class-taproot-api.php#L35-L115), [API fallback](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets-WP-Plugin/blob/main/includes/class-taproot-api.php#L250-L340).
- **Evidence:** `call_taproot_api` returns a simulator response when the API URL is unset/default or when the remote request errors. The create flow then records the transaction and token status as `confirmed` without checking that the response represents a real on-chain mint. The inspected remote request includes a JSON content-type header but no Taproot Assets macaroon/auth header.
- **Required remediation:** separate simulator and production modes explicitly; never write `confirmed` for simulated or merely submitted operations; require authenticated tapd access; verify batch state, asset ID, and chain anchor before confirmation; and use WordPress capability checks plus nonce and input validation on every privileged action.

### F-006 — Taproot Assets application uses simulator fallback and fabricates asset identifiers

- **Severity:** Critical for production issuance accounting.
- **Source:** [taprootAssets.ts](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets/blob/main/server/taprootAssets.ts), [routers.ts](https://github.com/kanutsanan1988/LiMeiHua-Create-Taproot-Assets/blob/main/server/routers.ts#L80-L155).
- **Evidence:** If `TAPD_REST_URL` is not configured, `createTaprootService` returns null and the router uses `TaprootAssetsSimulator`. The create route assigns `asset_{token.id}_{Date.now()}` as the asset ID and records the transaction as confirmed immediately after batch finalization. Batch broadcast/submission is not the same as verified on-chain confirmation. The mint-more flow also records confirmed status after finalization without a later chain-state verification step in the inspected route.
- **Required remediation:** make simulator use visible and non-production; persist the actual asset ID returned by tapd; implement pending/broadcast/confirmed/failed states driven by daemon and chain observations; reconcile supply from authoritative asset state; and add idempotent recovery for interrupted batch operations.

### F-007 — Airdrop claim accepts a signature field but records a synthetic transaction hash

- **Severity:** High for claims/distribution accounting.
- **Source:** [backend/server.js](https://github.com/kanutsanan1988/LiMeiHua-Taproot-Airdrop-Zone/blob/master/backend/server.js#L270-L320).
- **Evidence:** The claim route checks that an address and signature are present, checks eligibility and deadline, then marks the recipient claimed and creates a transaction hash using `Math.random()`. No signature verification or actual chain submission appears in the inspected route.
- **Required remediation:** verify a typed, domain-separated wallet signature against the claimed address and nonce; prevent replay; submit through a real distribution adapter; verify the resulting transaction and confirmation; and make claims idempotent under concurrent requests.

### F-008 — KanutsananFX app contains a direct MetaAPI trade execution path and permissive fallback sizing

- **Severity:** High; requires careful separation of advisory UI from order execution.
- **Source:** [metaapi.ts](https://github.com/kanutsanan1988/KanutsananFX-Application/blob/main/app/services/metaapi.ts#L85-L155), [position sizing](https://github.com/kanutsanan1988/KanutsananFX-Application/blob/main/app/services/metaapi.ts#L210-L245), [trade execution](https://github.com/kanutsanan1988/KanutsananFX-Application/blob/main/app/services/metaapi.ts#L310-L360).
- **Evidence:** The service holds the MetaAPI token in its configuration and exposes a method that sends a trade request directly to the account trade endpoint. If account information cannot be fetched during position sizing, it substitutes a synthetic USD 100 balance/equity and continues calculating a lot size. This is unsafe as a basis for live execution.
- **Required remediation:** keep MetaAPI credentials on a trusted backend/secret manager rather than a distributed mobile client; fail closed when account data is unavailable; require explicit user approval and server-side risk checks for every order; enforce max volume, exposure, daily loss, margin, spread, and instrument constraints; and maintain an auditable paper/live permission boundary.

## Cross-repository documentation finding

Nine LiMeiHua repositories share byte-identical `README.md` content (blob SHA `eb9135225343653968448d220cf84f71f9a2b333`); eight of those also share identical `README-EXTENDED.md` content (blob SHA `546362c6a44718e2767507c8b4d776c0935e262b`). This means generic documentation is repeated across projects with materially different code structures. Replace it with repository-specific setup, architecture, implemented-feature, test, and limitation statements after each source audit.

## Recommended release gates

1. All simulated behavior is explicitly labelled and cannot be confused with real settlement or issuance.
2. No endpoint can create a paid/confirmed/claimed state solely from client-submitted claims.
3. All financial operations have authenticated identity, authorization, idempotency, replay protection, and auditable state transitions.
4. Keys and provider credentials are server-side, scoped, rotated, and absent from client bundles and logs.
5. Cross-chain releases require independently verifiable proofs and duplicate-release protection.
6. Tests cover failure, timeout, replay, concurrency, reorg, partial settlement, and recovery paths.
7. Independent security review is completed before mainnet or live-broker operation.

## Evidence boundary

These are static findings from selected source files. They identify behavior visible in the inspected code, not a complete audit of every file. Severity is a triage assessment, not a formal penetration-test result or smart-contract audit. No real transaction or broker order was executed.
