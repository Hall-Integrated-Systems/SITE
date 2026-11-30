# Ready-to-Ship catalog contract v1

The Products page has two entry points. Customize in Studio opens the existing custom ring designer. Ready-to-Ship lists approved fixed-size packs. The default build, branded prelaunch build and private launch-copy build all render the empty stock section without contacting an inventory or pricing system.

## Ownership and promotion

Astra’s November 29 stock research uses the fields below. The research file stays in the private research workspace. Its four proposals have zero authorized units. The 17.00 mm design reference and the photographed cable comb have separate development uses.

| Source | Use when preparing an approved offer |
| --- | --- |
| Research `sku`, `rank`, `form` | Track a candidate privately. Confirm the identity of the qualified finished item and sellable revision in management before publication. The candidate identifier alone cannot join an offer to inventory. |
| `od_mm`, `opening_mm`, `height_mm` | After engineering approves the fixed geometry and revision, map to `outerDiameterMm`, `innerDiameterMm`, `thicknessMm`. Preserve nominal dimensions in mm. `wall_mm` is derived. |
| Research `material` | Establish the qualified production material and finish for that variant. Publish only their approved customer-facing names. |
| `proposed_opening_units_after_approval`, `current_authorized_units` | Planning and authorization only. Neither supplies pack size or real available stock. A two-up build plate does not define a retail pair. |
| Speaker/vehicle evidence | Keep the source, exact model and revision, measured or documented dimensions, vehicle/trim/location where relevant, verification method and approval with the private research record. V1 has no public compatibility field. |
| HIS management | Resolve the stable item ID, its current SKU and the approved sellable revision. Keep the ID, rename history and inventory joins server-side. Resolve the selling unit and `unitsPerPack` explicitly. |
| Inventory and retail authority | Derive available-to-promise packs using the applicable fulfillment location, eligible released stock, existing reservations and holds. Supply the current approved retail price for precisely that pack and revision. Omit any variant with unknown availability, missing price or incomplete qualification. |

The inspected HIS-MGR migrations `db/sqlserver/migrations/0001_inventory.sql` and `0001_stock.sql` define the item master, lots, receipts and stock transactions. Those records include private operational data. The storefront consumes a public projection. It owns no inventory records, reservations, transaction ledger or retail price calculation.

## Read-only projection

The reserved route is a same-origin `GET /api/catalog/ready-to-ship`. A future producer must authorize and select the publishable fields server-side before sending any bytes to the browser. The client requests JSON without credentials and rejects redirects. Send `Content-Type: application/json` and `Cache-Control: no-store`. No provider is connected in this release candidate.

The top-level JSON object has exactly four fields.

| Field | Meaning |
| --- | --- |
| `version` | Integer `1`. A new geometry or incompatible change requires a new contract version. |
| `asOf`, `expiresAt` | UTC ISO timestamps ending in Z, with whole seconds or three fractional digits. The snapshot must already be effective and expires within five minutes of `asOf`. Base its validity on the underlying inventory and price evidence. Regenerating a timestamp cannot make an old source reading current. |
| `offers` | Array of approved public packs. A current empty array is a known empty listing. An unavailable or untrustworthy source returns an error, never a fabricated empty snapshot. |

Each offer has these exact fields. Identity, material and finish are nonempty display strings up to 100 characters.

| Field | Meaning |
| --- | --- |
| `sku`, `revision` | Approved customer-facing SKU and revision of the packed finished item. Exactly one current revision per SKU per snapshot. |
| `publicationStatus` | Must be `approved`. Supply or publication approval can be withdrawn independently of Studio ordering. |
| `geometry` | Object with `kind: "flat-undrilled-ring-v1"` and exactly three decimal strings in millimeters, `outerDiameterMm`, `innerDiameterMm`, `thicknessMm`. Up to three decimal places. Use plain unsigned decimal notation. The bounds match Studio’s ring geometry validator. |
| `material`, `finish` | Approved public variant labels. |
| `unitsPerPack` | Positive integer physical rings in the retail pack. |
| `priceUsdCents` | Positive integer approved **per-pack** USD retail price in cents. |
| `availability` | `in_stock` if at least one complete pack is available to promise, otherwise `out_of_stock` when zero is confirmed. |

The executable reader and URL builder are in [stock-catalog.js](../site/stock-catalog.js). Unknown fields, malformed values, duplicate SKUs, incompatible geometry or stale data suppress the snapshot. Empty listings, confirmed out-of-stock items and an unavailable source have distinct presentations. No row accepts HTML or a seller-supplied destination.

## Studio and release integration

“Customize in Studio” on a stock row creates a new editable design using the established designer origin, path and `#design` fragment. Its entire query consists of `preset=ring-v1`, `outerDiameterMm`, `innerDiameterMm` and `thicknessMm`. Studio independently validates the input. The custom design carries no stock identity, material, fitment assertion, price, reserved quantity or payment state. A confirmed out-of-stock row can still open its geometry. New geometries that require holes, angles or mounting features need a lossless Studio contract before gaining this action.

The site packages the read-only client only when an authorized launch artifact is explicitly staged with `--release`, `--approved-shop-origin` and `--include-stock-feed`. A custom-order launch alone leaves the stock path empty. Keep the stock option off until a qualified first-party producer and compatible Studio are available. Stock purchase will also require a separately authorized commercial flow that revalidates the SKU, revision, pack, retail price and stock and reserves the pack atomically through the owning systems. This change provides no stock checkout route.
