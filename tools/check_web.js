// Execute the shipped browser handlers with a deterministic DOM/transport harness.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const nodes = new Map(), events = {}, calls = [];
let poll, serial = 0, ready = false, pending = null;
const ctx = new Proxy({}, { get: () => () => {} });
function element(id) {
  if (!nodes.has(id)) nodes.set(id, {
    textContent: '', handlers: {}, addEventListener(name, fn) { this.handlers[name] = fn; },
    async click() { return this.handlers.click?.(); },
    replaceChildren() {}, append() {}, getContext() { return ctx; }, width: 900, height: 650
  });
  return nodes.get(id);
}
const layout = { footprint: [18, 14], hall: [0, 6, 18, 2], rooms: [], doors: [] };
const document = {
  hidden: false, getElementById: element, createElement: () => element('created'),
  querySelectorAll: () => [], addEventListener(name, fn) { events[name] = fn; }
};
function response(data, ok = true) { return { ok, async json() { return data; } }; }
const sandbox = {
  document, crypto: { randomUUID: () => 'visit-' + (++serial) },
  setInterval(fn) { poll = fn; },
  async fetch(url, options = {}) {
    const body = options.body ? JSON.parse(options.body) : null;
    calls.push({ url, body, visit: options.headers?.['X-FrontierWeave-Session'] });
    if (url === '/api/state') return response({ cash_cents: 100000, owned: false, ore: 10, energy: 10, goods: 0 });
    if (url === '/api/layout') return response({ error: 'none' }, false);
    if (pending && body?.near) return new Promise(resolve => { pending.resolve = resolve; });
    return response({ ready: body?.near ? ready : false, layout });
  }
};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, '../src/frontierweave/web/app.js'), 'utf8'), sandbox);
async function main() {
  await new Promise(resolve => setImmediate(resolve));
  const button = element('approach');
  await button.click(); await poll();
  const first = calls.at(-1).visit;
  assert.equal(first, 'visit-1');
  ready = true; await poll();
  assert.equal(button.textContent, '离开入口');
  await button.click();
  assert.equal(calls.at(-1).body.near, false);
  assert.equal(calls.at(-1).visit, first);
  await button.click(); ready = false; await poll();
  assert.notEqual(calls.at(-1).visit, first);
  const statusBefore = element('entry-status').textContent;
  pending = {};
  const waiting = poll();
  const deferred = pending;
  await button.click(); await button.click();
  pending = null;
  deferred.resolve(response({ ready: true, layout }));
  await waiting;
  assert.equal(element('entry-status').textContent, statusBefore === '停留中…' ? '已离开；生成结果会留在存档中。' : statusBefore);
  assert.equal(button.textContent, '离开入口');
  document.hidden = true; events.visibilitychange();
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(calls.at(-1).body.near, false);
  assert.equal(button.textContent, '走近入口 · 停留 2 秒');
  console.log('PASS: ready keeps explicit leave; leave resets same visit; re-entry gets new visit; stale response ignored; hidden page leaves.');
}
main().catch(error => { console.error(error); process.exitCode = 1; });

