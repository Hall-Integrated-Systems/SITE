import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, writeFileSync, readFileSync, existsSync, readdirSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { readText, routes } from "./site-fixture.mjs";

const python = process.platform === "win32" ? "python" : "python3";

function render(...args) {
  return spawnSync(python, ["site/build.py", ...args], { encoding: "utf8" });
}

test("publishable package matches the reviewed pages and excludes authoring inputs", () => {
  const dir = mkdtempSync(join(tmpdir(), "his-public-artifact-"));
  try {
    const run = render("--out", dir, "--release", "--brand-file", "site/brand/unruled/brand.json");
    assert.equal(run.status, 0, run.stderr);
    for (const route of routes) {
      const html = readFileSync(join(dir, route), "utf8");
      assert.equal(html, readText(route).replace(/\r\n/g, "\n"));
      assert.doesNotMatch(html, /\u00c2\u00a9|\u00e2\u2020/);
      assert.doesNotMatch(html, /127\.0\.0\.1|Configure &amp; price a ring/);
    }
    for (const excluded of ["site", "api", ".git", "tests", "docs", "stock-catalog.js"]) {
      assert.equal(existsSync(join(dir, excluded)), false, excluded);
    }
    assert.ok(existsSync(join(dir, "assets/manrope.woff2")));
    assert.ok(existsSync(join(dir, "assets/Manrope-OFL.txt")));
    assert.ok(existsSync(join(dir, "assets/brand-wordmark.svg")));
    assert.ok(readdirSync(dir).includes("studio-contact-bridge.html"));
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("identity and availability can be reviewed independently of Studio activation", () => {
  const dir = mkdtempSync(join(tmpdir(), "his-variant-check-"));
  try {
    const mark = join(dir, "fixture.svg");
    const config = join(dir, "brand.json");
    writeFileSync(mark, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"/>');
    writeFileSync(config, JSON.stringify({ name: "Test identity", tagline: "Sample tagline", wordmark: mark, symbol: mark, social_image: mark }));
    for (const launch of [false, true]) {
      for (const branded of [false, true]) {
        const out = join(dir, String(launch) + "-" + String(branded));
        const args = ["--out", out];
        if (launch) args.push("--launch-preview");
        if (branded) args.push("--brand-file", config);
        const result = render(...args);
        assert.equal(result.status, 0, result.stderr);
        const home = readFileSync(join(out, "index.html"), "utf8");
        const ring = readFileSync(join(out, "products/speaker-spacer-rings.html"), "utf8");
        const catalog = readFileSync(join(out, "products.html"), "utf8");
        assert.match(catalog, /href="#ready-to-ship"/);
        assert.match(catalog, /Customize in Studio/);
        assert.match(catalog, /No stocked products are listed yet/);
        assert.equal(existsSync(join(out, "stock-catalog.js")), false);
        assert.equal(ring.includes("Configure &amp; price a ring"), launch);
        assert.equal(home.includes("Supported configurations available"), launch);
        assert.equal(home.includes("brand-social.png"), branded);
        assert.equal(home.includes("Sample tagline"), branded);
        assert.ok(home.includes("Your audio."));
        assert.equal(home.includes("Ordering is not open yet"), !launch);
        assert.equal(home.includes("Test identity"), branded);
        assert.equal(home.includes("noindex,nofollow"), launch || branded);
        assert.equal(existsSync(join(out, "assets/brand-symbol.svg")), branded);
        assert.equal(existsSync(join(out, "assets/manrope.woff2")), false);
        assert.doesNotMatch(home, /checkout\.stripe|\/api\/checkout|application\/ld\+json[^<]*Offer/);
      }
    }
    assert.notEqual(render("--launch-preview").status, 0);
    assert.notEqual(render("--include-stock-feed").status, 0);
    assert.notEqual(render("--out", join(dir, "preview-stock"), "--launch-preview", "--include-stock-feed").status, 0);
    assert.notEqual(render("--release", "--approved-shop-origin", "http://example.invalid").status, 0);
    const release = join(dir, "approved-origin-fixture");
    const staged = render("--out", release, "--release", "--approved-shop-origin", "https://example.invalid");
    assert.equal(staged.status, 0, staged.stderr);
    assert.match(readFileSync(join(release, "products/speaker-spacer-rings.html"), "utf8"), /https:\/\/example\.invalid\/spacer-ring\/#design/);
    assert.equal(existsSync(join(release, "stock-catalog.js")), false);
    const withStock = join(dir, "future-stock-fixture");
    const catalogBuild = render("--out", withStock, "--release", "--approved-shop-origin", "https://example.invalid", "--include-stock-feed");
    assert.equal(catalogBuild.status, 0, catalogBuild.stderr);
    assert.ok(existsSync(join(withStock, "stock-catalog.js")));
    assert.match(readFileSync(join(withStock, "products.html"), "utf8"), /type="module" src="stock-catalog\.js"/);
    assert.doesNotMatch(readFileSync(join(withStock, "index.html"), "utf8"), /stock-catalog\.js/);
    assert.notEqual(render("--out", withStock).status, 0);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
