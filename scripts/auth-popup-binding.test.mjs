import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import vm from "node:vm";
import ts from "typescript";

// Execute the actual client function without importing browser/Vite-only auth
// initialization. The TypeScript AST selects the complete function body.
const filename = new URL("../src/lib/auth/client.ts", import.meta.url);
const source = ts.createSourceFile(
  filename.pathname, readFileSync(filename, "utf8"), ts.ScriptTarget.Latest, true,
);
const declaration = source.statements.find(
  (node) => ts.isFunctionDeclaration(node) && node.name?.text === "waitForPopupToken",
);
assert.ok(declaration, "the client must retain its popup completion handler");
const compiled = ts.transpileModule(declaration.getText(source), {
  compilerOptions: { target: ts.ScriptTarget.ES2022 },
}).outputText;

function fixture() {
  const origin = "https://fixture.grok-sandbox.com";
  const listeners = new Set();
  const intervals = new Map();
  const timeouts = new Map();
  let nextTimer = 0;
  const window = {
    location: { origin },
    addEventListener: (type, listener) => {
      assert.equal(type, "message");
      listeners.add(listener);
    },
    removeEventListener: (_type, listener) => listeners.delete(listener),
    setInterval: (callback) => { intervals.set(++nextTimer, callback); return nextTimer; },
    clearInterval: (id) => intervals.delete(id),
    setTimeout: (callback) => { timeouts.set(++nextTimer, callback); return nextTimer; },
    clearTimeout: (id) => timeouts.delete(id),
  };
  const wait = vm.runInNewContext(`${compiled}\nwaitForPopupToken`, { window });
  const popup = { closed: false };
  const pending = wait(popup);
  const emit = (event) => {
    for (const listener of [...listeners]) listener({
      origin, source: popup, data: { source: "grok-auth-popup", token: "active-session" }, ...event,
    });
  };
  const assertClean = () => {
    assert.equal(listeners.size, 0);
    assert.equal(intervals.size, 0);
    assert.equal(timeouts.size, 0);
  };
  return { origin, popup, pending, emit, listeners, intervals, timeouts, assertClean };
}

test("a same-origin stale popup cannot complete the active sign-in attempt", async () => {
  const f = fixture();
  f.emit({ source: { closed: false }, data: { source: "grok-auth-popup", token: "stale-session" } });
  assert.equal(f.listeners.size, 1, "ignore the other popup and keep waiting");
  f.emit({});
  assert.equal(await f.pending, "active-session");
  f.assertClean();
});

test("the active popup must still match the expected origin and message marker", async () => {
  const f = fixture();
  f.emit({ origin: "https://other.grok-sandbox.com" });
  f.emit({ data: { source: "other-message", token: "wrong-marker" } });
  f.emit({ source: null });
  assert.equal(f.listeners.size, 1);
  f.emit({});
  assert.equal(await f.pending, "active-session");
  f.assertClean();
});

test("active completion wins the popup-close grace period and cleans up", async () => {
  const f = fixture();
  f.popup.closed = true;
  for (const callback of [...f.intervals.values()]) callback();
  assert.equal(f.timeouts.size, 1);
  f.emit({});
  assert.equal(await f.pending, "active-session");
  f.assertClean();
});

test("dismissed popup and explicit active failure retain null completion", async () => {
  const dismissed = fixture();
  dismissed.popup.closed = true;
  for (const callback of [...dismissed.intervals.values()]) callback();
  for (const callback of [...dismissed.timeouts.values()]) callback();
  assert.equal(await dismissed.pending, null);
  dismissed.assertClean();

  const failed = fixture();
  failed.emit({ data: { source: "grok-auth-popup", token: null, error: "cancelled" } });
  assert.equal(await failed.pending, null);
  failed.assertClean();
});
