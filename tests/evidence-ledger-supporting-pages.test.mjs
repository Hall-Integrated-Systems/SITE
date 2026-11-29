import assert from "node:assert/strict";
import test from "node:test";
import { readText } from "./site-fixture.mjs";

test("development retains archived product directions, process and print evidence", () => {
  const html = readText("design-fabrication.html");
  for (const code of ["001A", "002A", "003A", "004A", "005A", "006A"]) assert.ok(html.includes("HIS-CA-" + code));
  assert.equal((html.match(/<ol class="evidence-process">([\s\S]*?)<\/ol>/)[1].match(/<li>/g) || []).length, 8);
  assert.ok(html.includes("Photographed print samples"));
});

test("customer support form retains the contact action and inline error relationships", () => {
  const html = readText("contact.html");
  assert.match(html, /<form\b[^>]*action="https:\/\/his-contact-api-d1378abe\.azurewebsites\.net\/api\/contact"[^>]*method="POST"/i);
  for (const field of ["name", "email", "subject", "message"]) {
    assert.ok(html.includes('aria-describedby="' + field + '-error"'));
    assert.ok(html.includes('id="' + field + '-error"'));
  }
});

test("orders distinguish a shipping threshold from a minimum spend", () => {
  const html = readText("orders.html");
  for (const term of ["no minimum merchandise spend", "$60 in merchandise after discounts", "District of Columbia", "before sending a part back"]) {
    assert.ok(html.includes(term));
  }
});

test("guide covers all three dimensions and real vehicle constraints", () => {
  const html = readText("measurement-guide.html");
  for (const term of ["Outside diameter", "Opening diameter", "Height", "regulator", "grille", "screw pattern"]) {
    assert.ok(html.includes(term));
  }
});
