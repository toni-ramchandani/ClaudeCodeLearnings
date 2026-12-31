import assert from "node:assert/strict";
import { test } from "node:test";
import { releaseCard } from "../starter/model.mjs";

// Construct fresh records without importing either the UI fixtures or the policy's list.
const names = ["unit", "integration", "smoke", "uat"];
const revision = "build-42";
const rows = names.map(check => ({ check, status: "PASS", revision }));

for (const name of names) {
  test("stale " + name, () => {
    const evidence = rows.map(row =>
      row.check === name ? { ...row, revision: "build-41" } : { ...row }
    );
    const card = releaseCard({ revision, evidence });
    assert.equal(card.eligibility, "blocked");
    assert.deepEqual(card.checks.find(row => row.check === name), {
      check: name, status: "Stale", revision: "build-41"
    });
    assert.ok(card.reasons.includes(name + ": Stale (build-41)"));
  });
}

test("matching results in reverse order", () => {
  const evidence = rows.map(row => ({ ...row })).reverse();
  assert.equal(releaseCard({ revision, evidence }).eligibility, "eligible");
});

test("a second record cannot replace the missing check", () => {
  const evidence = [rows[0], rows[1], rows[2], rows[2]].map(row => ({ ...row }));
  assert.equal(releaseCard({ revision, evidence }).eligibility, "blocked");
});
