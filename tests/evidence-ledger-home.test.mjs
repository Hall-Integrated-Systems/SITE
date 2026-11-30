import assert from "node:assert/strict";
import test from "node:test";
import { readText } from "./site-fixture.mjs";

test("home leads with customization and links to Studio and product families", () => {
  const home = readText("index.html");
  assert.match(home, /<h1>Your audio\.<br><em>Your dimensions\.<\/em><br>No compromises\./);
  assert.match(home, /href="https:\/\/studio\.hallintegratedsystems\.com\/"/);
  assert.match(home, /Ordering is not open yet/);
  assert.match(home, /href="products\/speaker-spacer-rings.html"/);
  assert.match(home, /assets\/field\/ring-render.webp/);
  assert.match(home, /assets\/field\/printed-cable-comb.webp/);
  assert.match(home, /Printed prototype/);
  assert.doesNotMatch(home, /stage 03|add to cart|checkout now/i);
});
