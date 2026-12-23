# Hall Integrated Systems corporate website

Static automotive product discovery, measurement guidance and customer support for hallintegratedsystems.com. The reviewed source is Hall-Integrated-Systems/SITE. The modernization baseline is `de5737f58b4403da71af10b659987df66836de80`.

## Branded release candidate

The two private review configurations build UNRULED as the primary identity. Both use the original Datum artwork, local Instrument Sans and IBM Plex Mono, the tagline, and a branded 1200 × 630 sharing card. The prelaunch homepage sends customers to Studio and distinguishes live design tools from physical product availability. The launch presentation uses a separate copy setting. The public packaging entry retains its existing HIS default pending publication authorization.

## Default static package

Open the checked-in HTML or serve a clean, generated directory. The renderer uses the Python standard library. Pages, typography and product media work without a frontend framework or external asset host.

```powershell
python site/build.py --out public-site
python site/preview.py public-site --port 8764
```

Visit [the local homepage](http://127.0.0.1:8764/). The preview server binds to loopback and serves the site's missing-page design with HTTP 404. For the navigation, content, contact, origin and packaging tests, run `node --test`. After editing shared source, run `python site/build.py` to refresh the checked-in pages.

## Where to edit

| File | Role |
| --- | --- |
| `site/pages.py` | Page inventory, metadata, revised customer copy, public Studio destinations and reusable page sections |
| `site/build.py` | Shared navigation and footer, identity, availability, metadata, crawler files and static packaging |
| `site/partials/` | Historical cable-comb dossier, dated engineering records and existing contact form fields |
| `style.css` | Responsive layout, local font faces, visual tokens, type, focus and component styles |
| `assets/field/` | Ring CAD render, prototype photograph, founder image, configurator detail and social image |
| `assets/fonts/` | Local Latin Instrument Sans and IBM Plex Mono with OFL licenses |
| `script.js` | Mobile navigation, contact handling, Studio handoff and corporate analytics events |
| `studio-contact-bridge.*` and `api/` | Existing Studio integration and separately hosted contact service |
| `staticwebapp.config.json` | Missing-page behavior |
| `tests/` | Corporate route, archive, integration and release-state checks |

The homepage, product catalog, six original supporting/detail routes and the product-family fragment URLs remain addressable. The new product route is `products/speaker-spacer-rings.html`. The Studio introduction, measurement guide, installer page and order support are `studio.html`, `measurement-guide.html`, `installers.html` and `orders.html`.

The catalog pairs Customize in Studio with Ready-to-Ship at `products.html#ready-to-ship`. Both review states have an empty stock section. The [stock catalog contract](docs/stock-catalog.md) maps qualified fixed geometry, pack identity, approved retail pricing and available-to-promise stock from their owners to a read-only listing.

## Presentation and launch configuration

The default static build presents HIS and prelaunch copy. Customers can enter the public Studio at its root or open the spacer configurator at `/spacer-ring/#design`. The plate tool uses `/spacer-ring/#plate`. Studio owns all projects, exports, estimates, prices, checkout, receipts and order management. The corporate site holds no pricing model or customer cart.

Private reviews use the same renderer. Supply an external brand JSON with `name`, `tagline`, `wordmark` and `symbol` (absolute paths to the original SVGs), plus `social_image` for branded sharing and `studio_image` for the matching configurator capture. Use `--brand-file` for identity and `--launch-preview` for launch copy. Each can be selected independently. Use `--studio-url` and `--lab-url` to pair a loopback review with a local Studio. Write preview variants outside the repository. Preview pages carry noindex and exclude analytics. Serve each preview from its own loopback directory.

After separate authorization, a release can be staged in a fresh external directory with `--release`. The approved commercial Studio HTTPS origin is supplied through `--approved-shop-origin`; product calls to action then use the same `/spacer-ring/#design` path as the approved Studio entry. A brand file is independently optional. These options only render static files. The commerce service enforces availability and payment controls.

### My orders

The storefront sends customers to Studio at `/orders/`. Studio verifies the checkout email. The storefront never puts an email, order number or access code in the link. Keep the flag off until verification and order history work on the selected Studio deployment.

For a private preview use `python site/build.py --out ../orders-preview --brand-file site/brand/unruled/brand.json --studio-url http://127.0.0.1:8787/ --lab-url http://127.0.0.1:8787/spacer-ring/#design --include-order-portal`. Substitute the local Studio port as needed. Only loopback origins (localhost, 127.0.0.1 or [::1]) are accepted for previews with this flag.

For authorized staging, add `--include-order-portal` to an UNRULED build with `--release --approved-shop-origin https://studio.unruled.works --brand-file site/brand/unruled/brand.json` and a fresh external output directory. This generates static links in the main navigation, Customer care footer and order help page. Existing workflows leave them off. Run `node --test tests/order-portal.test.mjs tests/ring-release.test.mjs` to check the build.

## Deployment

GitHub Pages serves `hallintegratedsystems.com` from the root of `main`. Render the approved UNRULED prelaunch in a clean directory outside the checkout and commit the generated pages and brand assets to that root for publication. The existing Azure Static Web Apps workflow builds the same prelaunch on main and keeps pull request previews in HIS. The contact API is hosted separately. [UNRULED brand standards](site/brand/unruled/BRAND-STANDARDS.md)

## Asset provenance

The graphite ring is a digital render of the actual 17 mm reference mesh. Outside diameter is 166.116 mm, opening is 142.24 mm, and design height is 17.00 mm. The blue rings are photographed October 11 development samples. The printed cable-comb photograph is a web derivative of the owner-supplied CABLE_COMB_HIS-CA-001A@0.5x.PNG. It accompanies the current development record and is distinct from the four-channel REV-A archive. The mounting plate image comes from the actual digital plate designer. The founder and electronics mounting images derive from existing corporate assets. The Studio illustration is a crop of the working configurator. The measurement drawing uses the reference ring proportions and distinguishes axial thickness from both diameters.
