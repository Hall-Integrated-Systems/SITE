"""Render the static website. Default output is the reviewed HIS prelaunch site."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from shutil import copy2, copytree, ignore_patterns
import json
from urllib.parse import urlsplit

from pages import PAGES, render_body, LAB, STUDIO

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://hallintegratedsystems.com/"
NAV = [("Products", "products.html"), ("Measurement guide", "measurement-guide.html"),
       ("For installers", "installers.html"), ("About", "about.html")]
FOOTER = [("Explore", [("Products", "products.html"), ("Design Studio", "studio.html"),
                       ("Measurement guide", "measurement-guide.html"), ("For installers", "installers.html")]),
          ("Company", [("About HIS", "about.html"), ("Development records", "design-fabrication.html"),
                       ("Contact & support", "contact.html")]),
          ("Customer care", [("Shipping & returns", "orders.html"), ("Privacy", "privacy.html"), ("Sitemap", "sitemap.html")])]


def build(out, brand, launch, studio, lab, release=False):
    variant = bool(brand or launch or studio != STUDIO or lab != LAB)
    preview = variant and not release
    if variant and (out == ROOT or ROOT in out.parents):
        raise ValueError("Preview variants require a separate directory outside the repository.")
    if release and (out == ROOT or (out.exists() and any(out.iterdir()))):
        raise ValueError("Stage a release into a separate empty directory.")
    if not brand and any((out / "assets" / name).exists() for name in ["brand-wordmark.svg", "brand-symbol.svg"]):
        raise ValueError("Use a fresh output directory for the HIS artifact.")
    out.mkdir(parents=True, exist_ok=True)
    if out != ROOT:
        copytree(ROOT / "assets", out / "assets", dirs_exist_ok=True, ignore=ignore_patterns("*.md"))
        for name in ["style.css", "script.js", "CNAME", "studio-contact-bridge.html", "studio-contact-bridge.js", "staticwebapp.config.json"]:
            copy2(ROOT / name, out / name)
    (out / "products").mkdir(exist_ok=True)
    brand_name = brand["name"] if brand else "Hall Integrated Systems"
    if brand:
        copy2(brand["wordmark"], out / "assets/brand-wordmark.svg")
        copy2(brand["symbol"], out / "assets/brand-symbol.svg")
    public_pages = [p for p in PAGES if p != "404.html"]
    for route, (title, description) in PAGES.items():
        prefix = "../" if "/" in route else ""
        def href(path):
            return prefix + path
        brand_html = ('<img class="wordmark" src="' + href('assets/brand-wordmark.svg') + '" alt="' + escape(brand_name) + '">' if brand else
                      '<img src="' + href("assets/his-mark.png") + '" width="40" height="40" alt="HIS circuit mark"><span>Hall Integrated<br>Systems</span>')
        def nav(label, path):
            current = ' aria-current="page"' if path == route else ''
            return f'<a href="{href(path)}"{current}>{label}</a>'
        body = render_body(route, launch).replace("@/", prefix).replace("@LAB", escape(lab, quote=True)).replace("@STUDIO", escape(studio, quote=True)).replace("@PLATE", escape(studio.rstrip("/") + "/spacer-ring/#plate", quote=True))
        canonical = DOMAIN + ("" if route == "index.html" else route)
        foot = "".join('<div><strong>' + label + '</strong>' + "".join(nav(*item) for item in links) + '</div>' for label, links in FOOTER)
        menu = "".join("<li>" + nav(*item) + "</li>" for item in NAV + [("Contact", "contact.html")])
        if brand:
            studio_name = escape(brand_name) + " Studio"
            body = body.replace("Hall Design Studio", studio_name)
            title = title.replace("Hall Design Studio", studio_name)
            description = description.replace("Hall Design Studio", studio_name)
        page_title = escape(f"{title} | {brand_name}")
        tagline = '<p>' + escape(brand["tagline"]) + '</p>' if brand else ''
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
<meta property="og:description" content="{escape(description)}"><meta property="og:image" content="{DOMAIN}assets/field/social.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#19202B">
<link rel="icon" href="{href('assets/brand-symbol.svg' if brand else 'assets/his-mark.png')}">
<link rel="preload" as="font" href="{href('assets/fonts/instrument-sans.woff2')}" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{href('style.css')}">{analytics}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><nav class="navbar wrap" aria-label="Main navigation">
<a class="brand" href="{href('index.html')}" aria-label="{escape(brand_name)} home">{brand_html}</a>
<button class="nav-toggle" aria-controls="primary-navigation" aria-expanded="false" type="button">Menu</button>
<ul class="nav-links" id="primary-navigation">{menu}</ul>
<a class="studio-button" href="{escape(studio)}">Open Studio <span aria-hidden="true">↗</span></a>
</nav></header>
<main id="main" tabindex="-1">{body}</main>
<footer class="site-footer"><div class="wrap footer-grid"><div><a class="brand" href="{href('index.html')}">{brand_html}</a>{tagline}<p>Automotive installation hardware<br>by Hall Integrated Systems, LLC.</p></div>{foot}</div>
<div class="wrap copyright">© 2026 Hall Integrated Systems, LLC.</div></footer>
<script src="{href('script.js')}" defer></script></body></html>
"""
        if route == "404.html":
            html = html.replace('<meta charset="utf-8">','<meta charset="utf-8"><base href="/">')
        (out / route).write_text(html, encoding="utf-8", newline="\n")
    records = [f"<url><loc>{DOMAIN}{'' if p == 'index.html' else p}</loc></url>" for p in public_pages]
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(records) + "\n</urlset>\n", encoding="utf-8")
    (out / "robots.txt").write_text("User-agent: *\nDisallow: /\n" if preview else f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=ROOT)
    cli.add_argument("--brand-file", type=Path, help="Private JSON containing name, tagline and absolute wordmark and symbol paths")
    cli.add_argument("--launch-preview", action="store_true", help="Review launch copy only. Studio controls transactions.")
    cli.add_argument("--studio-url", default=STUDIO)
    cli.add_argument("--lab-url", default=LAB)
    cli.add_argument("--release", action="store_true", help="Stage approved public copy in a separate output directory")
    cli.add_argument("--approved-shop-origin", help="Approved permanent commercial Studio HTTPS origin for a launch artifact")
    args = cli.parse_args()
    if args.release and (args.launch_preview or args.studio_url != STUDIO or args.lab_url != LAB):
        cli.error("Release builds require canonical Studio links and cannot use preview overrides.")
    if args.approved_shop_origin:
        origin = urlsplit(args.approved_shop_origin)
        if (not args.release or origin.scheme != "https" or not origin.hostname or
                origin.username or origin.password or origin.path not in ("", "/") or origin.query or origin.fragment):
            cli.error("Supply a permanent HTTPS origin with --release.")
        args.lab_url = f"https://{origin.netloc}/spacer-ring/#design"
    build(args.out.resolve(), json.loads(args.brand_file.read_text(encoding="utf-8-sig")) if args.brand_file else None, args.launch_preview or bool(args.approved_shop_origin), args.studio_url, args.lab_url, args.release)
