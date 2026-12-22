import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { routes } from "./site-fixture.mjs";

test("the approved release sends individual buyers straight to the ring designer", () => {
  const dir = mkdtempSync(join(tmpdir(), "unruled-rings-"));
  const studio = "https://studio.unruled.works";
  try {
    const result = spawnSync(process.platform === "win32" ? "python" : "python3", [
      "site/build.py", "--out", dir, "--release", "--brand-file", "site/brand/unruled/brand.json",
      "--approved-shop-origin", studio + "/"
    ], { encoding: "utf8" });
    assert.equal(result.status, 0, result.stderr);
    const read = name => readFileSync(join(dir, name), "utf8");
    const origin = "https://unruled.works/";
    const urlFor = route => origin + (route === "index.html" ? "" : route);
    assert.equal(read("CNAME").trim(), "hallintegratedsystems.com");
    assert.ok(read("robots.txt").includes("Sitemap: " + origin + "sitemap.xml"));
    const indexed = [...read("sitemap.xml").matchAll(/<loc>([^<]+)<\/loc>/g)].map(match => match[1]);
    assert.deepEqual(indexed.sort(), routes.filter(route => route !== "404.html").map(urlFor).sort());
    for (const route of routes) {
      const page = read(route);
      assert.ok(page.includes('<link rel="canonical" href="' + urlFor(route) + '">'), route);
      assert.ok(page.includes('<meta property="og:url" content="' + urlFor(route) + '">'), route);
      for (const key of ["og:image", "twitter:image"]) {
        assert.ok(page.includes('"' + key + '" content="' + origin + 'assets/brand-social.png"'), route);
      }
      assert.ok(page.includes('class="studio-button" href="' + studio + '/"'), route);
      assert.doesNotMatch(page, /shop\.hallintegratedsystems\.com|ordering is not open|checkout\.stripe\.com/i);
    }
    for (const route of ["index.html", "products.html", "studio.html", "products/speaker-spacer-rings.html"]) {
      const main = read(route).split("<main ")[1].split("</main>")[0];
      const button = main.match(/<a class="button" href="([^"]+)"/);
      assert.equal(button?.[1], studio + "/spacer-ring/#design", route);
    }
    assert.ok(read("products.html").includes(studio + "/spacer-ring/#plate"));
    assert.match(read("products.html"), /No stocked products are listed yet/);
    assert.match(read("products/speaker-spacer-rings.html"), /Digital reference/);
    assert.match(read("orders.html"), /\$60 or more after discounts/);
    assert.match(read("orders.html"), /Below \$60, Studio calculates shipping/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});
