import assert from "node:assert/strict";
import test from "node:test";
import { readText } from "./site-fixture.mjs";

test("site tokens include both local type families and keyboard focus treatment", () => {
  const css = readText("style.css");
  for (const token of ["#19202b", "#244de0", "#f6f7fa", "#ebf1ff", "Instrument Sans", "IBM Plex Mono", ":focus-visible"]) {
    assert.ok(css.includes(token));
  }
  assert.doesNotMatch(css, /@import|url\(https?:/i);
});
