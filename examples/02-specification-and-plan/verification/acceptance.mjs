import assert from 'node:assert/strict';
import { test } from 'node:test';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const { combo, matchingCharacters } = await import(pathToFileURL(resolve(process.argv[2] ?? 'core.mjs')));
const target = 'Practice makes progress.';
for (const [input, expected] of [['',0],['Practice',0],['Practice ',1],['Practice makes ',2],['Practice makes progress.',3],['practice makes ',1],['Practice wrong ',0],['Practice wrong progress.',1],['Practice makes progress.extra',0],['Practice  makes ',0],['Practice makes',1]]) {
  test(JSON.stringify(input), () => assert.equal(combo(target,input),expected));
}
test('matching regression', () => {
  assert.equal(matchingCharacters(target,''),0);
  assert.equal(matchingCharacters(target,'Practice'),8);
  assert.equal(matchingCharacters(target,target),24);
});
