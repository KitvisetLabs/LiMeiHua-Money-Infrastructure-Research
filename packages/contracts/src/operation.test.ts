import { describe, expect, it } from "vitest";
import {
  assertCanConfirm,
  assertTransition,
  assertValidAmount,
  canTransition,
  type FinancialOperation
} from "./operation";

const baseOperation = (): FinancialOperation => ({
  schemaVersion: 1,
  operationId: "op_001",
  idempotencyKey: "idem_001",
  kind: "lightning_payment",
  state: "pending",
  amount: { units: "1000", assetId: "btc:sat" },
  createdAt: "2026-12-28T00:00:00.000Z",
  updatedAt: "2026-12-28T00:00:01.000Z"
});

describe("financial operation contract", () => {
  it("accepts non-negative integer base units", () => {
    expect(() => assertValidAmount({ units: "0", assetId: "btc:sat" })).not.toThrow();
    expect(() => assertValidAmount({ units: "900719925474099312345", assetId: "btc:sat" })).not.toThrow();
  });

  it.each(["-1", "1.5", "01", "1e6", ""])("rejects invalid amount units %s", units => {
    expect(() => assertValidAmount({ units, assetId: "btc:sat" })).toThrow();
  });

  it("rejects a missing asset identifier", () => {
    expect(() => assertValidAmount({ units: "1", assetId: " " })).toThrow();
  });

  it("rejects illegal terminal-state transitions", () => {
    expect(canTransition("confirmed", "failed")).toBe(false);
    expect(() => assertTransition("confirmed", "failed")).toThrow();
  });

  it("requires independent evidence before confirmation", () => {
    const op = baseOperation();
    expect(() => assertCanConfirm(op)).toThrow(/evidence/i);
  });

  it("accepts a pending operation with provider evidence", () => {
    const op = baseOperation();
    op.verification = {
      provider: "test-lnd",
      network: "regtest",
      transactionId: "payment_hash_001",
      verifiedAt: "2026-12-28T00:00:02.000Z",
      evidenceRef: "test-evidence://payment/001"
    };
    expect(() => assertCanConfirm(op)).not.toThrow();
  });

  it("does not allow confirmation from a failed operation even with evidence", () => {
    const op = baseOperation();
    op.state = "failed";
    op.verification = {
      provider: "test-lnd",
      network: "regtest",
      transactionId: "payment_hash_001",
      verifiedAt: "2026-12-28T00:00:02.000Z",
      evidenceRef: "test-evidence://payment/001"
    };
    expect(() => assertCanConfirm(op)).toThrow(/state/i);
  });
});
