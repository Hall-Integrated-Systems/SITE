import assert from "node:assert/strict";
import test from "node:test";
import { readText } from "./site-fixture.mjs";

test("family discovery preserves established fragment destinations and development status", () => {
  const catalog = readText("products.html");
  for (const fragment of ["speaker-fitment", "mounting-routing"]) {
    assert.ok(catalog.includes('id="' + fragment + '"'));
  }
  for (const family of ["Angled speaker adapters", "Mounting plates", "Amplifier brackets", "Cable management"]) {
    assert.ok(catalog.includes(family));
  }
  assert.match(catalog, /href="products\/his-ca-001a-cable-comb.html"/);
});

test("ring page identifies the digital example and the earlier physical specimens", () => {
  const detail = readText("products/speaker-spacer-rings.html");
  for (const fact of ["166.116 mm", "142.24 mm", "17.00 mm", "Early spacer-ring print samples", "Ordering is not open yet"]) {
    assert.ok(detail.includes(fact));
  }
  assert.match(detail, /href="..\/measurement-guide.html"/);
});
