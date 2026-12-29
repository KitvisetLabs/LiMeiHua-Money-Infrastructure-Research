/**
 * Research-only, deterministic in-memory journal/reconciliation oracle.
 * It assumes inputs have already passed authentication, settlement verification,
 * and authorization. Never connect this model to a provider or real funds.
 */
const nonempty = value => typeof value === "string" && value.trim() === value && value.length > 0;
const signed = value => typeof value === "string" && /^(0|-?[1-9][0-9]*)$/.test(value);
const key = (...parts) => JSON.stringify(parts);
const totals = postings => {
  const result = new Map();
  for (const p of postings) {
    const k = key(p.accountId, p.assetId);
    result.set(k, (result.get(k) ?? 0n) + BigInt(p.units));
  }
  return result;
};
function canonical(entry) {
  return JSON.stringify([
    entry.scope, entry.eventId, entry.operationId, entry.kind, entry.evidenceRef,
    entry.reversesEventId ?? null,
    [...totals(entry.postings)].sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)
      .map(([k,v])=>[k,v.toString()])
  ]);
}
export function replay(entries, observations = []) {
  const seen = new Map(), settled = new Set(), evidence = new Set(), reversed = new Set(), balances = new Map();
  const outcomes = [];
  for (const e of entries) {
    if (!e || ![e.scope,e.eventId,e.operationId,e.evidenceRef].every(nonempty) ||
        !["settlement","reversal"].includes(e.kind) ||
        (e.kind === "settlement" && e.reversesEventId !== undefined) ||
        (e.kind === "reversal" && !nonempty(e.reversesEventId)) ||
        !Array.isArray(e.postings) || e.postings.length < 2 ||
        e.postings.some(p => !p || !nonempty(p.accountId) || !nonempty(p.assetId) || !signed(p.units) || p.units === "0")) {
      outcomes.push("invalid-shape"); continue;
    }
    // One row per (account, asset). Avoid ambiguous duplicate/zero-sum lines.
    const net = totals(e.postings);
    if (net.size !== e.postings.length) { outcomes.push("duplicate-posting"); continue; }
    const assetSums = new Map();
    for (const p of e.postings) assetSums.set(p.assetId, (assetSums.get(p.assetId) ?? 0n) + BigInt(p.units));
    if ([...assetSums.values()].some(v=>v!==0n)) { outcomes.push("unbalanced-asset"); continue; }
    const eventKey = key(e.scope,e.eventId);
    const opKey = key(e.scope,e.operationId);
    const fingerprint = canonical(e);
    if (seen.has(eventKey)) {
      outcomes.push(seen.get(eventKey).fingerprint === fingerprint ? "duplicate-noop" : "event-conflict");
      continue;
    }
    const evidenceKey=key(e.scope,e.evidenceRef);
    if (evidence.has(evidenceKey)) { outcomes.push("evidence-conflict"); continue; }
    if (e.kind === "settlement") {
      if (settled.has(opKey)) { outcomes.push("operation-conflict"); continue; }
    } else {
      const originalKey=key(e.scope,e.reversesEventId);
      const original=seen.get(originalKey);
      if (!original || original.entry.kind !== "settlement" || original.entry.operationId !== e.operationId) {
        outcomes.push("reversal-target-missing"); continue;
      }
      if (reversed.has(originalKey)) { outcomes.push("already-reversed"); continue; }
      const originalNet=totals(original.entry.postings);
      if (net.size !== originalNet.size || [...originalNet].some(([k,v])=>net.get(k)!==-v)) {
        outcomes.push("reversal-mismatch"); continue;
      }
      reversed.add(originalKey);
    }
    seen.set(eventKey,{fingerprint,entry:e});
    evidence.add(evidenceKey);
    if (e.kind === "settlement") settled.add(opKey);
    for (const p of e.postings) {
      const k=key(e.scope,p.accountId,p.assetId);
      balances.set(k,(balances.get(k)??0n)+BigInt(p.units));
    }
    outcomes.push("posted");
  }
  const reconciliation = observations.map(o=>{
    if (!o || ![o.scope,o.accountId,o.assetId,o.observationRef].every(nonempty) || !signed(o.observedDeltaUnits))
      return {status:"invalid-observation"};
    const journalDelta=balances.get(key(o.scope,o.accountId,o.assetId))??0n;
    const difference=BigInt(o.observedDeltaUnits)-journalDelta;
    return {status:difference===0n?"match":"variance",journalDeltaUnits:journalDelta.toString(),differenceUnits:difference.toString()};
  });
  return {outcomes,reconciliation};
}
