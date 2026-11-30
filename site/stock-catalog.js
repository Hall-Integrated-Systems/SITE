// Read-only consumer of the approved storefront projection. See docs/stock-catalog.md.
const feedPath = "/api/catalog/ready-to-ship";
const maxLifetimeMs = 5 * 60 * 1000;
const dimensions = ["outerDiameterMm", "innerDiameterMm", "thicknessMm"];
const price = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" });

function hasFields(value, fields) {
  return value !== null && typeof value === "object" && !Array.isArray(value) &&
    Object.keys(value).length === fields.length && fields.every(field => Object.hasOwn(value, field));
}

function validLabel(value) {
  return typeof value === "string" && value.length > 0 && value.length <= 100 &&
    value.trim() === value && !/[\u0000-\u001f\u007f]/.test(value);
}

function validGeometry(geometry) {
  if (!hasFields(geometry, ["kind", ...dimensions]) || geometry.kind !== "flat-undrilled-ring-v1") return false;
  if (!dimensions.every(key => typeof geometry[key] === "string" && /^(?:0|[1-9]\d{0,3})(?:\.\d{1,3})?$/.test(geometry[key]))) return false;
  // Keep the same mm comparisons as the ring designer's validateDimensions.
  const [outer, inner, height] = dimensions.map(key => Number(geometry[key]));
  return outer >= 2 && outer <= 1000 && inner >= 1 && inner <= outer - 0.4 &&
    height >= 0.2 && height <= 250;
}

function validOffer(offer) {
  const fields = ["sku", "revision", "publicationStatus", "geometry", "material", "finish",
    "unitsPerPack", "priceUsdCents", "availability"];
  return hasFields(offer, fields) && offer.publicationStatus === "approved" &&
    [offer.sku, offer.revision, offer.material, offer.finish].every(validLabel) &&
    Number.isSafeInteger(offer.unitsPerPack) && offer.unitsPerPack >= 1 &&
    Number.isSafeInteger(offer.priceUsdCents) && offer.priceUsdCents > 0 &&
    ["in_stock", "out_of_stock"].includes(offer.availability) && validGeometry(offer.geometry);
}

function utcTime(value) {
  if (typeof value !== "string" || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{3})?Z$/.test(value)) return NaN;
  const time = Date.parse(value);
  if (!Number.isFinite(time)) return NaN;
  const normalized = value.includes(".") ? value : value.replace("Z", ".000Z");
  return new Date(time).toISOString() === normalized ? time : NaN;
}

export function readStockProjection(payload, now = Date.now()) {
  if (!hasFields(payload, ["version", "asOf", "expiresAt", "offers"]) || payload.version !== 1 ||
      !Array.isArray(payload.offers)) return null;
  const asOf = utcTime(payload.asOf);
  const expiresAt = utcTime(payload.expiresAt);
  if (!(asOf <= now && now < expiresAt && expiresAt - asOf <= maxLifetimeMs)) return null;
  const seen = new Set();
  for (const offer of payload.offers) {
    if (!validOffer(offer)) return null;
    const identity = offer.sku.toUpperCase();
    if (seen.has(identity)) return null;
    seen.add(identity);
  }
  return { offers: payload.offers, expiresAt };
}

export function ringDesignerUrl(designer, geometry) {
  if (!validGeometry(geometry)) throw new Error("Unsupported ring geometry");
  const url = new URL(designer);
  url.search = "";
  url.searchParams.set("preset", "ring-v1");
  for (const key of dimensions) url.searchParams.set(key, geometry[key]);
  url.hash = "design";
  return url.href;
}

function element(tag, content, className) {
  const node = document.createElement(tag);
  if (content) node.textContent = content;
  if (className) node.className = className;
  return node;
}

function renderOffers(container, offers) {
  if (!offers.length) {
    container.replaceChildren(element("p", "No stocked products are listed yet.", "availability"));
    return;
  }
  const list = element("dl", "", "rows catalog-rows");
  for (const offer of offers) {
    const { outerDiameterMm, innerDiameterMm, thicknessMm } = offer.geometry;
    const row = element("div");
    const detail = element("dd");
    const availability = offer.availability === "in_stock" ? "In stock" : "Out of stock";
    const unit = offer.unitsPerPack === 1 ? "ring" : "rings";
    detail.append(
      element("span", availability, "family-state"),
      element("p", "Outside Ø " + outerDiameterMm + " mm · Opening Ø " + innerDiameterMm + " mm · Height " + thicknessMm + " mm"),
      element("p", offer.material + " · " + offer.finish + " · Undrilled"),
      element("p", price.format(offer.priceUsdCents / 100) + " per pack of " + offer.unitsPerPack + " " + unit),
      element("p", "SKU " + offer.sku + " · Rev " + offer.revision)
    );
    const customize = element("a", "Customize in Studio", "text-link");
    customize.href = ringDesignerUrl(container.dataset.designer, offer.geometry);
    customize.setAttribute("aria-label", "Customize in Studio using dimensions from " + offer.sku);
    detail.append(customize);
    row.append(element("dt", "Speaker spacer ring"), detail);
    list.append(row);
  }
  container.replaceChildren(list);
}

function mountCatalog(container) {
  const unknown = () => container.replaceChildren(element("p", "We can’t confirm current stock. Please check back.", "availability"));
  let request;
  let expiryTimer;

  function reset() {
    clearTimeout(expiryTimer);
    request?.abort();
    unknown();
  }

  async function refresh() {
    reset();
    if (document.hidden) return;
    const controller = new AbortController();
    request = controller;
    try {
      const response = await fetch(feedPath, {
        cache: "no-store", credentials: "omit", redirect: "error", signal: controller.signal,
        headers: { Accept: "application/json" }
      });
      const mediaType = response.headers.get("Content-Type")?.split(";")[0].trim().toLowerCase();
      if (!response.ok || mediaType !== "application/json") return;
      const snapshot = readStockProjection(await response.json());
      if (!snapshot || controller.signal.aborted) return;
      renderOffers(container, snapshot.offers);
      expiryTimer = setTimeout(refresh, snapshot.expiresAt - Date.now());
    } catch {
      // No current public projection. Keep the neutral state and the ordinary Studio path.
    }
  }

  window.addEventListener("pagehide", reset);
  window.addEventListener("pageshow", event => { if (event.persisted) refresh(); });
  document.addEventListener("visibilitychange", refresh);
  refresh();
}

if (typeof document !== "undefined") {
  const container = document.getElementById("stock-listings");
  if (container) mountCatalog(container);
}
