/** Conservative execution policy for financial side effects. */
export interface ExecutionPolicy {
  environment: "local" | "sandbox" | "testnet" | "paper" | "production";
  allowBroadcast: boolean;
  requireHumanApproval: boolean;
  approvalRef?: string;
  maxAmount?: { units: string; assetId: string };
}

function assertIntegerUnits(value: string): void {
  if (!/^(0|[1-9][0-9]*)$/.test(value)) {
    throw new Error("Amounts must be non-negative integer strings");
  }
}

export function assertExecutionAllowed(
  policy: ExecutionPolicy,
  amount?: { units: string; assetId: string }
): void {
  if (policy.environment === "production") {
    if (!policy.allowBroadcast) {
      throw new Error("Production broadcast is disabled");
    }
    if (!policy.requireHumanApproval || !policy.approvalRef?.trim()) {
      throw new Error("Production execution requires an explicit human approval reference");
    }
    if (!policy.maxAmount) {
      throw new Error("Production execution requires a configured maximum amount");
    }
    if (!amount) {
      throw new Error("Production execution requires the actual operation amount for limit checking");
    }
    assertWithinLimit(amount, policy.maxAmount);
    return;
  }

  if (policy.allowBroadcast && !["testnet", "sandbox"].includes(policy.environment)) {
    throw new Error("Broadcast is only permitted in sandbox/testnet outside production");
  }
}

export function assertWithinLimit(
  amount: { units: string; assetId: string },
  limit?: { units: string; assetId: string }
): void {
  assertIntegerUnits(amount.units);
  if (!amount.assetId.trim()) throw new Error("Amount asset ID is required");
  if (!limit) return;
  assertIntegerUnits(limit.units);
  if (!limit.assetId.trim()) throw new Error("Limit asset ID is required");
  if (amount.assetId !== limit.assetId) {
    throw new Error("Amount and limit asset IDs differ");
  }
  if (BigInt(amount.units) > BigInt(limit.units)) {
    throw new Error("Operation exceeds configured amount limit");
  }
}
