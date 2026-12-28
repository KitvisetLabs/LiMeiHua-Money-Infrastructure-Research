# Shared Financial Operation Contracts

This package defines the common vocabulary for LiMeiHua integration workstreams.

- Integer-string monetary amounts avoid floating-point accounting.
- A shared operation state machine governs lifecycle changes.
- Settlement evidence is required before an operation can become confirmed.
- A conservative execution policy blocks unsafe production side effects.

Rules: a client request, UI response, webhook payload, or locally generated hash is not settlement proof. Every mutation needs a stable idempotency key. Provider-specific payloads must not become the authority for common operation state. Production broadcasts remain disabled unless explicit policy and approval allow them.

This is new project-owned foundation code. It is not yet wired into upstream applications.