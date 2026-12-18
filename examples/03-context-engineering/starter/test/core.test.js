import test from 'node:test';
import assert from 'node:assert/strict';
import { matchingCharacters, nextIndex } from '../src/core.js';
import { loadIndex, saveIndex } from '../src/storage.js';
for (const [input, expected] of [[null,0],['0',0],['1',1],['2',2],['3',0],['-1',0],['01',0],['1.5',0],['1e0',0],['',0],[' 1',0],['abc',0],['9007199254740993',0],[1,0]]) {
  test(`restore ${JSON.stringify(input)}`, () => assert.equal(loadIndex(() => input, 3), expected));
}
test('read failure', () => assert.equal(loadIndex(() => { throw Error('blocked'); }, 3), 0));
test('write failure', () => assert.equal(saveIndex(() => { throw Error('blocked'); }, 1), false));
test('round trip', () => { let value; assert.equal(saveIndex(v => { value = v; }, 2), true); assert.equal(value, '2'); assert.equal(loadIndex(() => value, 3), 2); });
for (const [i, expected] of [[0,1],[1,2],[2,0]]) test(`next ${i}`, () => assert.equal(nextIndex(i,3), expected));
for (const [a,b,n] of [['abc','',0],['abc','ab',2],['abc','axc',2],['abc','abc!',3],['abc','ABC',0],['a😀','a😀',2]]) test(`match ${a}/${b}`, () => assert.equal(matchingCharacters(a,b),n));
