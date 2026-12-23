"""Customer copy, route definitions and reusable editorial components."""
from pathlib import Path

PARTS = Path(__file__).parent / "partials"
STUDIO = "https://shop.hallintegratedsystems.com/"
LAB = STUDIO + "spacer-ring/#design"
RING = "products/speaker-spacer-rings.html"
ARCHIVE = "products/his-ca-001a-cable-comb.html"
PAGES = {
    "index.html": ("Custom automotive audio components & installation hardware", "Your audio. Your dimensions. No compromises. Configure custom automotive audio hardware around your installation and explore the geometry in 3D in @STUDIO_NAME."),
    "products.html": ("Custom audio components & product families", "Explore Ready-to-Ship hardware and customize speaker spacer rings in Studio. Browse mounting plates, angled adapters, amplifier brackets and cable management by development status."),
    RING: ("Custom speaker spacer rings", "Set the outside diameter, opening diameter and exact design height of a car speaker spacer. Preview the ring in @STUDIO_NAME."),
    "studio.html": ("Inside @STUDIO_NAME", "Enter your dimensions, explore supported features, rotate a spacer ring in 3D or lay out a speaker mounting plate. Save a project and refine it as your installation takes shape."),
    "measurement-guide.html": ("Speaker spacer measurement & fitment guide", "Measure speaker basket clearance, the mounting footprint and the available height between door hardware and trim before configuring a spacer ring."),
    "installers.html": ("Custom audio hardware for installers", "Document vehicle clearances, compare mounting patterns and save a component design in @STUDIO_NAME. Contact the team with a professional fitment inquiry."),
    "about.html": ("About @BRAND_NAME", "Meet Hall Integrated Systems, LLC, the engineering company, manufacturer and legal seller behind this automotive audio hardware."),
    "design-fabrication.html": ("Development & engineering records", "Explore digital ring geometry, photographed spacer samples, a printed cable comb and the earlier engineering decisions behind the hardware."),
    ARCHIVE: ("Printed cable comb & REV-A archive", "See the photographed printed cable comb and revisit the August 2026 four-channel REV-A design decision and CAD study."),
    "contact.html": ("Contact & customer support", "Ask Hall Integrated Systems about speaker spacer measurements, Studio projects, professional inquiries or order support."),
    "orders.html": ("Shipping, orders & returns", "Find order and receipt support, shipping eligibility and help requesting a return from Hall Integrated Systems."),
    "privacy.html": ("Privacy & seller information", "How Hall Integrated Systems, LLC handles website inquiries, Microsoft Clarity analytics and customer support."),
    "sitemap.html": ("Site directory", "Find the products, Studio, measurement guide, engineering records and support pages."),
    "404.html": ("Page not found", "Find your way back to the @BRAND_NAME product catalog or @STUDIO_NAME.")
}


def link(text, url, kind="text-link", arrow="→"):
    return f'<a class="{kind}" href="{url}">{text} <span aria-hidden="true">{arrow}</span></a>'


def actions(launch=False):
    return '<div class="actions">' + link("Configure &amp; price a ring" if launch else "Explore the ring in Studio", "@LAB", "button", "↗") + '</div>'


def availability(launch):
    msg = ("Order one ring or more in supported sizes. Check your measurements before ordering."
           if launch else "Explore and save designs now. Ordering is not open yet.")
    return f'<p class="availability"><i aria-hidden="true"></i>{msg}</p>'


def hero(title, lead, visual="", extras="", crumb="", brand_intro=""):
    return f'<section class="hero {"split" if visual else "compact"}"><div class="wrap hero-grid"><div class="hero-copy">{crumb}{brand_intro}<h1>{title}</h1><p class="lead">{lead}</p>{extras}</div>{visual}</div></section>'


def crumb(parent="Products", url="products.html"):
    return f'<div class="crumb"><a href="@/{url}">{parent}</a> / Spacer rings</div>'


def plate():
    return """<figure class="plate">
<div class="plate-head"><span>Spacer ring</span><span>Isometric view</span></div>
<div class="render"><img src="@/assets/field/ring-render.webp" width="800" height="450" fetchpriority="high" alt="Graphite digital rendering of the circular 17 millimeter reference spacer"></div>
<figcaption><span>Digital reference</span><span>Example height <b>17.00</b> mm</span></figcaption></figure>"""


def section(title, body, intro="", cls=""):
    return f'<section class="section wrap {cls}"><h2>{title}</h2>{("<p class=section-lead>"+intro+"</p>") if intro else ""}{body}</section>'


def rows(items):
    return '<dl class="rows">' + "".join(f'<div><dt>{name}</dt><dd>{copy}</dd></div>' for name, copy in items) + '</dl>'


def photo(file, alt, caption):
    return f'<figure class="photo"><img src="@/{file}" loading="lazy" alt="{alt}"><figcaption>{caption}</figcaption></figure>'


def spotlight(title, copy, destination, label, cls=""):
    return f'<section class="spot {cls}"><div class="wrap"><div><h2>{title}</h2><p>{copy}</p></div>{link(label,destination,"button inverse")}</div></section>'


def dimension_diagram():
    # Orthographic projections share the reference model's proportions. All dimensions are nominal.
    return """<figure class="diagram"><svg viewBox="0 0 450 325" role="img" aria-labelledby="projection-title">
<title id="projection-title">Top and edge views of the reference ring. The outside diameter spans the full circle, the opening spans the inner circle and the height spans the two flat faces.</title>
<defs><marker id="arrow" viewBox="0 0 7 6" refX="6" refY="3" markerWidth="7" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L7 3 0 6Z" fill="#244de0"/></marker></defs>
<g stroke="#19202b" fill="#bac7df" stroke-width="1.5"><path fill-rule="evenodd" d="M205 28a96 96 0 1 1 0 192a96 96 0 1 1 0-192 M205 42a82 82 0 1 1 0 164a82 82 0 1 1 0-164"/><rect x="109" y="259" width="192" height="20"/></g>
<g stroke="#7f90ac" fill="none" stroke-dasharray="5 5"><path d="M205 17v213M96 124h218M96 269h218"/></g>
<g stroke="#244de0" fill="none"><path d="M109 125v109m192-109v109M304 259h53m-53 20h53"/><g marker-start="url(#arrow)" marker-end="url(#arrow)"><path d="M109 231h192M123 112h164M345 259v20"/></g></g>
<g fill="#173aaf" font-family="monospace" font-size="17" font-weight="bold" text-anchor="middle"><text x="205" y="104">OPENING Ø</text><text x="205" y="248">OUTSIDE Ø</text><text x="378" y="292">HEIGHT</text></g></svg>
<figcaption>Digital reference · Dimensions in millimeters
<dl class="drawing-values"><div><dt>Outside Ø</dt><dd>166.116</dd></div><div><dt>Opening Ø</dt><dd>142.24</dd></div><div><dt>Thickness</dt><dd>17.00</dd></div></dl></figcaption></figure>"""


def dim_guide():
    return '<div class="editorial">' + dimension_diagram() + '<div>' + rows([
        ("Outside diameter", "Measure the largest circular footprint that sits flat against the mounting surface. Check for raised ribs and fasteners around its edge."),
        ("Opening diameter", "Measure the opening the speaker basket needs below its flange. Check the basket profile at the depth where it enters the ring."),
        ("Height (thickness)", "Measure the distance between the two mounting faces. Raising the speaker adds clearance behind the basket and uses space under the grille.")
    ]) + '</div></div>'


def open_studio():
    return '<div class="actions">' + link("Open @STUDIO_NAME", "@STUDIO", "button", "↗") + '</div>'


def comb_photo():
    return photo("assets/field/printed-cable-comb.webp",
                 "Printed black cable comb on its mounting base, with a row of circular cable openings",
                 "HIS-CA-001A · Photographed printed cable comb")


def product_cards(launch):
    ring_status = "Supported configurations available" if launch else "Prelaunch · Designer available"
    cards = [
        ("Speaker spacer rings", ring_status, "prototype.webp",
         "Two blue printed speaker spacer samples", "Set the footprint, opening and exact design height.",
         "Explore spacer rings", "@/" + RING),
        ("Speaker mounting plates", "Design tool available", "mounting-plate.webp",
         "Digital mounting plate layout showing the center opening and fastener patterns",
         "Lay out the speaker and factory mounting patterns on one plate.", "Explore the plate tool", "@PLATE"),
        ("Cable management", "Development · Printed prototype", "printed-cable-comb.webp",
         "Black printed cable comb with a row of cable openings on its mounting base",
         "A printed cable comb for organizing runs along an installation panel.", "View the cable comb", "@/" + ARCHIVE),
    ]
    items = []
    for name, status, filename, alt, description, label, url in cards:
        items.append(f'<article><div class="path-art"><img src="@/assets/field/{filename}" loading="lazy" alt="{alt}"></div>'
                     f'<p class="family-state">{status}</p><h3>{name}</h3><p>{description}</p>{link(label,url)}</article>')
    return '<div class="paths family-cards">' + "".join(items) + '</div>'


def home(launch, brand_intro=""):
    lead = ("Design custom automotive audio components around your installation. "
            "Choose the dimensions and supported features, then see your design in 3D.")
    if launch:
        lead = ("Build a speaker spacer ring to your measurements. Enter the outside diameter, "
                "opening and thickness to see the ring in 3D and check the price.")
    pricing = ("Order online in supported sizes, starting with one ring." if launch else
               "At launch, commercially supported configurations will show a calculated price as you design. Ordering is not open yet.")
    intro = hero("Your audio.<br><em>Your dimensions.</em><br>No compromises.", lead, plate(),
                 (actions(True) if launch else open_studio()) + link("Explore components", "@/products.html") + f'<p class="availability">{pricing}</p>',
                 brand_intro=brand_intro)
    families = section("Choose your component.", product_cards(launch) + link("Browse all product families", "@/products.html"),
                       "Start with a speaker spacer ring, explore a mounting plate layout or follow a component in development.")
    return intro + families + spotlight("Take the measurements to Studio.",
        "Measure the footprint, opening and clearance at the installation point. Your measurements become the starting dimensions for the design.",
        "@/measurement-guide.html", "Open the measurement guide")


def family_list():
    families = [
        ("Mounting plates", "Design tool available · Hardware in development",
         "Model a speaker mounting plate with separate speaker and factory screw patterns.", link("Open plate designer","@PLATE")),
        ("Angled speaker adapters", "In development",
         "An angled mounting face would let an installer change the direction a speaker faces.", ""),
        ("Amplifier brackets", "In development",
         "Brackets and standoffs for positioning electronics around vehicle structure and preserving service access.", ""),
        ("Cable management", "Printed prototype · In development",
         "A physical cable-comb print is documented alongside the earlier four-channel CAD study.", link("View the printed cable comb","@/"+ARCHIVE)),
    ]
    return '<div id="mounting-routing"><dl class="rows catalog-rows">' + "".join(
        f'<div><dt>{name}</dt><dd><span class="family-state">{status}</span><p>{desc}</p>{action}</dd></div>'
        for name, status, desc, action in families) + '</dl></div>'


def products(launch, stock_feed):
    status = "Available to order · Supported configurations" if launch else "Prelaunch · Studio designer available"
    ring = f'<section id="speaker-fitment" class="wrap feature">{plate()}<div><p class="family-state">{status}</p><h2>Custom speaker spacer rings</h2><p>Set the mounting footprint, basket opening and height independently. Rotate the preview to inspect your design.</p>{link("Explore spacer rings","@/"+RING)}{availability(launch)}</div></section>'
    paths = '<div class="actions">' + link("Customize in Studio", "@LAB", "button", "↗") + '</div>' + link("Ready-to-Ship", "#ready-to-ship", arrow="↓")
    stock_status = "Check back for current stock availability." if stock_feed else "No stocked products are listed yet."
    stocked = ('<section id="ready-to-ship" class="soft"><div class="section wrap"><h2>Ready-to-Ship</h2>'
               '<p class="section-lead">Looking for a fixed size? Stock listings show the dimensions and pack size so you can compare them with your installation.</p>'
               f'<div id="stock-listings" data-designer="@LAB"><p class="availability">{stock_status}</p></div>'
               + link("Design a ring with your measurements", "@LAB") + '</div></section>')
    return (hero("Custom audio<br><em>components.</em>", "Set your own dimensions in Studio, or check Ready-to-Ship availability for fixed-size hardware.", extras=paths)
            + ring + stocked + section("Mounting, alignment &amp; routing", family_list())
            + '<section class="soft"><div class="wrap feature">' + comb_photo() + '<div><h2>Inside the cable-comb project</h2><p>See the physical print and the earlier engineering decisions about cable spacing, retention and mounting.</p>'
            + link("Read the development record","@/"+ARCHIVE) + '</div></div></section>')


def product(launch):
    lead = ("Need more clearance behind your speaker? Choose the outside diameter, opening and thickness. "
            "Check the space under your grille, then preview your ring and see the price in Studio."
            if launch else "Move a speaker outward while keeping the basket opening and mounting footprint under your control. Specify all three dimensions independently.")
    return hero("Custom speaker<br><em>spacer rings.</em>", lead, plate(), actions(launch) + link("Measurement guide","@/measurement-guide.html") + availability(launch), crumb()) + section("Three dimensions define the ring.", dim_guide()) + f'<section class="soft"><div class="wrap feature">{photo("assets/field/prototype.webp","Two blue printed prototype rings sitting side by side","Development photograph · Early spacer-ring print samples")}<div><h2>The 17.00 mm reference</h2><p>The digital reference has a 166.116 mm outside diameter, a 142.24 mm opening and a 17.00 mm design height. Use it to see how a design is described. Physical dimensions and vehicle fit require their own checks.</p><p>The blue rings pictured here are earlier development samples. Material and production qualification are separate from the digital reference.</p>{link("View development records","@/design-fabrication.html")}</div></div></section>' + spotlight("Check both sides of the speaker.", "Work through rear clearance and grille clearance before settling on a spacer height.", "@/measurement-guide.html", "Measure the installation")


def guide():
    return hero("Measure for a<br><em>speaker spacer.</em>", "Measure at the actual mounting face. Use these dimensions in @STUDIO_NAME to design around the basket, the door structure and the space behind the grille.") + section("Record these three dimensions", dim_guide()) + section("Check the full installation envelope", rows([
        ("Behind the speaker", "With the vehicle safely parked, account for the glass through its full travel, the regulator, connectors, terminals and wiring. Follow the vehicle service procedure for trim and door electronics."),
        ("In front of the speaker", "Allow for the speaker surround and its movement, grille depth, trim clips and any gasket stack. Check clearance with the trim in its installed position."),
        ("On the mounting face", "Confirm the footprint sits on a continuous bearing surface. Record the screw pattern, available thread engagement and any gasket thickness separately. A circular preview does not establish hole alignment."),
        ("Before installation", "Compare the model against the speaker drawing and your measured opening. Dry-fit the assembly and check every clearance before final fastening.")
    ]), "Measure in a single unit and record the smallest clearance at each obstruction. Keep a sketch with your project.") + spotlight("Bring your measurements into @STUDIO_NAME.", "Start with the outside diameter, then enter the opening and your chosen height.", "@LAB", "Open the ring designer")


def studio_workspace():
    return """<figure class="workspace"><div class="workspace-bar"><span>Studio workspace</span><span>3D view</span></div>
<img src="@/assets/field/studio-workspace.webp" width="905" height="409" alt="Studio shows the opening measurement across the ring beside the editable opening diameter">
<figcaption>Configurator preview · Opening diameter selected</figcaption></figure>"""


def studio(launch):
    lead = ("Choose a component and enter the dimensions you measured in the vehicle. "
            "Rotate the ring in 3D or lay out the two mounting patterns of a speaker plate.")
    pricing = ("For supported rings, Studio shows your price and lets you order online. Check the shipping cost and order total before paying." if launch else
               "When ordering opens, Studio will calculate prices immediately for commercially supported configurations.")
    return (hero("@STUDIO_NAME.", lead, studio_workspace(), (actions(True) if launch else open_studio()) + availability(launch))
            + section("From the installation to a design", rows([
                ("Choose your geometry", "For a spacer ring, set outside diameter, opening and thickness. For a mounting plate, define the speaker and factory fastener patterns."),
                ("Inspect the design", "Rotate the ring, compare top and side views, and check the measurements against the actual speaker and mounting surface."),
                ("Save a revision", "Keep the project with your installation measurements. Reopen and revise it as the job changes."),
                ("Calculated pricing", pricing)]))
            + spotlight("Start with a measured part.", "Use the guide to record the footprint and clearances before you enter dimensions.", "@/measurement-guide.html", "Measurement guide"))


def installers(launch):
    return hero("For installers.", "Keep a repeatable fitment record from the first door measurement to the next revision. Use @STUDIO_NAME to size a spacer or lay out a mounting plate for the job.", photo("assets/products/website-photo-edits/his-amplifier-drawer-functional-tray-v3.jpg","Automotive amplifier and electronics mounting tray prototype","Retouched prototype photograph · Electronics mounting tray"), open_studio() + link("Professional inquiries","@/contact.html")) + section("What to keep with the job", rows([
        ("Vehicle &amp; position", "Record year, make, model, trim and speaker location. Include any factory adapter or trim differences between sides."),
        ("Speaker &amp; dimensions", "Keep the speaker part number, manufacturer’s drawing, measured opening, footprint and clearance envelope. Identify units on each measurement."),
        ("Revision &amp; handoff", "Save the project when dimensions change. Include the revision, quantity and the unresolved constraint when you contact the team.")
    ])) + spotlight("Discuss a shop project.", "For repeat configurations, unusual door geometry or a development inquiry, include the measurements and the specific fit question.", "@/contact.html", "Contact support")


def development():
    return hero("Development records.", "Follow the evidence behind the hardware, from digital reference geometry to photographed print samples and earlier design decisions.") + section("Spacer-ring development", '<div class="editorial">' + photo("assets/field/prototype.webp","Blue spacer-ring development prints photographed together","October 2026 · Photographed print samples") + '<div>'+rows([
        ("Digital reference", "The 17.00 mm reference describes a design height. The model illustrates outside diameter, opening and height as independent inputs."),
        ("Physical samples", "Early print photographs document that sample rings were made. Each new geometry, material and installation still needs its own evaluation."),
        ("Commercial status", "Availability is specific to the configuration offered in Studio. See the product page for current ordering information. "+link("Spacer-ring details","@/"+RING))])+'</div></div>') + section("Historical engineering archive", rows([("August 2026 · HIS-CA-001A", "A four-channel speaker cable-comb direction, documented through a REV-A decision and a CAD work-in-progress capture. "+link("Open the original dossier","@/"+ARCHIVE))]))


def about():
    return hero("About @BRAND_NAME.", "Hall Integrated Systems, LLC engineers and manufactures automotive audio hardware around the dimensions of individual installations. Speaker spacer rings are the first product family.", photo("assets/field/founder.webp","Tyler Hall, founder of Hall Integrated Systems","Tyler Hall · Founder, Hall Integrated Systems"), link("Explore the hardware","@/products.html")) + section("Built around installation constraints", rows([
        ("The starting point", "Speaker baskets, trim panels and mounting surfaces rarely leave the same clearances. HIS develops parts around those measured constraints."),
        ("The company", "Founder Tyler Hall brings an aviation-informed approach to recording design decisions, inspecting evidence and revising hardware."),
        ("The seller", "Hall Integrated Systems, LLC is the legal seller, engineering company and manufacturer. Contact the company directly for product and order support. "+link("Contact HIS","@/contact.html"))
    ]))


def orders(launch, order_url=""):
    shipping = ("You can order a single ring. There is no minimum merchandise spend. Standard shipping is free to eligible addresses in the contiguous US and Washington, DC, when your merchandise total is $60 or more after discounts. Below $60, Studio calculates shipping for your destination. Review the total before you pay." if launch else "Commercial ordering is not open. At launch, the intended offer has no minimum merchandise spend. Eligible contiguous-US and District of Columbia destinations qualify for free standard shipping at $60 in merchandise after discounts. Below $60, shipping is calculated for the destination.")
    lead = "For help with a project or an order, contact Hall Integrated Systems, LLC and include the relevant project or order reference."
    extras = ""
    if order_url:
        lead = "Verify the email you used at checkout to see your orders."
        extras = '<div class="actions">' + link("My orders", order_url, "button", "↗") + '</div>'
    return hero("Shipping, orders<br>&amp; returns.", lead, extras=extras) + section("Customer information", rows([
        ("Shipping eligibility", shipping),
        ("Receipt &amp; order help", "Keep your confirmation and receipt. If you need help recovering an order, use the receipt recovery option provided with your Studio order or contact support with the order reference and the email used for checkout."),
        ("Changes or cancellations", "Contact support promptly with your order reference and the change you need. Support will check the order’s current status and available options."),
        ("Returns &amp; product concerns", "Contact HIS before sending a part back. Include the order reference, the affected item and a description of the issue so support can provide the applicable instructions.")
    ])) + spotlight("Need help with an order?", "Use the support form and include your order reference if available.", "@/contact.html", "Get order support")


def render_body(route, launch, stock_feed=False, brand_intro="", order_url=""):
    if route == "index.html": return home(launch, brand_intro)
    if route == "products.html": return products(launch, stock_feed)
    if route == RING: return product(launch)
    if route == "studio.html": return studio(launch)
    if route == "installers.html": return installers(launch)
    if route == "measurement-guide.html": return guide()
    if route == "design-fabrication.html": return development() + section("Printed cable comb", comb_photo() + link("Open the cable-comb record","@/"+ARCHIVE), cls="comb-record") + section("Earlier planning records", (PARTS / "history.html").read_text(encoding="utf-8"))
    if route == "about.html": return about()
    if route == "orders.html": return orders(launch, order_url)
    if route == ARCHIVE:
        latest = hero("Printed cable comb.", "The HIS-CA-001A cable-management project explores how to organize a bank of cables on a mounting panel. The photograph shows a physical print. This family is in development.", comb_photo())
        archive_note = '<aside class="archive-note"><div class="wrap">August 2026 archive · The four-channel REV-A study below records the design and open questions at that time.</div></aside>'
        return latest + archive_note + '<div class="dossier wrap">' + (PARTS / "archive.html").read_text(encoding="utf-8") + '</div>'
    if route == "contact.html":
        return hero("Contact &amp; support.", "Get help with @STUDIO_NAME, ask a component fitment question or discuss a professional installation.") + '<section class="wrap contact-grid"><div><h2>Send an inquiry</h2><p>For fitment questions, include the speaker model, vehicle location and the dimensions you have. For an existing order, include your order reference.</p><p>You can also email <a href="mailto:info@hallintegratedsystems.com">info@hallintegratedsystems.com</a>.</p></div>' + (PARTS / "contact-form.html").read_text(encoding="utf-8") + '</section>'
    if route == "privacy.html":
        return hero("Privacy &amp; seller information.", "Hall Integrated Systems, LLC operates this website and handles product and support inquiries.") + section("Website information", rows([
            ("Contact &amp; support", "The contact form collects your name, email address, subject and message. The Azure-hosted contact service and Microsoft 365 mail services deliver your message to HIS to answer your inquiry. Hall Integrated Systems does not sell personal information."),
            ("Analytics", 'The public corporate website uses Microsoft Clarity to understand interaction patterns such as clicks and scrolling. Microsoft may process this information under its <a href="https://privacy.microsoft.com/en-us/privacystatement">Privacy Statement</a>.'),
            ("Orders &amp; payments", "The corporate website directs customers to Studio. Payment details are handled through the checkout flow when ordering is available."),
            ("Questions", 'Contact <a href="mailto:info@hallintegratedsystems.com">info@hallintegratedsystems.com</a> about this website or your inquiry.')
        ]))
    if route == "sitemap.html":
        return hero("Site directory.", "Explore products, design tools, company records and support.") + section("Pages", '<ul class="directory">' + "".join('<li>'+link(title, "@/"+path)+'</li>' for path,(title,_) in PAGES.items() if path not in ["sitemap.html","404.html"])+'</ul>')
    if route == "404.html":
        return hero("Page not found.", "That address may have moved. Explore the products or open Studio to continue your project.", extras=link("Find a product", "@/products.html", "button"))
    raise KeyError(route)
