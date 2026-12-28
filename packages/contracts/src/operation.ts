/** LiMeiHua shared financial operation contract. Amounts are integer strings. */
export type OperationState = 'created' | 'submitted' | 'pending' | 'confirmed' | 'failed' | 'expired' | 'refunded';
export type OperationKind = 'payment' | 'lightning_payment' | 'asset_mint' | 'asset_transfer' | 'bridge' | 'atomic_swap' | 'airdrop' | 'trade';
export interface MoneyAmount { units: string; assetId: string; }
export interface VerificationEvidence { provider: string; network: string; transactionId: string; blockHeight?: number; confirmations?: number; verifiedAt: string; evidenceRef: string; }
export interface FinancialOperation { schemaVersion: 1; operationId: string; idempotencyKey: string; kind: OperationKind; state: OperationState; amount: MoneyAmount; createdAt: string; updatedAt: string; verification?: VerificationEvidence; failureCode?: string; failureMessage?: string; metadata?: Record<string, string | number | boolean | null>; }
const ALLOWED: Record<OperationState, readonly OperationState[]> = { created: ['submitted','pending','failed','expired'], submitted: ['pending','confirmed','failed','expired'], pending: ['confirmed','failed','expired'], confirmed: ['refunded'], failed: [], expired: [], refunded: [] };
export function canTransition(from: OperationState, to: OperationState): boolean { return ALLOWED[from].includes(to); }
export function assertTransition(from: OperationState, to: OperationState): void { if (!canTransition(from,to)) throw new Error('Illegal operation state transition: ' + from + ' -> ' + to); }
export function assertCanConfirm(op: FinancialOperation): void { const e=op.verification; if (!e?.provider || !e.network || !e.transactionId || !e.verifiedAt || !e.evidenceRef) throw new Error('Confirmation requires independently verifiable settlement evidence'); if (!canTransition(op.state,'confirmed')) throw new Error('Cannot confirm from state ' + op.state); }
export function assertValidAmount(amount: MoneyAmount): void { if (!/^(0|[1-9][0-9]*)$/.test(amount.units)) throw new Error('Amount units must be a non-negative integer string'); if (!amount.assetId.trim()) throw new Error('assetId is required'); }
