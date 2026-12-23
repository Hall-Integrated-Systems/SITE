"""Render the static website. Default output is the reviewed HIS prelaunch site."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from shutil import copy2, copytree, ignore_patterns
import json
import re
from urllib.parse import urlsplit

from pages import PAGES, render_body, LAB, STUDIO

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://hallintegratedsystems.com/"
UNRULED_STUDIO = "https://studio.unruled.works/"
NAV = [("Products", "products.html"), ("Measurement guide", "measurement-guide.html"),
       ("For installers", "installers.html"), ("About", "about.html")]
FOOTER = [("Explore", [("Products", "products.html"), ("@STUDIO_NAME", "studio.html"),
                       ("Measurement guide", "measurement-guide.html"), ("For installers", "installers.html")]),
          ("Company", [("About @BRAND_NAME", "about.html"), ("Development records", "design-fabrication.html"),
                       ("Contact & support", "contact.html")]),
          ("Customer care", [("Shipping & returns", "orders.html"), ("Privacy", "privacy.html"), ("Sitemap", "sitemap.html")])]

BRAND_FILES = {
    "wordmark": "brand-wordmark.svg", "symbol": "brand-symbol.svg", "social_image": "brand-social.png",
    "wordmark_dark": "brand-wordmark-dark.svg", "symbol_dark": "brand-symbol-dark.svg",
    "hero_logo": "brand-hero.svg", "footer_logo": "brand-footer.svg", "apple_icon": "brand-icon.png",
    "stylesheet": "brand-identity.css",
}
BRAND_TYPE_FILES = {"display_font": "manrope.woff2", "display_font_license": "Manrope-OFL.txt"}
PUBLISHED_BRAND_ASSETS = (*BRAND_FILES.values(), *BRAND_TYPE_FILES.values())


def load_brand(config_path):
    config = json.loads(config_path.read_text(encoding="utf-8-sig"))
    for key in (*BRAND_FILES, *BRAND_TYPE_FILES, "studio_image"):
        if config.get(key):
            config[key] = config_path.resolve().parent / config[key]
    if any(config.get(key) for key in BRAND_TYPE_FILES) and not all(config.get(key) for key in BRAND_TYPE_FILES):
        raise ValueError("Supply both the brand display font and its license.")
    if config.get("stylesheet"):
        missing = BRAND_FILES.keys() - config.keys()
        if missing:
            raise ValueError("Incomplete final identity assets: " + ", ".join(sorted(missing)))
    return config


def navigation_mark(href, name):
    return f"""<picture class="approved-header-logo">
<source media="(max-width: 365px) and (prefers-color-scheme: dark)" srcset="{href('assets/brand-symbol-dark.svg')}">
<source media="(max-width: 365px)" srcset="{href('assets/brand-symbol.svg')}">
<source media="(prefers-color-scheme: dark)" srcset="{href('assets/brand-wordmark-dark.svg')}">
<img src="{href('assets/brand-wordmark.svg')}" width="1208" height="324" alt="{name}">
</picture>"""


def loopback_studio(studio):
    # A preview origin may contain a local port, but no credentials, paths or lookup details.
    root = re.fullmatch(r"https?://(?:localhost|127\.0\.0\.1|\[::1\])(?::([0-9]{1,5}))?/?", studio)
    return bool(root and (not root[1] or 0 < int(root[1]) <= 65535))


def build(out, brand, launch, studio, lab, release=False, stock_feed=False, order_portal=False):
    variant = bool(brand or launch or studio != STUDIO or lab != LAB)
    preview = variant and not release
    brand_name = brand["name"] if brand else "Hall Integrated Systems"
    unruled_store = release and launch and brand_name == "UNRULED" and studio == UNRULED_STUDIO
    if order_portal and not (unruled_store or (preview and loopback_studio(studio))):
        raise ValueError("My orders requires an approved UNRULED release or a loopback Studio preview.")
    order_url = escape(studio.rstrip("/") + "/orders/") if order_portal else ""
    order_link = f'<a href="{order_url}">My orders</a>' if order_url else ""
    if stock_feed and not (release and launch):
        raise ValueError("The stock projection requires a separately staged commercial release.")
    if variant and (out == ROOT or ROOT in out.parents):
        raise ValueError("Preview variants require a separate directory outside the repository.")
    if release and (out == ROOT or (out.exists() and any(out.iterdir()))):
        raise ValueError("Stage a release into a separate empty directory.")
    if not brand and any((out / "assets" / name).exists() for name in PUBLISHED_BRAND_ASSETS):
        raise ValueError("Use a fresh output directory for the HIS artifact.")
    if not stock_feed and (out / "stock-catalog.js").exists():
        raise ValueError("Use a fresh output directory when staging a site without the stock feed.")
    out.mkdir(parents=True, exist_ok=True)
    if stock_feed:
        copy2(ROOT / "site" / "stock-catalog.js", out / "stock-catalog.js")
    if out != ROOT:
        # The Pages publication tree includes generated brand assets. Export only the selected identity.
        copytree(ROOT / "assets", out / "assets", dirs_exist_ok=True,
                 ignore=ignore_patterns("*.md", *PUBLISHED_BRAND_ASSETS))
        for name in ["style.css", "script.js", "CNAME", "studio-contact-bridge.html", "studio-contact-bridge.js", "staticwebapp.config.json"]:
            copy2(ROOT / name, out / name)
    if order_portal:
        copy2(ROOT / "site" / "order-portal.css", out / "order-portal.css")
    (out / "products").mkdir(exist_ok=True)
    studio_name = brand_name + " Studio" if brand else "Hall Design Studio"
    # The public storefront and its Pages origin share an artifact. Preserve the origin's CNAME.
    public_root = "https://unruled.works/" if unruled_store else DOMAIN
    social_asset = "assets/field/social.jpg"

    def identity(value):
        return value.replace("@STUDIO_NAME", studio_name).replace("@BRAND_NAME", brand_name)

    if brand:
        if brand.get("social_image"):
            social_asset = "assets/brand-social.png"
        if brand.get("studio_image"):
            copy2(brand["studio_image"], out / "assets/field/studio-workspace.webp")
        for key, name in (BRAND_FILES | BRAND_TYPE_FILES).items():
            if brand.get(key):
                copy2(brand[key], out / "assets" / name)
    approved_identity = bool(brand and brand.get("stylesheet"))
    brand_label = escape(brand_name + ". " + brand["tagline"]) if brand else ""
    brand_intro = (f'<div class="approved-hero-mark"><img src="@/assets/brand-hero.svg" width="1208" height="324" alt="{brand_label}"></div>'
                   if approved_identity else "")
    public_pages = [p for p in PAGES if p != "404.html"]
    for route, (title, description) in PAGES.items():
        prefix = "../" if "/" in route else ""
        def href(path):
            return prefix + path
        brand_html = ('<img class="wordmark" src="' + href('assets/brand-wordmark.svg') + '" alt="' + escape(brand_name) + '">' if brand else
                      '<img src="' + href("assets/his-mark.png") + '" width="40" height="40" alt="HIS circuit mark"><span>Hall Integrated<br>Systems</span>')
        def nav(label, path):
            current = ' aria-current="page"' if path == route else ''
            return f'<a href="{href(path)}"{current}>{escape(identity(label))}</a>'
        body = identity(render_body(route, launch, stock_feed, brand_intro, order_url)).replace("@/", prefix).replace("@LAB", escape(lab, quote=True)).replace("@STUDIO", escape(studio, quote=True)).replace("@PLATE", escape(studio.rstrip("/") + "/spacer-ring/#plate", quote=True))
        catalog_script = '<script type="module" src="stock-catalog.js"></script>' if stock_feed and route == "products.html" else ''
        canonical = public_root + ("" if route == "index.html" else route)
        def footer_group(label, links):
            first = order_link if label == "Customer care" else ""
            return f"<div><strong>{label}</strong>{first}" + "".join(nav(*item) for item in links) + "</div>"
        foot = "".join(footer_group(*group) for group in FOOTER)
        menu = "".join("<li>" + nav(*item) + "</li>" for item in NAV + [("Contact", "contact.html")])
        if order_link:
            menu += f"<li>{order_link}</li>"
        page_title = escape(identity(title) + " | " + brand_name)
        description = identity(description)
        tagline = '<span class="tagline">' + escape(brand["tagline"]) + '</span>' if brand else ''
        brand_lockup = '<span class="brand-lockup">' + brand_html + tagline + '</span>' if brand else brand_html
        header_mark = navigation_mark(href, escape(brand_name)) if approved_identity else brand_lockup
        footer_mark = (f'<img class="approved-footer-logo" src="{href("assets/brand-footer.svg")}" width="1208" height="324" alt="{brand_label}">'
                       if approved_identity else brand_lockup)
        approved_head = (f'<link rel="stylesheet" href="{href("assets/brand-identity.css")}">\n'
                         f'<link rel="apple-touch-icon" href="{href("assets/brand-icon.png")}">'
                         if approved_identity else "")
        if order_portal:
            approved_head += f'<link rel="stylesheet" href="{href("order-portal.css")}">'
        display_preload = (f'<link rel="preload" as="font" href="{href("assets/manrope.woff2")}" type="font/woff2" crossorigin>\n'
                           if route == "index.html" and brand and brand.get("display_font") else "")
        studio_label = escape(studio_name) if brand else "Open Studio"
        image_alt = (f"{brand_name}. Your audio. Your dimensions. No compromises. " + brand["tagline"] if brand and brand.get("social_image") else "Digital automotive speaker spacer reference")
        brand_home_label = escape(brand_name + (". " + brand["tagline"] if brand else "") + " Home")
        preview_notice = '<aside class="preview-note">Private launch preview · Ordering is disabled.</aside>' if preview and launch else ''
        robots = '<meta name="robots" content="noindex,nofollow">' if preview or route == "404.html" else ''
        # Restrict the retained analytics integration to the actual corporate site.
        analytics = "" if preview else """<script>
if (['hallintegratedsystems.com','www.hallintegratedsystems.com'].includes(location.hostname)) {
window.clarity = window.clarity || function(){(window.clarity.q = window.clarity.q || []).push(arguments)};
const tag = document.createElement('script'); tag.async = true; tag.src = 'https://www.clarity.ms/tag/xa3uw9a04d'; document.head.append(tag);
}
</script>"""
        html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title><meta name="description" content="{escape(description)}">{robots}
<link rel="canonical" href="{canonical}"><meta property="og:type" content="website">
<meta property="og:url" content="{canonical}"><meta property="og:title" content="{page_title}">
<meta property="og:description" content="{escape(description)}"><meta property="og:image" content="{public_root}{social_asset}">
<meta property="og:site_name" content="{escape(brand_name)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{escape(image_alt)}"><meta name="twitter:image" content="{public_root}{social_asset}"><meta name="twitter:image:alt" content="{escape(image_alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#19202B">
<link rel="icon" href="{href('assets/brand-symbol.svg' if brand else 'assets/his-mark.png')}">
<link rel="preload" as="font" href="{href('assets/fonts/instrument-sans.woff2')}" type="font/woff2" crossorigin>
{display_preload}<link rel="stylesheet" href="{href('style.css')}">{approved_head}{analytics}</head><body>
<a class="skip" href="#main">Skip to content</a>
{preview_notice}<header class="site-header"><nav class="navbar wrap" aria-label="Main navigation">
<a class="brand" href="{href('index.html')}" aria-label="{brand_home_label}">{header_mark}</a>
<button class="nav-toggle" aria-controls="primary-navigation" aria-expanded="false" type="button">Menu</button>
<ul class="nav-links" id="primary-navigation">{menu}</ul>
<a class="studio-button" href="{escape(studio)}" aria-label="Open {escape(studio_name)}"><span class="studio-full">{studio_label}</span><span class="studio-short" aria-hidden="true">Studio</span> <span aria-hidden="true">↗</span></a>
</nav></header>
<main id="main" tabindex="-1">{body}</main>
<footer class="site-footer"><div class="wrap footer-grid"><div><a class="brand" href="{href('index.html')}">{footer_mark}</a><p>Automotive audio hardware engineered, manufactured and sold by Hall Integrated Systems, LLC.</p></div>{foot}</div>
<div class="wrap copyright">© 2026 Hall Integrated Systems, LLC.</div></footer>
<script src="{href('script.js')}" defer></script>{catalog_script}</body></html>
"""
        if route == "404.html":
            html = html.replace('<meta charset="utf-8">','<meta charset="utf-8"><base href="/">')
        (out / route).write_text(html, encoding="utf-8", newline="\n")
    records = [f"<url><loc>{public_root}{'' if p == 'index.html' else p}</loc></url>" for p in public_pages]
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(records) + "\n</urlset>\n", encoding="utf-8")
    (out / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if preview else f"User-agent: *\nAllow: /\nSitemap: {public_root}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=ROOT)
    cli.add_argument("--brand-file", type=Path, help="Private JSON containing name, tagline and absolute wordmark, symbol and social_image paths")
    cli.add_argument("--launch-preview", action="store_true", help="Review launch copy only. Studio controls transactions.")
    cli.add_argument("--studio-url", default=STUDIO)
    cli.add_argument("--lab-url", default=LAB)
    cli.add_argument("--release", action="store_true", help="Stage approved public copy in a separate output directory")
    cli.add_argument("--approved-shop-origin", help="Approved permanent commercial Studio HTTPS origin for a launch artifact")
    cli.add_argument("--include-stock-feed", action="store_true", help="Include the read-only approved stock catalog client in a staged commercial release")
    cli.add_argument("--include-order-portal", action="store_true", help="Link My orders to the approved UNRULED Studio release or a loopback Studio preview")
    args = cli.parse_args()
    if args.release and (args.launch_preview or args.studio_url != STUDIO or args.lab_url != LAB):
        cli.error("Release builds require canonical Studio links and cannot use preview overrides.")
    if args.approved_shop_origin:
        origin = urlsplit(args.approved_shop_origin)
        if (not args.release or origin.scheme != "https" or not origin.hostname or
                origin.username is not None or origin.password is not None or origin.path not in ("", "/") or origin.query or origin.fragment):
            cli.error("Supply a permanent HTTPS origin with --release.")
        args.studio_url = f"https://{origin.netloc}/"
        args.lab_url = args.studio_url + "spacer-ring/#design"
    if args.include_stock_feed and not (args.release and args.approved_shop_origin):
        cli.error("The stock feed requires --release and --approved-shop-origin.")
    build(args.out.resolve(), load_brand(args.brand_file) if args.brand_file else None, args.launch_preview or bool(args.approved_shop_origin), args.studio_url, args.lab_url, args.release, args.include_stock_feed, order_portal=args.include_order_portal)
