import assert from "node:assert/strict";
import { scenarios } from "./fixtures.mjs";
import { releaseCard } from "./model.mjs";

for (const [name, expected] of [["eligible", "eligible"], ["stale", "blocked"]]) {
  const card = releaseCard(scenarios[name]);
  console.log(name, card.eligibility, card.reasons);
  assert.equal(card.eligibility, expected);
}
