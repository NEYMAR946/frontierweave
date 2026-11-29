'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

test('the offline WFC room experiment exists', () => {
  assert.ok(fs.existsSync(path.join(__dirname, 'room.js')), 'room.js is required');
});
test('walkability validator accepts a literal connected room and rejects isolation', () => {
  const {validate} = require('./room');
  assert.equal(validate(['#D###', '#...#', '#...#', '###D#']).ok, true);
  assert.equal(validate(['#D###', '#.#.#', '#####', '###D#']).ok, false);
  assert.equal(validate(['#####', '#...#', '#...#', '###D#']).ok, false);
  assert.equal(validate(['#D##', '#..#', '###D#']).ok, false);
});
test('same seed replays; accepted rooms have connected doors and floors', () => {
  const {generate, validate} = require('./room');
  for (const seed of [1, 2, 3, 42, 2026]) {
    const a = generate(seed, 14, 10);
    assert.equal(a.status, 'accepted', JSON.stringify(a));
    assert.deepEqual(a, generate(seed, 14, 10));
    assert.equal(a.grid.length, 12);
    assert.ok(a.grid.every(row => row.length === 16));
    assert.equal(validate(a.grid).ok, true);
  }
});
test('distinct seeds create more than one accepted layout', () => {
  const {generate} = require('./room');
  const rooms = Array.from({length: 12}, (_, i) => generate(i + 1));
  assert.ok(rooms.every(r => r.status === 'accepted'));
  assert.ok(new Set(rooms.map(r => r.grid.join('\n'))).size > 1);
});
test('dimensions and seeds are bounded before allocation', () => {
  const {generate} = require('./room');
  for (const dims of [[0, 10], [65, 10], [8.5, 10], [10, Infinity]])
    assert.throws(() => generate(1, ...dims), RangeError);
  for (const seed of [-1, 2 ** 32, NaN]) assert.throws(() => generate(seed), RangeError);
});
test('pinned vendor files retain their audited SHA-256 bytes', () => {
  const crypto = require('node:crypto');
  const inventory = JSON.parse(fs.readFileSync(path.join(__dirname, 'vendor', 'SOURCE.json')));
  for (const [name, hash] of Object.entries(inventory.sha256))
    assert.equal(crypto.createHash('sha256').update(fs.readFileSync(path.join(__dirname, 'vendor', name))).digest('hex'), hash);
});

