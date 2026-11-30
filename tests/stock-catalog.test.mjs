import assert from "node:assert/strict";
import test from "node:test";
import { readStockProjection, ringDesignerUrl } from "../site/stock-catalog.js";

// Deliberately synthetic data, never loaded by the build or review site.
const now = Date.UTC(2030, 0, 1, 10);
const iso = time => new Date(time).toISOString();
const ring = { kind: "flat-undrilled-ring-v1", outerDiameterMm: "24.875", innerDiameterMm: "15.625", thicknessMm: "2.500" };
const offer = {
  sku: "test-only", revision: "fixture", geometry: ring, material: "Fixture", finish: "Fixture",
  publicationStatus: "approved", unitsPerPack: 3, priceUsdCents: 123, availability: "in_stock"
};
const snapshot = (offers = [offer]) => ({ version: 1, asOf: iso(now), expiresAt: iso(now + 60000), offers });

test("current empty, in-stock and confirmed out-of-stock projections remain distinct", () => {
  for (const offers of [[], [offer], [{ ...offer, availability: "out_of_stock" }]]) {
    assert.deepEqual(readStockProjection(snapshot(offers), now), { offers, expiresAt: now + 60000 });
  }
});

test("catalog requires an effective and unexpired short-lived source snapshot", () => {
  for (const update of [
    { version: 2 }, { asOf: iso(now + 1) }, { expiresAt: iso(now) },
    { asOf: iso(now - 300000) }, { asOf: "invalid" }, { expiresAt: "2030-02-31T10:00:00Z" },
    { expiresAt: "2030-01-01T10:01:00" }, { offers: null }, { anotherField: true }
  ]) {
    assert.equal(readStockProjection({ ...snapshot(), ...update }, now), null);
  }
  assert.ok(readStockProjection({ ...snapshot(), asOf: "2030-01-01T10:00:00Z", expiresAt: iso(now + 300000) }, now));
});

test("rejects research records, protected fields, unknown stock and unapproved pack pricing", () => {
  for (const update of [
    { rank: 2 }, { compatibility: "unverified" }, { buyUrl: "/" }, { onHand: 1 },
    { availability: "unknown" }, { publicationStatus: "candidate" }, { unitsPerPack: 0 },
    { unitsPerPack: 1.5 }, { priceUsdCents: 0 }, { priceUsdCents: null }, { priceUsdCents: 1.25 },
    { material: "" }, { finish: null }, { sku: " " }, { revision: " " }
  ]) {
    assert.equal(readStockProjection(snapshot([{ ...offer, ...update }]), now), null);
  }
  assert.equal(readStockProjection(snapshot([{ sku: "test-only", current_authorized_units: 0 }]), now), null);
  assert.equal(readStockProjection(snapshot([offer, { ...offer, sku: "TEST-ONLY", revision: "other" }]), now), null);
});

test("unsupported geometry cannot produce a partial or misleading design link", () => {
  for (const change of [
    { kind: "angled" }, { opening: 12 }, { thicknessMm: "1.0001" }, { thicknessMm: "2e1" },
    { outerDiameterMm: "1.999" }, { outerDiameterMm: "1000.001" }, { innerDiameterMm: "24.6" },
    { thicknessMm: "0.199" }, { thicknessMm: "250.001" }, { innerDiameterMm: 11 },
    { innerDiameterMm: "0.999" }, { thicknessMm: null }
  ]) {
    const geometry = { ...ring, ...change };
    assert.equal(readStockProjection(snapshot([{ ...offer, geometry }]), now), null);
    assert.throws(() => ringDesignerUrl("https://example.invalid/spacer-ring/", geometry));
  }
});

test("stock-to-Studio URL carries only the exact editable geometry", () => {
  const base = "https://example.invalid/spacer-ring/?source=discard#start";
  const url = new URL(ringDesignerUrl(base, ring));
  assert.equal(url.pathname, "/spacer-ring/");
  assert.equal(url.origin, "https://example.invalid");
  assert.equal(url.hash, "#design");
  assert.deepEqual([...url.searchParams], [
    ["preset", "ring-v1"], ["outerDiameterMm", "24.875"],
    ["innerDiameterMm", "15.625"], ["thicknessMm", "2.500"]
  ]);
});
