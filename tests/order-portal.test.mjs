import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { routes } from "./site-fixture.mjs";

const brand = ["--brand-file", "site/brand/unruled/brand.json"];
const studio = "https://studio.unruled.works";
const release = ["--release", ...brand, "--approved-shop-origin", studio];
const portal = "--include-order-portal";

function render(t, args, reject = false) {
  const dir = mkdtempSync(join(tmpdir(), "site-orders-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const result = spawnSync(process.platform === "win32" ? "python" : "python3",
    ["site/build.py", "--out", dir, ...args], { encoding: "utf8" });
  if (result.error) throw result.error;
  if (reject) {
    assert.notEqual(result.status, 0, args.join(" "));
    assert.match(result.stderr, /My orders requires|Release builds require/);
    assert.equal(existsSync(join(dir, "index.html")), false);
    return;
  }
  assert.equal(result.status, 0, result.stderr);
  return route => readFileSync(join(dir, route), "utf8");
}

test("order access stays off by default, including the commercial presentation", t => {
  for (const args of [[], ["--release", ...brand], release]) {
    const read = render(t, args);
    for (const route of routes) assert.doesNotMatch(read(route), /My orders|order-portal\.css|\/orders\//);
    assert.match(read("orders.html"), /Get order support/);
  }
});

test("each UNRULED page links directly to Studio, including nested routes and the 404 page", t => {
  const read = render(t, [...release, portal]);
  const href = 'href="' + studio + '/orders/"';
  assert.ok(read("order-portal.css").length);
  for (const route of routes) {
    const html = read(route);
    const prefix = route.includes("/") ? "../" : "";
    assert.ok(html.includes('href="' + prefix + 'order-portal.css"'), route);
    for (const region of ["nav", "footer"]) {
      const section = html.split("<" + region + " ")[1].split("</" + region + ">")[0];
      assert.ok(section.includes(href + ">My orders</a>"), route + " " + region);
    }
  }
  const help = read("orders.html").split("<main ")[1].split("</main>")[0];
  assert.ok(help.includes(href + ">My orders"));
  assert.match(help, /Verify the email you used at checkout/);
  assert.match(help, /href="contact\.html">Get order support/);
  assert.match(help, /\$60 or more after discounts/);
});

test("private previews accept loopback origins and keep indexing and analytics off", t => {
  for (const origin of ["http://127.0.0.1:8787", "http://localhost:3000", "https://[::1]"]) {
    const read = render(t, ["--studio-url", origin + "/", portal]);
    assert.ok(read("orders.html").includes('href="' + origin + '/orders/"'));
    assert.match(read("robots.txt"), /Disallow: \//);
    assert.doesNotMatch(read("orders.html"), /clarity\.ms/);
  }
});

test("prelaunch releases, wrong brands, unsupported origins and URL data cannot enable the portal", t => {
  for (const args of [
    [], ["--release", ...brand], ["--release", "--approved-shop-origin", studio],
    ["--release", ...brand, "--approved-shop-origin", studio + ".example"],
    [...release, "--studio-url", "http://localhost:8787"],
    ...[studio, "http://localhost.example", "http://127.0.0.1:65536", "http://user@localhost",
        "http://localhost/path", "http://localhost?email=x", "http://localhost/#status"]
      .map(origin => ["--studio-url", origin])
  ]) render(t, [...args, portal], true);
});
