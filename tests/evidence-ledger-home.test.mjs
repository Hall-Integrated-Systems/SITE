import assert from "node:assert/strict";
import test from "node:test";
import { readText } from "./site-fixture.mjs";

test("home leads with spacer rings and links to the live ring tool", () => {
  const home = readText("index.html");
  assert.match(home, /<h1>Speaker spacers/);
  assert.match(home, /href="https:\/\/studio\.hallintegratedsystems\.com\/spacer-ring\/#design"/);
  assert.match(home, /Ordering is not open yet/);
  assert.match(home, /href="products\/speaker-spacer-rings.html"/);
  assert.match(home, /assets\/field\/ring-render.webp/);
  assert.doesNotMatch(home, /stage 03|add to cart|checkout now/i);
});
