#!/usr/bin/env python3
"""Builds the static pages of scmtechconsulting.com into public/.
Edit the text in this file (or edit the generated .html files directly) and run:  python3 build.py
Header, footer, SEO tags and structured data are shared by every page."""
import json, html, datetime

SITE = "https://scmtechconsulting.com"
NAME = "SCM Tech Consulting LLP"
EMAIL = "info@scmtechconsulting.com"
CITY = "Nashik"
IMG = "/assets/hero.jpg"          # the one key image used across the site

NAV = [("/", "Home"), ("/solutions", "Solutions"), ("/logistics-data", "Logistics Data"),
       ("/auto-data-analytics", "Auto Data & Analytics"), ("/industries", "Industries"), ("/about", "About")]

ICONS = {
 "truck": '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "tower": '<path d="M12 3v4M8 7h8l-1 4H9zM10 11l-2 10M14 11l2 10M7 21h10"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 "rail": '<rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14M8 20l2-4M16 20l-2-4M9 13h.01M15 13h.01"/>',
 "ship": '<path d="M3 17l2 4h14l2-4zM6 17V9h12v8M9 9V5h6v4"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "car": '<path d="M5 16l1.5-5h11L19 16M3 16h18v3H3zM7 19v2M17 19v2"/>',
 "db": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "file": '<path d="M14 3H6v18h12V7zM14 3v4h4M9 13h6M9 17h6"/>',
 "bell": '<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 20h4"/>',
 "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14"/>',
 "cog": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
}
def icon(k): return f'<div class="ico" aria-hidden="true"><svg viewBox="0 0 24 24">{ICONS[k]}</svg></div>'
def e(s): return html.escape(s, quote=True)

LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="8" fill="#e6f5c8"/><path d="M7 22c5-9 10 4 20-8" stroke="#00463c" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="7" cy="22" r="3" fill="#ff6f59"/><circle cx="27" cy="14" r="3" fill="#00463c"/></svg>'

ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": NAME, "alternateName": "SCM Tech Consulting",
       "url": SITE, "email": EMAIL, "image": SITE + IMG, "logo": SITE + IMG,
       "description": "Transport management, export and EXIM control towers, rail, ocean and road logistics data, automotive data analytics and Power BI reporting for Indian businesses.",
       "address": {"@type": "PostalAddress", "addressLocality": CITY, "addressRegion": "Maharashtra", "addressCountry": "IN"},
       "areaServed": "IN", "founder": [{"@type": "Person", "name": "Abhishek Hatrote"}, {"@type": "Person", "name": "Praveen"}],
       "knowsAbout": ["Transport Management System", "Export control tower", "EXIM control tower", "Container tracking", "Rail freight tracking",
                      "Logistics visibility", "Vehicle registration data", "Power BI dashboards", "Supply chain analytics"]}

def page(path, title, desc, body, crumb=None, extra_ld=None, hero=False):
    url = SITE + (path if path != "/" else "/")
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    ld = [ORG] + ([extra_ld] if extra_ld else [])
    if crumb:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")}</script>' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#00463c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{IMG}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}{IMG}">
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="{CITY}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
{'<link rel="preload" as="image" href="' + IMG + '">' if hero else ''}
<link rel="stylesheet" href="/assets/site.css">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="{NAME} home">{LOGO}<span>SCM Tech Consulting<small>Logistics technology &amp; data · {CITY}</small></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">{nav}<a class="cta" href="/contact"{" aria-current=\"page\"" if path == "/contact" else ""}>Contact us</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap">
<div><a class="logo" href="/">{LOGO}<span>{NAME}</span></a><p style="margin-top:14px">Transport management, export and EXIM control towers, multimodal logistics data and automotive analytics for Indian businesses.</p></div>
<div><h3>Solutions</h3><ul><li><a href="/solutions#tms">Transport Management (TMS)</a></li><li><a href="/solutions#export-control-tower">Export Control Tower</a></li><li><a href="/solutions#exim-control-tower">EXIM Control Tower</a></li><li><a href="/logistics-data">Rail, ocean &amp; road data</a></li><li><a href="/auto-data-analytics">Auto data &amp; Power BI</a></li></ul></div>
<div><h3>Company</h3><ul><li><a href="/about">About &amp; founders</a></li><li><a href="/industries">Industries</a></li><li><a href="/contact">Contact</a></li><li><a href="/sitemap.xml">Sitemap</a></li></ul></div>
<div><h3>Office</h3><p style="margin:0">{NAME}<br>{CITY}, Maharashtra, India<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="base">© <span id="yr">{datetime.date.today().year}</span> {NAME}, {CITY}, Maharashtra. All rights reserved.</div>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def phead(h1, p, crumb):
    return f'<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / {e(crumb)}</div><h1>{h1}</h1><p>{p}</p></div></section><div class="strip" role="img" aria-label="Port, rail and road freight illustration"></div>'

def cta(h="Want to see it on your own shipments?", p="Share a few lanes or shipments and we will show you a working demo on your data.", interest=""):
    q = f"?interest={interest}" if interest else ""
    return f'<section class="band-cta"><div class="wrap"><div><h2>{h}</h2><p>{p}</p></div><a class="btn d" href="/contact{q}">Request a demo</a></div></section>'

DATA = [("Rail freight movement", "Container and wagon movements between ports, ICDs and terminals, with train and station events."),
        ("Ocean vessel & port calls", "Vessel schedules, port arrivals and departures, berthing and transshipment events."),
        ("Container milestones", "Gate-in, loading, discharge, yard dwell and empty return events for each container."),
        ("Road vehicle & toll crossings", "Vehicle details, permits and highway toll-plaza crossings for live trip tracking."),
        ("Customs filing status", "Shipping bill, LEO, Bill of Entry and out-of-charge status for each shipment."),
        ("Vehicle registration data", "Monthly registrations by RTO, PIN code, brand, model, variant and fuel type.")]
def data_grid():
    return '<div class="data">' + "".join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in DATA) + '</div>'

INDUSTRIES = [("Automotive & auto components", "Inbound parts, CKD/SKD exports, dealer dispatch and registration-led demand planning."),
              ("Engineering & capital goods", "Project cargo, ODC moves, multi-vendor exports and plant-to-port planning."),
              ("Chemicals & pharmaceuticals", "DG and temperature-sensitive cargo, documentation accuracy and audit trails."),
              ("Textiles & apparel", "High-frequency LCL and FCL exports, buyer deadlines and LC compliance."),
              ("Agri, food & perishables", "Reefer containers, rail rakes, seasonal peaks and transit-time control."),
              ("FMCG & retail", "Primary and secondary freight, transporter performance and cost per case."),
              ("Steel, metals & mining", "Rail rake planning, heavy-haul trucking and port evacuation."),
              ("Electronics & electricals", "High-value imports, BIS-linked clearance and duty planning."),
              ("Freight forwarders & CHAs", "Multi-client visibility, customer DSRs and milestone alerts at scale."),
              ("E-commerce & 3PL", "Line-haul tracking, hub dwell time and SLA dashboards.")]
def ind_grid(n=None):
    items = INDUSTRIES[:n] if n else INDUSTRIES
    return '<div class="ind">' + "".join(f'<div><b>{t}</b><span>{d}</span></div>' for t, d in items) + '</div>'

pages = {}

# ---------------- HOME ----------------
pages["index.html"] = page("/", "SCM Tech Consulting | TMS, Export & EXIM Control Tower, Logistics Data – Nashik",
 "Transport management system, export and EXIM control towers, rail, ocean and road logistics data, automotive data and Power BI dashboards for Indian shippers, exporters and forwarders. Based in Nashik, Maharashtra.",
 f'''<section class="hero"><div class="wrap">
<div class="hgrid"><div>
<h1>See every shipment – by rail, sea and road – from one control tower</h1>
<p class="lead">SCM Tech Consulting builds transport management systems, export and EXIM control towers and logistics data feeds for Indian manufacturers, exporters and forwarders – and turns that data into decisions with Power BI.</p>
<div class="acts"><a class="btn p" href="/contact">Request a demo</a><a class="btn s" href="/solutions">Explore solutions</a></div>
</div>
<div class="track" aria-label="Example of a shipment timeline in the control tower">
<p class="tk-h"><b>Export shipment · Pune → Hamburg</b><span>Example view</span></p>
<ol>
<li class="d"><b>Factory stuffing done</b><span>Container sealed · VGM filed</span></li>
<li class="d"><b>Shipping bill – LEO granted</b><span>Customs cleared</span></li>
<li class="d"><b>Rail: ICD → Nhava Sheva</b><span>Train arrived at port terminal</span></li>
<li class="a"><b>Vessel ETD moved +2 days</b><span>Customer DSR updated automatically</span></li>
<li><b>BL release</b><span>Waiting for sailing</span></li>
</ol></div></div>
</div><img class="hero-img" src="{IMG}" width="1600" height="700" alt="Illustration of a container ship, port crane, container train and truck connected by a logistics control tower" fetchpriority="high"></section>

<section class="sec"><div class="wrap">
<h2>Four solutions, one view of your supply chain</h2>
<p class="intro">Start with the module you need most. Each one runs on the same multimodal data layer, so adding the next is simple.</p>
<div class="g4" style="margin-top:28px">
<div class="card">{icon("truck")}<h3>Transport Management System</h3><p>Plan loads, assign transporters, track trips and audit freight bills in one place.</p><a class="more" href="/solutions#tms">TMS details →</a></div>
<div class="card">{icon("tower")}<h3>Export Control Tower</h3><p>Booking to BL release: every export milestone, document and cut-off, with alerts before deadlines slip.</p><a class="more" href="/solutions#export-control-tower">Export tower →</a></div>
<div class="card">{icon("globe")}<h3>EXIM Control Tower</h3><p>Imports and exports together: port, CFS, ICD and rail legs, customs status and detention exposure.</p><a class="more" href="/solutions#exim-control-tower">EXIM tower →</a></div>
<div class="card">{icon("chart")}<h3>Auto Data &amp; Analytics</h3><p>Vehicle registration and trade data, market share and Power BI dashboards for sales and planning teams.</p><a class="more" href="/auto-data-analytics">Analytics →</a></div>
</div></div></section>

<section class="sec green"><div class="wrap">
<h2>Built on multimodal logistics data</h2>
<p class="intro">We connect to rail, ocean, road and customs data sources and combine them with your own orders and shipments – so status updates come from events, not phone calls.</p>
<div style="margin-top:28px">{data_grid()}</div>
<p style="margin-top:20px"><a class="btn p" href="/logistics-data">See the data sets</a></p>
</div></section>

<section class="sec"><div class="wrap">
<h2>How a control tower project runs</h2><p class="intro">Most clients see their first live dashboard within weeks, not months – because we start from the data you already have.</p>
<ol class="flow">
<li><b>Discover</b>Map lanes, partners and the decisions you want to speed up.</li>
<li><b>Connect</b>Link orders, ERP extracts and rail, ocean, road and customs feeds.</li>
<li><b>Configure</b>Milestones, cut-offs, alerts and user roles for each team.</li>
<li><b>Go live</b>Control tower, TMS screens and Power BI dashboards for daily use.</li>
<li><b>Improve</b>Monthly reviews on delays, costs and transporter performance.</li>
</ol>
</div></section>

<section class="sec soft"><div class="wrap">
<h2>Industries we serve</h2>
<p class="intro">Logistics problems look different in every sector. Our solutions are configured for the cargo, documents and partners you work with.</p>
<div style="margin-top:24px">{ind_grid(6)}</div>
<p style="margin-top:18px"><a class="more" href="/industries" style="font-weight:700">All industries →</a></p>
</div></section>

<section class="sec"><div class="wrap g2">
<div><h2>Founded in Nashik by logistics and data practitioners</h2><p class="intro">SCM Tech Consulting LLP is led by <b>Mr. Abhishek Hatrote</b> and <b>Mr. Praveen</b>. We work with shippers, exporters, forwarders and CHAs across India from our office in Nashik, Maharashtra.</p><a class="btn d" href="/about">About us</a></div>
<div class="card"><h3>Why clients choose us</h3><ul class="ticks">
<li>Shipment-level operations know-how: bookings, customs, rail and road legs</li>
<li>One data layer for TMS, control towers and analytics</li>
<li>Power BI dashboards your managers can actually use</li>
<li>Fast pilots on your own lanes before any long commitment</li>
</ul></div>
</div></section>
''' + cta(), extra_ld={"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE}, hero=True)

# ---------------- SOLUTIONS ----------------
def svc(name, desc): return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "provider": {"@type": "Organization", "name": NAME}, "areaServed": "IN"}
pages["solutions.html"] = page("/solutions", "TMS, Export Control Tower & EXIM Control Tower Solutions | SCM Tech Consulting",
 "Transport management system (TMS), export control tower and EXIM control tower for Indian shippers and exporters: load planning, transporter management, shipment tracking, customs milestones, alerts and dashboards.",
 phead("Solutions for transport, exports and imports", "Three connected products – a transport management system, an export control tower and an EXIM control tower – running on one logistics data layer.", "Solutions") + f'''
<section class="sec" id="tms"><div class="wrap g2">
<div>{icon("truck")}<h2>Transport Management System (TMS)</h2><p class="intro">For shippers and manufacturers moving goods by road and rail every day. Replace phone calls and spreadsheets with one system for planning, placement, tracking and freight settlement.</p><a class="btn d" href="/contact?interest=TMS">Request a TMS demo</a></div>
<div class="card"><ul class="ticks">
<li><b>Order and load planning</b> – combine orders into loads by route, vehicle type and delivery date</li>
<li><b>Transporter management</b> – indents, vehicle placement, contracted rates and auto-rating</li>
<li><b>Trip tracking</b> – GPS, SIM and highway toll-crossing events with live ETA</li>
<li><b>Container movements</b> – empty pickup, factory placement, port or ICD gate-in and empty return</li>
<li><b>e-POD and delivery confirmation</b> with photo and timestamp</li>
<li><b>Freight audit</b> – match bills with trips, rates, detention and waiting charges</li>
<li><b>Performance</b> – on-time placement, transit time and cost per tonne-km by transporter</li>
</ul></div>
</div></section>

<section class="sec soft" id="export-control-tower"><div class="wrap g2">
<div>{icon("tower")}<h2>Export Control Tower</h2><p class="intro">For exporters, forwarders and CHAs who need to know – before the customer asks – where every export shipment stands and what is at risk.</p><a class="btn d" href="/contact?interest=Export%20Control%20Tower">Request an export tower demo</a></div>
<div class="card"><ul class="ticks">
<li><b>End-to-end milestones</b> – booking, empty release, stuffing, VGM, shipping bill, LEO, gate-in, loading, sailing, BL release</li>
<li><b>Cut-off watch</b> – gate, VGM, SI and customs cut-offs with alerts before they are missed</li>
<li><b>Ocean visibility</b> – vessel schedule changes, roll-overs, transshipment and ETA updates</li>
<li><b>Document checklist</b> – invoice, packing list, certificate of origin and BL draft status per shipment</li>
<li><b>Customer DSR</b> – automatic daily status reports to each buyer or customer</li>
<li><b>Post-shipment</b> – export realisation and incentive claim tracking</li>
</ul></div>
</div></section>

<section class="sec" id="exim-control-tower"><div class="wrap g2">
<div>{icon("globe")}<h2>EXIM Control Tower</h2><p class="intro">For importers and exporters with both inbound and outbound flows – one tower across ocean, port, CFS, ICD, rail and road, with customs status at every step.</p><a class="btn d" href="/contact?interest=EXIM%20Control%20Tower">Request an EXIM tower demo</a></div>
<div class="card"><ul class="ticks">
<li><b>Inbound visibility</b> – pre-alert, vessel arrival, IGM, Bill of Entry, duty, examination and out-of-charge</li>
<li><b>Port-to-ICD rail legs</b> – container train departure, arrival and dwell at each terminal</li>
<li><b>Detention and demurrage</b> – free-day countdown and cost exposure for every container</li>
<li><b>Partner scorecards</b> – CHAs, forwarders, transporters and shipping lines measured on real events</li>
<li><b>Exceptions first</b> – one screen for delayed, held and at-risk shipments</li>
<li><b>Management dashboards</b> – lead times, clearance times and landed cost trends in Power BI</li>
</ul></div>
</div></section>

<section class="sec green"><div class="wrap">
<h2>Everything shares one data layer</h2>
<p class="intro">TMS trips, export and import milestones and analytics all read from the same events – rail, ocean, road and customs – so every team sees one version of the truth.</p>
<div style="margin-top:24px">{data_grid()}</div>
</div></section>

<section class="sec"><div class="wrap">
<h2>Which solution fits you?</h2>
<div class="scroll" style="margin-top:18px"><table>
<tr><th>If you are…</th><th>Start with</th><th>Typical first result</th></tr>
<tr><td>A manufacturer moving goods by road and rail</td><td>TMS</td><td>Live trip tracking and transporter on-time reports</td></tr>
<tr><td>An exporter or forwarder handling many export files</td><td>Export Control Tower</td><td>Automatic DSRs and cut-off alerts</td></tr>
<tr><td>A company with both imports and exports</td><td>EXIM Control Tower</td><td>Clearance-time and detention dashboards</td></tr>
<tr><td>A sales, marketing or strategy team</td><td>Auto Data &amp; Analytics</td><td>Market share and demand maps in Power BI</td></tr>
</table></div>
</div></section>
''' + cta(), crumb="Solutions", extra_ld=svc("Transport management system and EXIM control tower", "TMS, export control tower and EXIM control tower for Indian businesses."))

# ---------------- LOGISTICS DATA ----------------
pages["logistics-data.html"] = page("/logistics-data", "Rail, Ocean & Road Logistics Data for India | Container & Shipment Tracking | SCM Tech Consulting",
 "Multimodal logistics data for India: rail freight and container movement, ocean vessel and port call events, road vehicle and toll-crossing data, customs filing status and vehicle registration data – via API, dashboards or scheduled files.",
 phead("Multimodal logistics data for India", "Rail, ocean, road and customs events in one feed – ready for your TMS, ERP, control tower or analytics team.", "Logistics Data") + f'''
<section class="sec"><div class="wrap">
<h2>Data sets we work with</h2>
<p class="intro">Each data set is cleaned, matched to your containers, vehicles and shipments, and delivered in the format your team uses.</p>
<div class="g3" style="margin-top:28px">
<div class="card">{icon("rail")}<h3>Rail freight &amp; container trains</h3><p>Container and wagon movement between ports, ICDs and private terminals: departure, arrival, station events and dwell time. Useful for port-to-hinterland visibility and rake planning.</p></div>
<div class="card">{icon("ship")}<h3>Ocean vessels &amp; port calls</h3><p>Vessel schedules, port arrival and departure, berthing and transshipment events, linked to your bookings and bills of lading.</p></div>
<div class="card">{icon("map")}<h3>Container milestones</h3><p>Gate-in and gate-out at terminals and CFSs, load and discharge, yard dwell and empty return – the base for detention control.</p></div>
<div class="card">{icon("truck")}<h3>Road vehicles &amp; toll crossings</h3><p>Vehicle and permit details and highway toll-plaza crossing events, giving trip tracking without installing devices on every truck.</p></div>
<div class="card">{icon("file")}<h3>Customs filing status</h3><p>Shipping bill, LEO, Bill of Entry, duty payment and out-of-charge status for each shipment, shown as milestones in your control tower.</p></div>
<div class="card">{icon("car")}<h3>Vehicle registration data</h3><p>New vehicle registrations by month, RTO, six-digit PIN code, brand, model, variant and fuel – see <a href="/auto-data-analytics">Auto Data &amp; Analytics</a>.</p></div>
</div></div></section>

<section class="sec soft"><div class="wrap g2">
<div><h2>How you receive the data</h2><p class="intro">Pick one or combine them. We agree fields, frequency and format with your team before go-live.</p></div>
<div class="card"><ul class="ticks">
<li><b>API</b> – JSON endpoints for your TMS, ERP or in-house apps</li>
<li><b>Control tower screens</b> – ready-made milestone views and alerts</li>
<li><b>Power BI dashboards</b> – lane, partner and cost analysis</li>
<li><b>Scheduled files</b> – daily or weekly Excel/CSV extracts by email or SFTP</li>
<li><b>Alerts</b> – email or WhatsApp-style notifications on exceptions</li>
</ul></div>
</div></section>

<section class="sec"><div class="wrap">
<h2>What teams use it for</h2>
<div class="g3" style="margin-top:22px">
<div class="card"><h3>Operations</h3><p>Know which containers are stuck, which trucks are late and which cut-offs are at risk – today.</p></div>
<div class="card"><h3>Finance</h3><p>Reduce detention, demurrage and waiting charges; audit freight bills against real events.</p></div>
<div class="card"><h3>Management</h3><p>Lead-time, transit-time and partner-performance trends across every mode and lane.</p></div>
</div>
<p class="intro" style="margin-top:22px">Data is used only for the shipments, vehicles and purposes agreed with each client, and handled in line with applicable Indian data and privacy rules.</p>
</div></section>
''' + cta("Need a specific data feed?", "Tell us the mode, lanes and fields you need – we will confirm coverage and share a sample.", "Logistics%20Data"),
 crumb="Logistics Data", extra_ld=svc("Rail, ocean and road logistics data", "Multimodal logistics event data for India: rail, ocean, road, customs and vehicle registration."))

# ---------------- AUTO DATA & ANALYTICS ----------------
pages["auto-data-analytics.html"] = page("/auto-data-analytics", "Automotive Data, Vehicle Registration Analytics & Power BI Dashboards | SCM Tech Consulting",
 "Vehicle registration data by RTO, PIN code, brand, model and fuel, export–import trade data, market share analysis, and Power BI, Excel and SQL reporting services for automotive and industrial companies in India.",
 phead("Auto data, analytics and Power BI reporting", "Registration, trade and logistics data turned into market share, demand maps and dashboards your sales and planning teams use every week.", "Auto Data & Analytics") + f'''
<section class="sec"><div class="wrap g2">
<div>{icon("car")}<h2>Automotive data intelligence</h2><p class="intro">For OEMs, dealers, component makers, financiers and consultants who need to know exactly where vehicles are selling.</p></div>
<div class="card"><ul class="ticks">
<li><b>Vehicle registration data</b> – monthly, by RTO, six-digit PIN code, brand, model, variant and fuel or powertrain</li>
<li><b>Market share</b> – brand and model share by state, RTO and PIN, with monthly trends</li>
<li><b>Fuel and EV mix</b> – petrol, diesel, CNG, hybrid and EV adoption by geography</li>
<li><b>Dealer territory planning</b> – demand mapping by PIN cluster for new outlets and sales focus</li>
<li><b>Export–import trade data</b> – country, product and buyer-level trade data for market entry and competitor tracking</li>
</ul><a class="more" href="/contact?interest=Auto%20Data">Ask for a sample dataset →</a></div>
</div></section>

<section class="sec soft"><div class="wrap">
<h2>Data reporting and Power BI dashboards</h2>
<p class="intro">We build reports on your data as well as ours – from a one-time analysis to dashboards that refresh every morning.</p>
<div class="g4" style="margin-top:26px">
<div class="card">{icon("chart")}<h3>Power BI dashboards</h3><p>Data models, DAX measures, drill-downs and scheduled refresh for sales, logistics and finance.</p></div>
<div class="card">{icon("file")}<h3>Excel automation</h3><p>Power Query, pivots and templates that turn hours of copy-paste into one refresh.</p></div>
<div class="card">{icon("db")}<h3>SQL &amp; data models</h3><p>Clean, joined tables from ERP extracts, portals and spreadsheets – one source for every report.</p></div>
<div class="card">{icon("bell")}<h3>MIS &amp; KPI reporting</h3><p>Weekly and monthly MIS packs, KPI scorecards and exception reports for management.</p></div>
</div></div></section>

<section class="sec"><div class="wrap">
<h2>Typical dashboards we deliver</h2>
<div class="scroll" style="margin-top:18px"><table>
<tr><th>Dashboard</th><th>Who uses it</th><th>Key measures</th></tr>
<tr><td>Registration market share</td><td>OEM and dealer sales teams</td><td>Share by brand, model, RTO, PIN; month-on-month change</td></tr>
<tr><td>Fuel and EV adoption</td><td>Product and strategy teams</td><td>Fuel mix by geography, EV growth, segment trends</td></tr>
<tr><td>Logistics performance</td><td>Logistics and plant heads</td><td>On-time %, transit time, cost per trip, transporter ranking</td></tr>
<tr><td>EXIM control tower</td><td>EXIM and customer service teams</td><td>Clearance time, cut-off misses, detention exposure</td></tr>
<tr><td>Trade intelligence</td><td>Export sales and sourcing</td><td>Buyers, volumes and prices by country and product</td></tr>
</table></div>
</div></section>
''' + cta("Turn your data into a dashboard", "Send us a sample file – we will suggest the dashboard and show a first version.", "Power%20BI"),
 crumb="Auto Data & Analytics", extra_ld=svc("Automotive data analytics and Power BI reporting", "Vehicle registration data, trade data and Power BI dashboards."))

# ---------------- INDUSTRIES ----------------
pages["industries.html"] = page("/industries", "Industries – Automotive, Engineering, Chemicals, Textiles, FMCG, Forwarders | SCM Tech Consulting",
 "Logistics technology and data solutions for automotive, engineering, chemicals and pharma, textiles, agri and food, FMCG, steel, electronics, freight forwarders, CHAs, e-commerce and 3PL companies in India.",
 phead("Industries we serve", "Each industry moves different cargo with different documents and partners. We configure TMS, control towers and analytics for yours.", "Industries") + f'''
<section class="sec"><div class="wrap">{ind_grid()}</div></section>
<section class="sec soft"><div class="wrap g2">
<div><h2>Common results across industries</h2><p class="intro">Whatever the cargo, clients start with the same goals: fewer surprises, lower penalty costs and faster answers to customers.</p></div>
<div class="card"><ul class="ticks">
<li>Earlier warning on delayed vessels, rail legs and trucks</li>
<li>Fewer missed cut-offs and documentation errors</li>
<li>Lower detention, demurrage and waiting charges</li>
<li>Transporter and partner performance measured on real events</li>
<li>One dashboard for operations, finance and management</li>
</ul></div>
</div></section>
''' + cta(), crumb="Industries")

# ---------------- ABOUT ----------------
pages["about.html"] = page("/about", "About SCM Tech Consulting LLP – Founders Abhishek Hatrote & Praveen, Nashik",
 "SCM Tech Consulting LLP is a Nashik, Maharashtra based logistics technology and data company founded by Mr. Abhishek Hatrote and Mr. Praveen, building TMS, EXIM control towers and Power BI analytics.",
 phead("About SCM Tech Consulting LLP", "A logistics technology and data company from Nashik, Maharashtra, helping Indian businesses see and control their supply chains.", "About") + f'''
<section class="sec"><div class="wrap g2">
<div><h2>What we do</h2><p>We combine hands-on logistics operations experience with data engineering. Our products – a transport management system, export and EXIM control towers, multimodal logistics data and automotive analytics – are built around how shipments really move in India: bookings, customs, rail legs, trucks and cut-offs.</p><p>We work with manufacturers, exporters, importers, freight forwarders and CHAs, and with sales and strategy teams that need reliable market data.</p></div>
<div class="card"><h3>How we work</h3><ul class="ticks">
<li>Start small: a pilot on your own lanes and data</li>
<li>Show results in dashboards your teams already understand</li>
<li>Keep your data private and used only for agreed purposes</li>
<li>Stay involved after go-live with monthly reviews</li>
</ul></div>
</div></section>

<section class="sec soft"><div class="wrap">
<h2>Founders</h2>
<div class="people" style="margin-top:22px">
<div class="card person"><div class="avatar" aria-hidden="true">AH</div><div><h3>Mr. Abhishek Hatrote</h3><p style="color:var(--mute);margin:0 0 6px">Co-founder</p><p>Brings experience in export–import operations, freight forwarding and transport coordination, together with logistics analytics in Power BI and SQL.</p></div></div>
<div class="card person"><div class="avatar" aria-hidden="true">P</div><div><h3>Mr. Praveen</h3><p style="color:var(--mute);margin:0 0 6px">Co-founder</p><p>Co-founder of SCM Tech Consulting LLP, working with clients on solution delivery and partnerships.</p></div></div>
</div></div></section>

<section class="sec"><div class="wrap g2">
<div><h2>Our office</h2><p class="intro">{NAME}<br>{CITY}, Maharashtra, India</p><p>We serve clients across India – Pune, Mumbai, Nashik, Gujarat and beyond – on-site and online.</p></div>
<div class="card"><h3>Write to us</h3><p>For demos, data samples, partnerships or careers:</p><p><a href="mailto:{EMAIL}" style="font-weight:700">{EMAIL}</a></p><a class="btn d" href="/contact">Contact form</a></div>
</div></section>
''' + cta(), crumb="About", extra_ld={"@context": "https://schema.org", "@type": "AboutPage", "name": "About " + NAME, "url": SITE + "/about"})

# ---------------- CONTACT ----------------
pages["contact.html"] = page("/contact", "Contact SCM Tech Consulting – Request a TMS, Control Tower or Data Demo",
 "Request a demo of our transport management system, export or EXIM control tower, logistics data or Power BI dashboards. Write to info@scmtechconsulting.com – SCM Tech Consulting LLP, Nashik.",
 phead("Request a demo or ask a question", f"Fill in the form and your request comes straight to our team at {EMAIL}. We reply within one working day.", "Contact") + f'''
<section class="sec"><div class="wrap g2">
<div class="card">
<form class="cf" id="contact-form" novalidate>
<div><label for="name">Your name *</label><input id="name" name="name" autocomplete="name" required></div>
<div><label for="company">Company</label><input id="company" name="company" autocomplete="organization"></div>
<div><label for="email">Email *</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="w"><label for="interest">I am interested in</label><select id="interest" name="interest">
<option>TMS</option><option>Export Control Tower</option><option>EXIM Control Tower</option><option>Logistics Data</option><option>Auto Data</option><option>Power BI</option><option>Partnership</option><option>Other</option></select></div>
<div class="w"><label for="message">Message *</label><textarea id="message" name="message" required placeholder="Lanes, volumes, data you need or questions"></textarea></div>
<div class="hp" aria-hidden="true"><label for="website">Leave this empty</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
<div class="w"><button class="btn p" type="submit">Send request</button></div>
<div class="w msg" id="form-msg" role="status" aria-live="polite"></div>
</form>
</div>
<div>
<h2>Other ways to reach us</h2>
<p class="intro">Email: <a href="mailto:{EMAIL}" style="font-weight:700">{EMAIL}</a></p>
<p class="intro">Office: {NAME}, {CITY}, Maharashtra, India</p>
<div class="card" style="margin-top:20px"><h3>What happens next</h3><ul class="ticks">
<li>We reply within one working day</li>
<li>A 30-minute call to understand your lanes and goals</li>
<li>A demo on sample or your own data</li>
<li>A clear proposal with scope, timeline and price</li>
</ul></div>
</div>
</div></section>
''', crumb="Contact", extra_ld={"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact " + NAME, "url": SITE + "/contact"})

# 404
pages["404.html"] = page("/404", "Page not found | SCM Tech Consulting", "The page you are looking for does not exist.",
 '<section class="phead"><div class="wrap"><h1>Page not found</h1><p>The page may have moved. Try the <a href="/" style="color:#e6f5c8">home page</a> or <a href="/solutions" style="color:#e6f5c8">our solutions</a>.</p></div></section>')

for f, h in pages.items():
    if f == "404.html":
        h = h.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">')
    open("public/" + f, "w").write(h)

today = datetime.date.today().isoformat()
urls = ["/", "/solutions", "/logistics-data", "/auto-data-analytics", "/industries", "/about", "/contact"]
open("public/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{"1.0" if u == "/" else "0.8"}</priority></url>\n' for u in urls) + "</urlset>\n")
open("public/robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n")
open("public/favicon.svg", "w").write(LOGO.replace('width="34" height="34" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
print("built", len(pages), "pages")
