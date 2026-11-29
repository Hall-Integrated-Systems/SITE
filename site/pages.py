"""Customer copy, route definitions and reusable editorial components."""
from pathlib import Path

PARTS = Path(__file__).parent / "partials"
STUDIO = "https://studio.hallintegratedsystems.com/"
LAB = STUDIO + "spacer-ring/#design"
RING = "products/speaker-spacer-rings.html"
ARCHIVE = "products/his-ca-001a-cable-comb.html"
PAGES = {
    "index.html": ("Custom automotive speaker spacers & Design Studio", "Design an automotive speaker spacer around your mounting surface, basket opening and available depth. Explore Hall Design Studio and the fitment guide."),
    "products.html": ("Automotive installation hardware", "Explore custom speaker spacer rings, digital design tools and the development status of automotive mounting and cable-management hardware."),
    RING: ("Custom speaker spacer rings", "Set the outside diameter, opening diameter and exact design height of a car speaker spacer. Preview the ring in Hall Design Studio."),
    "studio.html": ("How Hall Design Studio works", "Learn how to configure, inspect and save a spacer-ring design in the browser with Hall Design Studio."),
    "measurement-guide.html": ("Speaker spacer measurement & fitment guide", "Measure speaker basket clearance, the mounting footprint and the available height between door hardware and trim before configuring a spacer ring."),
    "installers.html": ("Speaker fitment for installers", "Plan repeatable automotive speaker installations. Record mounting dimensions, revise a spacer project in Studio and contact HIS with professional inquiries."),
    "about.html": ("About Hall Integrated Systems", "Meet the Florida company and founder developing original automotive speaker fitment, mounting and routing hardware."),
    "design-fabrication.html": ("Development & engineering records", "Review the digital reference ring, photographed spacer prototypes and the historical HIS cable-comb design record."),
    ARCHIVE: ("HIS-CA-001A cable comb · August 2026 archive", "Read the August 2026 cable-comb dossier, including the REV-A working decision, CAD capture and outstanding physical evaluations."),
    "contact.html": ("Contact & customer support", "Ask Hall Integrated Systems about speaker spacer measurements, Studio projects, professional inquiries or order support."),
    "orders.html": ("Shipping, orders & returns", "Find order and receipt support, shipping eligibility and help requesting a return from Hall Integrated Systems."),
    "privacy.html": ("Privacy & seller information", "How Hall Integrated Systems, LLC handles website inquiries, Microsoft Clarity analytics and customer support."),
    "sitemap.html": ("Site directory", "Find the products, Studio, measurement guide, engineering records and support pages."),
    "404.html": ("Page not found", "Find your way back to the Hall Integrated Systems product catalog or Design Studio.")
}


def link(text, url, kind="text-link", arrow="→"):
    return f'<a class="{kind}" href="{url}">{text} <span aria-hidden="true">{arrow}</span></a>'


def actions(launch=False):
    return '<div class="actions">' + link("Configure &amp; price a ring" if launch else "Explore the ring in Studio", "@LAB", "button", "↗") + '</div>'


def availability(launch):
    msg = ("Studio calculates pricing for supported configurations. No minimum merchandise spend."
           if launch else "Explore and save designs now. Ordering is not open yet.")
    return f'<p class="availability"><i aria-hidden="true"></i>{msg}</p>'


def hero(title, lead, visual="", extras="", crumb=""):
    return f'<section class="hero {"split" if visual else "compact"}"><div class="wrap hero-grid"><div class="hero-copy">{crumb}<h1>{title}</h1><p class="lead">{lead}</p>{extras}</div>{visual}</div></section>'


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


def home(launch):
    return hero("Speaker spacers.<br><em>Your dimensions.</em>", "Need 17 mm of stand-off? Enter that height in Hall Design Studio, then size the opening and outside diameter for your speaker.",
                plate(), actions(launch) + link("View spacer rings", "@/"+RING) + availability(launch)) + section(
        "Start with the install.", '<div class="paths">' +
        '<article><div class="path-art drawing-art">' + dimension_diagram() + '</div><h3>Measure the opening</h3><p>Find the mounting footprint, basket clearance and height your door can accommodate.</p>' + link("Measurement guide","@/measurement-guide.html") + '</article>' +
        '<article><div class="path-art prototype-art"><img src="@/assets/field/prototype.webp" loading="lazy" alt="Two blue spacer-ring prototypes photographed off the print bed"></div><h3>Explore spacer rings</h3><p>Compare the digital reference with early print samples and see what you can configure.</p>' + link("Product details","@/"+RING) + '</article>' +
        '<article><div class="path-art"><img src="@/assets/products/website-photo-edits/his-amplifier-drawer-angle-retouched-v2.jpg" loading="lazy" alt="Retouched photograph of an amplifier mounting prototype"></div><h3>Plan a shop project</h3><p>Keep dimensions with the job and share the mounting constraints behind a fitment question.</p>' + link("For installers","@/installers.html") + '</article></div>') + spotlight(
        "From measurements to a model.", "Enter your dimensions, rotate the preview and save the project for another revision.", "@/studio.html", "How Studio works")


def products(launch):
    return hero("Installation hardware.", "Start with speaker fitment. Explore the ring designer or follow the development records for other mounting and routing hardware.") + f'<section id="speaker-fitment" class="wrap feature"><div>{plate()}</div><div><h2>Custom speaker spacer rings</h2><p>Define the mounting footprint, basket opening and spacing between faces for a circular speaker adapter.</p>{link("Explore spacer rings","@/"+RING)}{availability(launch)}</div></section>' + section(
        "Other product families", '<div id="mounting-routing">' + rows([
            ("Angled speaker adapters", "A development direction for installations that need a tilted mounting face. Ordering is unavailable."),
            ("Mounting plates", "Model a plate that connects a round speaker to a round factory opening with two screw patterns. Physical plates are not offered for sale. "+link("Explore the plate tool","@PLATE")),
            ("Brackets &amp; standoffs", "Mounting concepts for packaging electronics around existing vehicle structure. Development inquiries are welcome."),
            ("Cable management", "The HIS-CA-001A four-wire comb has an archived REV-A working decision and CAD study. "+link("Read the August record","@/"+ARCHIVE))
        ])+'</div>') + spotlight("Have a fitment question?", "Include the speaker model and the obstruction you need to clear.", "@/contact.html", "Contact HIS")


def product(launch):
    return hero("Custom speaker<br><em>spacer rings.</em>", "Move a speaker outward while keeping the basket opening and mounting footprint under your control. Specify all three dimensions independently.", plate(), actions(launch) + link("Measurement guide","@/measurement-guide.html") + availability(launch), crumb()) + section("Three dimensions define the ring.", dim_guide()) + f'<section class="soft"><div class="wrap feature">{photo("assets/field/prototype.webp","Two blue printed prototype rings sitting side by side","Development photograph · Early spacer-ring print samples")}<div><h2>The 17.00 mm reference</h2><p>The digital reference has a 166.116 mm outside diameter, a 142.24 mm opening and a 17.00 mm design height. Use it to see how a design is described. Physical dimensions and vehicle fit require their own checks.</p><p>The blue rings pictured here are earlier development samples. Material and production qualification are separate from the digital reference.</p>{link("View development records","@/design-fabrication.html")}</div></div></section>' + spotlight("Check both sides of the speaker.", "Work through rear clearance and grille clearance before settling on a spacer height.", "@/measurement-guide.html", "Measure the installation")


def guide():
    return hero("Measure for a<br><em>speaker spacer.</em>", "Start at the actual mounting face. A speaker’s nominal size alone leaves out the basket, the door structure and the space behind the grille.") + section("Record these three dimensions", dim_guide()) + section("Check the full installation envelope", rows([
        ("Behind the speaker", "With the vehicle safely parked, account for the glass through its full travel, the regulator, connectors, terminals and wiring. Follow the vehicle service procedure for trim and door electronics."),
        ("In front of the speaker", "Allow for the speaker surround and its movement, grille depth, trim clips and any gasket stack. Check clearance with the trim in its installed position."),
        ("On the mounting face", "Confirm the footprint sits on a continuous bearing surface. Record the screw pattern, available thread engagement and any gasket thickness separately. A circular preview does not establish hole alignment."),
        ("Before installation", "Compare the model against the speaker drawing and your measured opening. Dry-fit the assembly and check every clearance before final fastening.")
    ]), "Measure in a single unit and record the smallest clearance at each obstruction. Keep a sketch with your project.") + spotlight("Bring your measurements into Studio.", "Start with the outside diameter, then enter the opening and your chosen height.", "@LAB", "Open the ring designer")


def studio_workspace():
    return """<figure class="workspace"><div class="workspace-bar"><span>Studio workspace</span><span>3D view</span></div>
<img src="@/assets/field/studio-workspace.webp" width="905" height="409" alt="Studio shows the opening measurement across the ring beside the editable opening diameter">
<figcaption>Configurator preview · Opening diameter selected</figcaption></figure>"""


def studio(launch):
    return hero("Hall Design Studio.", "A browser-based workspace for turning installation measurements into a spacer-ring project. Start a design, inspect it in 3D and come back to revise it.", studio_workspace(), actions(launch) + availability(launch)) + section(
        "From the door to the design", rows([
            ("1. Measure the mounting space", 'Record the footprint, basket opening and available height. '+link("Read the fitment guide", "@/measurement-guide.html")),
            ("2. Configure the ring", "Choose your units, enter the three dimensions and rotate the preview to see the relationship between them. Resolve any validation messages before continuing."),
            ("3. Keep your project", "Use Studio’s project controls to save your work and export the available design files. Keep a copy with the installation measurements."),
            ("4. " + ("Review pricing &amp; checkout" if launch else "Review the design"), "For supported selections, review the calculated price and proceed to checkout in Studio." if launch else "Return to the project when you have updated measurements. Commercial ordering is still closed.")
        ])) + spotlight("Looking for your workspace?", "Use the Studio home screen to find the available design tools.", "@STUDIO", "Open Studio home")


def installers(launch):
    return hero("For installers.", "Keep a repeatable fitment record from the first door measurement to the next revision. Start a ring project or ask HIS about a mounting constraint.", photo("assets/products/website-photo-edits/his-amplifier-drawer-functional-tray-v3.jpg","Automotive amplifier and electronics mounting tray prototype","Retouched prototype photograph · Electronics mounting tray"), actions(launch) + link("Professional inquiries","@/contact.html")) + section("What to keep with the job", rows([
        ("Vehicle &amp; position", "Record year, make, model, trim and speaker location. Include any factory adapter or trim differences between sides."),
        ("Speaker &amp; dimensions", "Keep the speaker part number, manufacturer’s drawing, measured opening, footprint and clearance envelope. Identify units on each measurement."),
        ("Revision &amp; handoff", "Save the project when dimensions change. Include the revision, quantity and the unresolved constraint when you contact HIS.")
    ])) + spotlight("Discuss a shop project.", "For repeat configurations, unusual door geometry or a development inquiry, include the measurements and the specific fit question.", "@/contact.html", "Contact HIS")


def development():
    return hero("Development records.", "Follow the evidence behind the hardware, from digital reference geometry to photographed print samples and earlier design decisions.") + section("Spacer-ring development", '<div class="editorial">' + photo("assets/field/prototype.webp","Blue spacer-ring development prints photographed together","October 2026 · Photographed print samples") + '<div>'+rows([
        ("Digital reference", "The 17.00 mm reference describes a design height. The model illustrates outside diameter, opening and height as independent inputs."),
        ("Physical samples", "Early print photographs document that sample rings were made. Each new geometry, material and installation still needs its own evaluation."),
        ("Commercial status", "Availability is specific to the configuration offered in Studio. See the product page for current ordering information. "+link("Spacer-ring details","@/"+RING))])+'</div></div>') + section("Historical engineering archive", rows([("August 2026 · HIS-CA-001A", "A four-channel speaker cable-comb direction, documented through a REV-A decision and a CAD work-in-progress capture. "+link("Open the original dossier","@/"+ARCHIVE))]))


def about():
    return hero("Hall Integrated<br><em>Systems.</em>", "Hall Integrated Systems, LLC is a Florida engineering company and manufacturer developing automotive installation hardware. Its first commercial product family in preparation is the custom speaker spacer ring.", photo("assets/field/founder.webp","Tyler Hall, founder of Hall Integrated Systems","Tyler Hall · Founder, Hall Integrated Systems"), link("Explore the hardware","@/products.html")) + section("Built around installation constraints", rows([
        ("The starting point", "Speaker baskets, trim panels and mounting surfaces rarely leave the same clearances. HIS develops parts around those measured constraints."),
        ("The company", "Founder Tyler Hall brings an aviation-informed approach to recording design decisions, inspecting evidence and revising hardware."),
        ("The seller", "Hall Integrated Systems, LLC is the legal seller and manufacturer. Contact the company directly for product and order support. "+link("Contact HIS","@/contact.html"))
    ]))


def orders(launch):
    shipping = ("There is no minimum merchandise spend. Standard shipping is free for eligible contiguous-US and District of Columbia destinations at $60 in merchandise after discounts. Below $60, Studio calculates shipping for your destination. Review eligibility and the final total at checkout." if launch else "Commercial ordering is not open. At launch, the intended offer has no minimum merchandise spend. Eligible contiguous-US and District of Columbia destinations qualify for free standard shipping at $60 in merchandise after discounts. Below $60, shipping is calculated for the destination.")
    return hero("Shipping, orders<br>&amp; returns.", "For help with a project or an order, contact Hall Integrated Systems, LLC and include the relevant project or order reference.") + section("Customer information", rows([
        ("Shipping eligibility", shipping),
        ("Receipt &amp; order help", "Keep your confirmation and receipt. If you need help recovering an order, use the receipt recovery option provided with your Studio order or contact support with the order reference and the email used for checkout."),
        ("Changes or cancellations", "Contact support promptly with your order reference and the change you need. Support will check the order’s current status and available options."),
        ("Returns &amp; product concerns", "Contact HIS before sending a part back. Include the order reference, the affected item and a description of the issue so support can provide the applicable instructions.")
    ])) + spotlight("Need help with an order?", "Use the support form and include your order reference if available.", "@/contact.html", "Get order support")


def render_body(route, launch):
    if route == "index.html": return home(launch)
    if route == "products.html": return products(launch)
    if route == RING: return product(launch)
    if route == "studio.html": return studio(launch)
    if route == "installers.html": return installers(launch)
    if route == "measurement-guide.html": return guide()
    if route == "design-fabrication.html": return development() + section("Earlier planning records", (PARTS / "history.html").read_text(encoding="utf-8"))
    if route == "about.html": return about()
    if route == "orders.html": return orders(launch)
    if route == ARCHIVE: return '<aside class="archive-note"><div class="wrap">Historical record · August 2026. Status and pending work below reflect the date of this record.</div></aside><div class="dossier wrap">' + (PARTS / "archive.html").read_text(encoding="utf-8") + '</div>'
    if route == "contact.html":
        return hero("Contact &amp; support.", "Ask a fitment question, discuss a shop project or get help with an order.") + '<section class="wrap contact-grid"><div><h2>Send an inquiry</h2><p>For fitment questions, include the speaker model, vehicle location and the dimensions you have. For an existing order, include your order reference.</p><p>You can also email <a href="mailto:info@hallintegratedsystems.com">info@hallintegratedsystems.com</a>.</p></div>' + (PARTS / "contact-form.html").read_text(encoding="utf-8") + '</section>'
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
