import { readFileSync } from "node:fs";
import { test } from "node:test";
import assert from "node:assert/strict";
import { replay } from "./replay.mjs";

const { schemaVersion, synthetic, cases } = JSON.parse(readFileSync(new URL("./vectors.json", import.meta.url), "utf8"));
assert.equal(schemaVersion, 1);
assert.equal(synthetic, true);
for (const vector of cases) {
  test(vector.id + " " + vector.question, () => {
    assert.deepEqual(replay(vector.entries, vector.observations), vector.expected);
  });
}
