import type { FinancialOperation, MoneyAmount, VerificationEvidence } from "./operation";
import type { ExecutionPolicy } from "./execution-policy";

/** Provider adapters must implement verification independently of client input. */
export interface PaymentProvider {
  createInvoice(input: { amount: MoneyAmount; idempotencyKey: string; memo?: string }): Promise<{ invoiceId: string; paymentRequest: string; expiresAt: string }>;
  verifySettlement(input: { invoiceId: string }): Promise<{ settled: boolean; operation?: FinancialOperation; evidence?: VerificationEvidence }>;
}

export interface LightningProvider {
  getNodeInfo(): Promise<{ nodeId: string; network: string; synced: boolean }>;
  decodeInvoice(paymentRequest: string): Promise<{ amount?: MoneyAmount; expiresAt?: string; paymentHash: string }>;
  payInvoice(input: { paymentRequest: string; idempotencyKey: string; policy: ExecutionPolicy }): Promise<FinancialOperation>;
  lookupPayment(paymentHash: string): Promise<FinancialOperation | null>;
}

export interface TaprootAssetsProvider {
  mint(input: { assetIdHint?: string; amount: MoneyAmount; idempotencyKey: string; policy: ExecutionPolicy }): Promise<FinancialOperation>;
  getAsset(assetId: string): Promise<{ assetId: string; totalSupply: MoneyAmount; anchorTransactionId?: string } | null>;
  verifyOperation(operationId: string): Promise<{ verified: boolean; evidence?: VerificationEvidence }>;
}

export interface BridgeProvider {
  getDepositStatus(input: { sourceNetwork: string; transactionId: string; outputIndex: number }): Promise<{ final: boolean; evidence?: VerificationEvidence }>;
  release(input: { depositId: string; destination: string; amount: MoneyAmount; idempotencyKey: string; policy: ExecutionPolicy }): Promise<FinancialOperation>;
}

export interface BrokerProvider {
  getAccountSnapshot(): Promise<{ equity: string; freeMargin: string; currency: string; asOf: string }>;
  submitOrder(input: { symbol: string; side: "buy" | "sell"; volume: string; idempotencyKey: string; policy: ExecutionPolicy }): Promise<FinancialOperation>;
  getOrderStatus(orderId: string): Promise<FinancialOperation | null>;
}
