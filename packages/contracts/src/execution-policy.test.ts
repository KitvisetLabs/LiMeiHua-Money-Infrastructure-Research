import { describe, expect, it } from "vitest";
import {
  assertExecutionAllowed,
  assertWithinLimit,
  type ExecutionPolicy
} from "./execution-policy";

describe("execution policy", () => {
  it("allows local simulation without broadcast", () => {
    const policy: ExecutionPolicy = {
      environment: "local",
      allowBroadcast: false,
      requireHumanApproval: true
    };
    expect(() => assertExecutionAllowed(policy)).not.toThrow();
  });

  it("rejects production execution when broadcast is disabled", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: false,
      requireHumanApproval: true,
      approvalRef: "approval-001"
    })).toThrow();
  });

  it("rejects production execution without explicit human approval", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: false
    })).toThrow();
  });

  it("rejects production execution without an approval reference", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: true,
      maxAmount: { units: "1000", assetId: "btc:sat" }
    })).toThrow();
  });

  it("allows production policy only with approval and a hard amount cap", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: true,
      approvalRef: "change-approval-001",
      maxAmount: { units: "1000", assetId: "btc:sat" }
    }, { units: "900", assetId: "btc:sat" })).not.toThrow();
  });

  it("rejects production policy when the actual operation amount is omitted", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: true,
      approvalRef: "change-approval-001",
      maxAmount: { units: "1000", assetId: "btc:sat" }
    })).toThrow(/actual operation amount/i);
  });

  it("rejects production operations above the configured amount cap", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: true,
      approvalRef: "change-approval-001",
      maxAmount: { units: "1000", assetId: "btc:sat" }
    }, { units: "1001", assetId: "btc:sat" })).toThrow(/limit/i);
  });

  it("rejects production policy with an invalid amount cap", () => {
    expect(() => assertExecutionAllowed({
      environment: "production",
      allowBroadcast: true,
      requireHumanApproval: true,
      approvalRef: "change-approval-001",
      maxAmount: { units: "1.5", assetId: "btc:sat" }
    })).toThrow();
  });

  it("allows sandbox/testnet broadcast when enabled", () => {
    expect(() => assertExecutionAllowed({
      environment: "testnet",
      allowBroadcast: true,
      requireHumanApproval: true
    })).not.toThrow();
  });

  it("rejects live broadcast from paper mode", () => {
    expect(() => assertExecutionAllowed({
      environment: "paper",
      allowBroadcast: true,
      requireHumanApproval: true
    })).toThrow();
  });

  it("enforces same-asset amount limits using integer arithmetic", () => {
    expect(() => assertWithinLimit(
      { units: "999999999999999999", assetId: "btc:sat" },
      { units: "1000000000000000000", assetId: "btc:sat" }
    )).not.toThrow();
    expect(() => assertWithinLimit(
      { units: "1001", assetId: "btc:sat" },
      { units: "1000", assetId: "btc:sat" }
    )).toThrow(/limit/i);
  });

  it("rejects cross-asset limit comparisons", () => {
    expect(() => assertWithinLimit(
      { units: "10", assetId: "btc:sat" },
      { units: "10", assetId: "usd:cent" }
    )).toThrow(/asset/i);
  });
});
