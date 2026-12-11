#!/usr/bin/env python3
"""Builds the Derick's Boat Tours pages into out/. Shared header, footer and head live here,
so a change to the nav, phone or address is made once. Run: python3 build.py"""
import json, os

BASE = "https://me5050-cu.github.io/dericks-boat-tours/"
PHONE = "(512) 744-8402"
TEL = "+15127448402"
ADDR = ("Mozart's Coffee Roasters", "3825 Lake Austin Blvd", "Austin, TX 78703")
MAPS = "https://maps.google.com/?q=Mozart%27s+Coffee+Roasters+3825+Lake+Austin+Blvd+Austin+TX"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TIMES = [(f"{m//60}:{m%60:02d}", f"{m//60-12}:{m%60:02d}") for m in range(17*60+30, 21*60+31, 30)]

I = {
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "close": '<path d="M6 6l12 12M18 6L6 18"/>',
 "venmo": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6 15h4"/>',
}
def icon(n, cls="i"):
    extra = " i-arrow" if n == "arrow" else ""
    return f'<svg class="{cls}{extra}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{I[n]}</svg>'

def pic(name, alt, sizes="100vw", widths=(480, 800, 1200, 1600), cls="", eager=False, w=1600, h=1200):
    have = [x for x in widths if os.path.exists(f"{OUT}/assets/img/photos/{name}-{x}.webp")]
    srcset = ", ".join(f"assets/img/photos/{name}-{x}.webp {x}w" for x in have)
    big = have[-1]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/photos/{name}-{big}.webp" srcset="{srcset}" sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" {load}>'

NAV = [("tour.html", "The cruise"), ("private-groups.html", "Private groups"), ("faq.html", "FAQ"), ("contact.html", "Contact")]

LD_BUSINESS = {
 "@type": "LocalBusiness", "@id": BASE + "#business", "name": "Derick's Boat Tours", "url": BASE,
 "telephone": "+1-512-744-8402", "image": BASE + "assets/img/share/home.jpg",
 "description": "Private Christmas lights boat tours on Lake Austin for groups of up to 13, leaving from the dock by Mozart's Coffee Roasters.",
 "priceRange": "$500 per group",
 "address": {"@type": "PostalAddress", "streetAddress": "3825 Lake Austin Blvd", "addressLocality": "Austin", "addressRegion": "TX", "postalCode": "78703", "addressCountry": "US"},
 "areaServed": "Austin, Texas",
}
LD_TRIP = {
 "@type": "TouristTrip", "@id": BASE + "tour.html#trip", "name": "Christmas lights boat tour on Lake Austin",
 "description": "A private evening cruise past lakefront homes lit for the holidays. One group per boat, up to 13 guests.",
 "provider": {"@id": BASE + "#business"}, "touristType": "Families, couples and groups",
 "offers": {"@type": "Offer", "price": "500", "priceCurrency": "USD", "description": "Whole boat, up to 13 guests", "url": BASE + "book.html"},
}

def head(title, desc, path, ld=None, preload=None):
    url = BASE + ("" if path == "index.html" else path)
    graph = [LD_BUSINESS] + (ld or [])
    pre = ""
    if preload:
        have = [x for x in (480, 800, 1200, 1600) if os.path.exists(f"{OUT}/assets/img/photos/{preload}-{x}.webp")]
        ss = ", ".join(f"assets/img/photos/{preload}-{x}.webp {x}w" for x in have)
        pre = f'<link rel="preload" as="image" href="assets/img/photos/{preload}-{have[-1]}.webp" imagesrcset="{ss}" imagesizes="100vw">\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'sha256-Du+OJKJSbdUgz5nrHeWWINvez6XKDDU/tyj/5c2uvwo='; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; font-src 'self'; connect-src 'self'; frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Preview for Derick's Boat Tours: kept out of search until launch. -->
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Derick's Boat Tours">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/img/share/home.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A lit-up shoreline on Lake Austin at night with the words Derick's Boat Tours">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C2230">
<link rel="icon" href="assets/img/brand/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/brand/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="manifest" href="assets/site.webmanifest">
<link rel="preload" href="assets/fonts/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="assets/css/site.css">
<link rel="stylesheet" href="assets/compliance.css">
<script>document.documentElement.classList.add('js')</script>
<script src="assets/js/site.js" defer></script>
<script src="assets/compliance.js" defer></script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":"))}</script>
</head>
'''

def header(cur):
    links = "\n".join(f'      <a class="nav-top" href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>

<header class="site-header" data-header>
  <div class="wrap bar">
    <a class="brand" href="./">
      <span class="brand-mark" aria-hidden="true">D</span>
      <span class="brand-name">Derick's Boat Tours<small>Lake Austin · Austin, TX</small></span>
    </a>
    <nav class="nav" id="site-nav" aria-label="Main">
{links}
      <div class="nav-extra">
        <a class="btn btn-primary" href="book.html">Book a boat {icon("arrow")}</a>
        <a class="btn btn-ghost" href="tel:{TEL}">{icon("phone")} Call or text {PHONE}</a>
        <p>Boarding at the dock by Mozart's · Departures 5:30 to 9:30 pm</p>
      </div>
    </nav>
    <div class="bar-actions">
      <a class="bar-phone" href="tel:{TEL}" aria-label="Call or text Derick at {PHONE}">{icon("phone")}<span>{PHONE}</span></a>
      <a class="btn btn-primary btn-sm bar-cta" href="book.html">Book a boat</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu" data-menu>{icon("menu", "i i-open")}{icon("close", "i i-close")}</button>
    </div>
  </div>
</header>
'''

def cta(title="Ready when you are.", text="Pick a night and a time, pay on Venmo, and the boat is yours."):
    return f'''<section class="cta-band" aria-labelledby="cta-title">
    <div class="wrap cta-grid">
      <div>
        <h2 id="cta-title">{title}</h2>
        <p>{text}</p>
      </div>
      <div class="cta-actions">
        <a class="cta-phone" href="tel:{TEL}">{icon("phone")} {PHONE}</a>
        <a class="btn btn-light" href="book.html">Book a boat {icon("arrow")}</a>
      </div>
    </div>
  </section>
'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="./"><span class="brand-mark" aria-hidden="true">D</span><span class="brand-name" style="color:#fff">Derick's Boat Tours<small>Lake Austin · Austin, TX</small></span></a>
        <p>Private Christmas lights cruises on Lake Austin, one group per boat, from the dock by Mozart's.</p>
      </div>
      <div>
        <h2 class="foot-h">Board here</h2>
        <ul>
          <li class="foot-line">{icon("pin")}<span>{ADDR[0]}<br>{ADDR[1]}<br>{ADDR[2]}</span></li>
          <li class="foot-line">{icon("clock")}<span>Every 30 min, 5:30 to 9:30 pm</span></li>
          <li><a href="{MAPS}" rel="noopener noreferrer" target="_blank">Get directions</a></li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Plan your night</h2>
        <ul>
          <li><a href="tour.html">The cruise</a></li>
          <li><a href="private-groups.html">Private groups</a></li>
          <li><a href="book.html">Book a boat</a></li>
          <li><a href="faq.html">FAQ &amp; policies</a></li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Contact</h2>
        <ul>
          <li class="foot-line">{icon("phone")}<a href="tel:{TEL}">{PHONE}</a></li>
          <li>Call or text Derick</li>
          <li class="foot-line">{icon("venmo")}<span>Pay on Venmo @Derick-Zwerneman</span></li>
        </ul>
      </div>
    </div>
    <div class="foot-legal">
      <span>© 2026 Derick's Boat Tours · Austin, Texas</span>
      <span>Photos on this preview are illustrations of the experience, not photos of Derick's boat or the actual route.</span>
      <span class="legal-links"><a href="privacy.html">Privacy policy</a> · <a href="accessibility.html">Accessibility</a></span>
    </div>
  </div>
</footer>
</body>
</html>
'''

def page_hero(crumb, eyebrow, h1, lede, photo=None, alt=""):
    ph = f"<picture>{pic(photo, alt, eager=True)}</picture>" if photo else ""
    cls = "page-hero has-photo" if photo else "page-hero"
    return f'''<section class="{cls}">
    {ph}
    <div class="wrap">
      <p class="crumbs"><a href="./">Home</a> / {crumb}</p>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
    </div>
  </section>
'''

def board(dark=True):
    cells = "".join(f'<a href="book.html?t={v}" aria-label="Book the {l} pm boat"><b>{l}</b><span>Book {icon("arrow","i i-sm")}</span></a>' for v, l in TIMES)
    return f'<div class="board" role="group" aria-label="Departure times, pm">{cells}</div>'

ROUTE_SVG = '''<svg viewBox="0 0 1200 450" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="1200" height="450" fill="#0C2230"/>
  <path d="M0 140 C160 110 300 160 460 130 C640 96 780 150 960 116 C1060 98 1140 110 1200 104 L1200 0 L0 0Z" fill="#163447"/>
  <path d="M0 140 C160 110 300 160 460 130 C640 96 780 150 960 116 C1060 98 1140 110 1200 104" fill="none" stroke="#2a4c60" stroke-width="2"/>
  <g id="routeLights"></g>
  <path d="M150 300 C260 250 360 240 480 246 C620 254 720 230 860 226 C960 224 1020 246 1040 276 C1000 312 900 312 780 304 C620 294 480 312 330 320 C250 324 190 318 150 300" fill="none" stroke="#F2B84B" stroke-width="3" stroke-dasharray="8 10" stroke-linecap="round"/>
  <circle cx="150" cy="300" r="10" fill="#C43A2C" stroke="#fff" stroke-width="3"/>
  <text x="150" y="352" fill="#fff" font-family="Inter, sans-serif" font-size="18" font-weight="600" text-anchor="middle">Dock by Mozart's</text>
  <text x="620" y="210" fill="#E4EAEC" font-family="Inter, sans-serif" font-size="17" text-anchor="middle">Lakefront homes lit for the holidays</text>
  <text x="1040" y="342" fill="#E4EAEC" font-family="Inter, sans-serif" font-size="17" text-anchor="middle">Turn for home</text>
</svg>'''

def route_lights():
    import random
    r = random.Random(11); out = []
    cols = ["#F2B84B", "#ffffff", "#E25A4A", "#9FD3C7"]
    for i in range(80):
        x = r.random()*1200; y = 112 + 16*__import__("math").sin(x/90) + r.random()*22
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.random()*2+1.5:.1f}" fill="{cols[i%4]}" opacity="{.6+r.random()*.4:.2f}"/><rect x="{x-1:.0f}" y="{y+24:.0f}" width="2" height="{8+r.random()*30:.0f}" fill="#F2B84B" opacity=".22"/>')
    return "".join(out)

def write(name, html):
    with open(os.path.join(OUT, name), "w") as f: f.write(html)

# ---------------------------------------------------------------- home
SLIDES = [("lake-lights", "The shoreline from the water, mid-cruise", "Lakefront homes lit for the holidays, reflected on Lake Austin at night"),
          ("lakefront", "Boathouses dressed for the season", "A lakefront house and boathouse covered in Christmas lights, seen from a boat"),
          ("boat-dock", "Your boat, waiting at the dock", "A white wake boat strung with warm lights, tied up at a wooden dock at night")]
slides = "\n".join(f'      <figure class="hero-slide{" is-active" if k==0 else ""}" data-slide>{pic(n, a, eager=(k==0))}</figure>' for k, (n, c, a) in enumerate(SLIDES))
dots = "\n".join(f'        <button class="hero-dot{" is-active" if k==0 else ""}" type="button" data-dot aria-pressed="{str(k==0).lower()}">{c}</button>' for k, (n, c, a) in enumerate(SLIDES))
write("index.html", head("Derick's Boat Tours | Christmas Lights Boat Tours on Lake Austin",
  "Private Christmas lights boat tours on Lake Austin. A new Centurion for up to 13 guests, $500 per group, leaving every 30 minutes from 5:30 to 9:30 pm from the dock by Mozart's.",
  "index.html", [LD_TRIP], preload="lake-lights").replace("<head>", "<head>", 1) + '<body class="page-home">\n' + header("") + f'''<main id="main">
  <section class="hero" data-hero aria-label="Introduction">
    <div class="hero-media">
{slides}
    </div>
    <div class="wrap hero-body">
      <p class="eyebrow">Lake Austin · This holiday season</p>
      <h1>Christmas lights, seen from the water.</h1>
      <p class="lede">A private evening cruise for your group of up to 13 on a brand-new Centurion. Board at the dock by Mozart's and watch the shoreline light up.</p>
      <div class="hero-actions">
        <a class="btn btn-light" href="book.html">Book a boat {icon("arrow")}</a>
        <a class="btn btn-ghost" href="tel:{TEL}">{icon("phone")} Call or text {PHONE}</a>
      </div>
      <div class="hero-foot">
        <div class="hero-dots" aria-label="Photos">
{dots}
        </div>
        <p class="hero-note">$500 per group · up to 13 guests</p>
      </div>
    </div>
  </section>

  <section class="section" aria-label="About the cruise">
    <div class="wrap intro-grid" data-reveal>
      <p class="intro-text">From the road you catch a few houses at a time. From the lake you see the whole shoreline at once, every dock and tree doubled in the water. That's the view Derick takes you to, with nobody on board but your group.</p>
      <div class="stats">
        <div class="stat"><b>$500</b><span>The whole boat</span></div>
        <div class="stat"><b>13</b><span>Guests at most</span></div>
        <div class="stat"><b>30 min</b><span>Between departures</span></div>
        <div class="stat"><b>New</b><span>Centurion boat</span></div>
      </div>
    </div>
  </section>

  <section class="section section-paper" aria-labelledby="ways-title">
    <div class="wrap">
      <div class="section-head" data-reveal>
        <div><p class="eyebrow">Plan your night</p><h2 id="ways-title">One boat, one group, one great night.</h2></div>
        <p>Every departure is private. Bring the family, a date, or the whole team, and see the lights the way the people who live on the lake do.</p>
      </div>
      <div class="cards">
        <a class="card" href="tour.html" data-reveal><figure>{pic("lakefront", "A lit boathouse seen from the water", sizes="(max-width:640px) 100vw, 33vw", widths=(480,800))}</figure><div class="card-body"><h3>The holiday lights cruise</h3><p>How the evening goes, the route past the lit shoreline, and what to bring.</p><span class="more">See the cruise {icon("arrow","i i-sm")}</span></div></a>
        <a class="card" href="private-groups.html" data-reveal><figure>{pic("family", "A family under plaid blankets with cocoa on the boat", sizes="(max-width:640px) 100vw, 33vw", widths=(480,800))}</figure><div class="card-body"><h3>Private groups</h3><p>Family nights, date nights, team outings and bigger groups across back-to-back boats.</p><span class="more">Plan a group {icon("arrow","i i-sm")}</span></div></a>
        <a class="card" href="faq.html" data-reveal><figure>{pic("dock-dusk", "The dock on Lake Austin at dusk", sizes="(max-width:640px) 100vw, 33vw", widths=(480,800))}</figure><div class="card-body"><h3>Questions &amp; policies</h3><p>Pricing, weather, where to park, what to wear, and how payment works.</p><span class="more">Read the FAQ {icon("arrow","i i-sm")}</span></div></a>
      </div>
    </div>
  </section>

  <section class="section section-dark" aria-labelledby="dep-title">
    <div class="wrap departures">
      <div data-reveal>
        <p class="eyebrow">Departures</p>
        <h2 id="dep-title">A boat every 30 minutes, every evening.</h2>
        <p style="margin-top:18px">Pick a time to start booking. Later boats leave in full dark, when the lights look their best.</p>
        <p style="margin-top:26px"><a class="btn btn-light" href="book.html">See all dates {icon("arrow")}</a></p>
      </div>
      <div data-reveal>{board()}<p class="board-note">All times pm. Leaving from the dock by Mozart's.</p></div>
    </div>
  </section>

  <section class="why" aria-labelledby="why-title">
    <div class="why-grid">
      <figure>{pic("boat-dock", "A white wake boat strung with warm lights at a wooden dock", sizes="(max-width:1060px) 100vw, 50vw")}</figure>
      <div class="why-body" data-reveal>
        <p class="eyebrow">Why Derick's</p>
        <h2 id="why-title">Not a party barge. Your own boat.</h2>
        <p>Big holiday cruises pack strangers onto pontoons and double-deckers. Derick takes one group at a time on a brand-new Centurion, with deep seats and a smooth ride.</p>
        <ul class="checks">
          <li>{icon("check")}<span>Private: only your group on board</span></li>
          <li>{icon("check")}<span>One price, $500, for up to 13 guests</span></li>
          <li>{icon("check")}<span>Board steps from Mozart's on Lake Austin Blvd</span></li>
          <li>{icon("check")}<span>Book online and pay on Venmo</span></li>
        </ul>
        <a class="btn btn-ghost" href="tour.html">About the cruise {icon("arrow")}</a>
      </div>
    </div>
  </section>

  {cta()}
</main>
''' + FOOTER)

# ---------------------------------------------------------------- tour
write("tour.html", head("The Holiday Lights Cruise | Derick's Boat Tours",
  "How Derick's private Christmas lights cruise on Lake Austin works: boarding by Mozart's, the route past lit lakefront homes, departures every 30 minutes, and what to bring.",
  "tour.html", [LD_TRIP], preload="lakefront") + '<body class="page-inner">\n' + header("tour.html") + f'''<main id="main">
  {page_hero("The cruise", "The holiday lights cruise", "An evening on Lake Austin, made for the lights.", "One group, one boat, and the best view of the lakefront homes dressed for the season.", "lakefront", "A lakefront house and boathouse covered in Christmas lights, seen from a boat")}

  <section class="section" aria-labelledby="eve-title">
    <div class="wrap split">
      <figure data-reveal>{pic("family", "A family under plaid blankets with hot cocoa on the boat at night", sizes="(max-width:1060px) 100vw, 50vw")}</figure>
      <div data-reveal>
        <p class="eyebrow">How the evening goes</p>
        <h2 id="eve-title">No crowds, no tickets to print.</h2>
        <ol class="steps">
          <li><b>Arrive</b><p>Get to the dock by Mozart's about 10 minutes before your time.</p></li>
          <li><b>Board</b><p>Derick welcomes your group aboard. Find a seat and get comfortable.</p></li>
          <li><b>Cruise</b><p>Head out along the shoreline past lakefront homes and docks lit for the holidays. <span class="confirm">Confirm trip length</span></p></li>
          <li><b>Return</b><p>Back at the same dock with a phone full of photos.</p></li>
        </ol>
      </div>
    </div>
  </section>

  <section class="section section-paper" aria-labelledby="route-title">
    <div class="wrap">
      <div class="section-head" data-reveal>
        <div><p class="eyebrow">The route</p><h2 id="route-title">Out along the lit shoreline and back.</h2></div>
        <p>A sketch of the evening, not a map. Derick picks the stretch of shoreline with the best displays that night. <span class="confirm">Confirm route</span></p>
      </div>
      <div class="route" role="img" aria-label="Sketch of the route from the dock by Mozart's along the lit shoreline and back" data-reveal>{ROUTE_SVG.replace('<g id="routeLights"></g>', '<g>' + route_lights() + '</g>')}</div>
    </div>
  </section>

  <section class="section section-dark" aria-labelledby="dep2-title">
    <div class="wrap departures">
      <div data-reveal>
        <p class="eyebrow">Departures &amp; price</p>
        <h2 id="dep2-title">$500 for the whole boat.</h2>
        <p style="margin-top:18px">Up to 13 guests, whether you bring 2 people or 13. Boats leave every 30 minutes from 5:30 to 9:30 pm.</p>
      </div>
      <div data-reveal>{board()}<p class="board-note">Tap a time to book it. All times pm.</p></div>
    </div>
  </section>

  <section class="section" aria-labelledby="boat-title">
    <div class="wrap split flip">
      <figure data-reveal>{pic("boat-dock", "A white wake boat strung with warm lights at a wooden dock at night", sizes="(max-width:1060px) 100vw, 50vw")}</figure>
      <div data-reveal>
        <p class="eyebrow">The boat</p>
        <h2 id="boat-title">A brand-new Centurion.</h2>
        <p class="lede">Centurion builds premium wake and surf boats with deep, comfortable seating and a smooth, quiet ride.</p>
        <dl class="spec">
          <dt>Boat</dt><dd>Centurion, brand new</dd>
          <dt>Guests</dt><dd>Up to 13</dd>
          <dt>Captain</dt><dd>Derick <span class="confirm">Add license details</span></dd>
          <dt>On board</dt><dd>Life jackets for every guest <span class="confirm">Confirm extras</span></dd>
        </dl>
      </div>
    </div>
  </section>

  <section class="section section-paper" aria-labelledby="bring-title">
    <div class="wrap">
      <div class="section-head" data-reveal><div><p class="eyebrow">Before you go</p><h2 id="bring-title">What to bring.</h2></div></div>
      <div class="cols-3 rule-top">
        <div data-reveal><h3>Warm layers</h3><p>It's colder on the water at night than on shore. Jackets, hats and gloves make it better.</p></div>
        <div data-reveal><h3>A blanket</h3><p>Bundle up together and stay cozy for the whole cruise. <span class="confirm">Confirm if blankets are provided</span></p></div>
        <div data-reveal><h3>Your phone</h3><p>The reflections on the water make for the best holiday photos of the year.</p></div>
      </div>
    </div>
  </section>

  {cta()}
</main>
''' + FOOTER)

# ---------------------------------------------------------------- private groups
write("private-groups.html", head("Private Groups & Events | Derick's Boat Tours",
  "Book a private Christmas lights cruise on Lake Austin for family nights, date nights, team outings and bigger groups. $500 per boat for up to 13 guests.",
  "private-groups.html", preload="family") + '<body class="page-inner">\n' + header("private-groups.html") + f'''<main id="main">
  {page_hero("Private groups", "Private groups", "The boat is yours, so make it a night that matters.", "Every departure is private: one group, up to 13 guests, one price.", "family", "A family under plaid blankets with hot cocoa on the boat at night")}

  <section class="section" aria-labelledby="occ-title">
    <div class="wrap">
      <div class="section-head" data-reveal><div><p class="eyebrow">Made for</p><h2 id="occ-title">Who books Derick's.</h2></div><p>Same boat, same $500 price, whatever the occasion.</p></div>
      <ul class="rows">
        <li data-reveal><h3>Family nights</h3><p>Grandparents, cousins and kids together on one boat, with the best view of the lights in Austin.</p><a class="more" href="book.html">Book {icon("arrow","i i-sm")}</a></li>
        <li data-reveal><h3>Date night</h3><p>A quiet cruise for two under the lights. Pick a later boat for full dark.</p><a class="more" href="book.html?t=20:00">Book 8:00 pm {icon("arrow","i i-sm")}</a></li>
        <li data-reveal><h3>Visiting relatives</h3><p>Give out-of-town family a side of Austin they won't see from the road.</p><a class="more" href="book.html">Book {icon("arrow","i i-sm")}</a></li>
        <li data-reveal><h3>Team outings</h3><p>A holiday outing your team will actually talk about. Book back-to-back boats for bigger teams.</p><a class="more" href="tel:{TEL}">Call Derick {icon("arrow","i i-sm")}</a></li>
        <li data-reveal><h3>Gift a cruise</h3><p>A night on the lake for someone who has everything. <span class="confirm">Confirm gift option</span></p><a class="more" href="tel:{TEL}">Ask about gifts {icon("arrow","i i-sm")}</a></li>
      </ul>
    </div>
  </section>

  <section class="section section-paper" aria-labelledby="big-title">
    <div class="wrap split">
      <figure data-reveal>{pic("lake-lights", "Lakefront homes lit for the holidays reflected on Lake Austin", sizes="(max-width:1060px) 100vw, 50vw")}</figure>
      <div data-reveal>
        <p class="eyebrow">More than 13?</p>
        <h2 id="big-title">Book back-to-back boats.</h2>
        <p class="lede">Boats leave every 30 minutes, so a group of 20 or 30 can split across two or three departures and meet up at Mozart's before or after.</p>
        <ul class="checks" style="color:var(--text)">
          <li>{icon("check")}<span>13 guests per boat, $500 each</span></li>
          <li>{icon("check")}<span>Departures 30 minutes apart, 5:30 to 9:30 pm</span></li>
          <li>{icon("check")}<span>Call or text Derick to plan it together</span></li>
        </ul>
        <a class="btn btn-outline" href="tel:{TEL}">{icon("phone")} {PHONE}</a>
      </div>
    </div>
  </section>

  {cta("Pick your night.", "Every boat is private, so the sooner you book, the better the times.")}
</main>
''' + FOOTER)

# ---------------------------------------------------------------- book
write("book.html", head("Book a Boat | Derick's Boat Tours",
  "Book a private Christmas lights boat tour on Lake Austin. Pick a night and a departure between 5:30 and 9:30 pm, then pay $500 for the whole boat on Venmo.",
  "book.html", [LD_TRIP]) + '<body class="page-inner">\n' + header("book.html") + f'''<main id="main">
  {page_hero("Book", "Book a boat", "Pick your night.", "Choose a date and a departure, tell us who's coming, and pay $500 for the whole boat on Venmo.")}

  <section class="section" aria-label="Booking">
    <div class="wrap book-grid">
      <form class="book-form" data-book novalidate>
        <h2>1. Pick a night</h2>
        <div class="fields"><label class="field full">Date<input id="bDate" name="date" type="date" required></label></div>
        <h2>2. Pick a time</h2>
        <div class="slots" id="slots" role="group" aria-label="Departure times"></div>
        <h2>3. How many are coming</h2>
        <div class="fields">
          <label class="field">Guests<select id="bGuests" name="guests"></select></label>
        </div>
      </form>
      <aside class="ticket" aria-live="polite">
        <h2>Your trip</h2>
        <dl>
          <dt>Night</dt><dd id="tDate">Pick a date</dd>
          <dt>Leaves at</dt><dd id="tTime">Pick a time</dd>
          <dt>Guests</dt><dd id="tGuests">2 of 13</dd>
          <dt>Board at</dt><dd>Dock by Mozart's</dd>
        </dl>
        <div class="total"><span>Whole boat</span><b>$500</b></div>
        <button class="btn btn-primary" id="payBtn" type="button">Pay $500 with Venmo</button>
        <p class="form-note" id="bNote" role="status"></p>
        <small>Venmo opens with the night, time and group size filled in, and nothing else. Venmo payments can be public, so switch this one to Private. Then text Derick at <a class="nw" href="sms:{TEL}">{PHONE}</a> so he can confirm your time and send the boarding spot. By texting, you agree to get replies about your trip only, never marketing. Msg &amp; data rates may apply.</small>
      </aside>
    </div>
  </section>

  <section class="section section-paper" aria-labelledby="pol-title">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Policies</p><h2 id="pol-title">Before you book.</h2></div></div>
      <div class="cols-3 rule-top">
        <div><h3>Payment</h3><p>$500 per boat, paid on Venmo to @Derick-Zwerneman when you book.</p></div>
        <div><h3>Weather</h3><p>If wind, rain or lightning makes the lake unsafe, Derick will move your trip to another night. <span class="confirm">Add refund policy</span></p></div>
        <div><h3>Arrival</h3><p>Boats leave on time so the next group can go. Please arrive 10 minutes early.</p></div>
      </div>
    </div>
  </section>
</main>
''' + FOOTER)

# ---------------------------------------------------------------- faq
FAQ = [
 ("Booking &amp; price", [
  ("Is the $500 per person?", "No. $500 books the whole boat for your group, whether that's 2 people or 13."),
  ("How do I pay?", "On Venmo, to @Derick-Zwerneman. The booking page opens Venmo with $500 and your trip details filled in."),
  ("What if we have more than 13 people?", "Book two back-to-back departures, or call Derick at (512) 744-8402 to plan it together."),
  ("What's the cancellation policy?", '<span class="confirm">Add cancellation and refund policy</span>'),
 ]),
 ("The cruise", [
  ("How long is the cruise?", '<span class="confirm">Add trip length</span>'),
  ("Which time is best?", "It's dark by about 6:00 in December, so any boat from 6:00 on shows the lights at their brightest. The 5:30 boat catches the last of dusk."),
  ("Can we see Mozart's Festival of Lights?", 'Mozart\'s light show runs nightly from November 21 to January 3, with shows starting at 6 pm, right by the dock. <span class="confirm">Confirm what\'s visible from the boat</span>'),
  ("Can we bring food or drinks?", '<span class="confirm">Add food and drink policy</span>'),
  ("Are kids welcome?", 'Yes, with an adult. Life jackets are on board for every guest. <span class="confirm">Confirm kids\' life jacket sizes</span>'),
 ]),
 ("On the day", [
  ("Where do we board?", "At the dock by Mozart's Coffee Roasters, 3825 Lake Austin Blvd. Text Derick after you book and he'll send you the exact spot."),
  ("Where do we park?", '<span class="confirm">Add parking details</span>'),
  ("What should we wear?", "Dress warmer than you think. It's colder on the water at night, so bring jackets, hats and a blanket."),
  ("What if the weather turns?", "Safety comes first. If conditions aren't safe, Derick will contact you to pick another night."),
 ]),
]
groups = "\n".join('<div class="faq-group" data-reveal><h2>' + g + '</h2>' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qs) + '</div>' for g, qs in FAQ)
ld_faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q.replace("&amp;", "&"), "acceptedAnswer": {"@type": "Answer", "text": a}} for g, qs in FAQ for q, a in qs if "confirm" not in a]}
write("faq.html", head("FAQ & Policies | Derick's Boat Tours",
  "Answers about Derick's Christmas lights boat tours on Lake Austin: price per group, payment on Venmo, times, boarding by Mozart's, weather and what to wear.",
  "faq.html", [ld_faq]) + '<body class="page-inner">\n' + header("faq.html") + f'''<main id="main">
  {page_hero("FAQ", "FAQ &amp; policies", "Good questions.", "Everything people ask before a night on the lake.")}
  <section class="section" aria-label="Questions">
    <div class="wrap faq-grid">
      <aside class="faq-aside">
        <h2 style="font-size:1.5rem">Still wondering?</h2>
        <p style="margin-top:10px">Call or text Derick. He's the one driving the boat.</p>
        <a class="big-phone" href="tel:{TEL}" style="font-size:1.8rem">{PHONE}</a>
        <p style="margin-top:18px"><a class="btn btn-primary" href="book.html">Book a boat {icon("arrow")}</a></p>
      </aside>
      <div>
{groups}
      </div>
    </div>
  </section>
  {cta()}
</main>
''' + FOOTER)

# ---------------------------------------------------------------- contact
write("contact.html", head("Contact & Directions | Derick's Boat Tours",
  "Call or text Derick at (512) 744-8402. Boats board at the dock by Mozart's Coffee Roasters, 3825 Lake Austin Blvd, Austin, TX, every 30 minutes from 5:30 to 9:30 pm.",
  "contact.html") + '<body class="page-inner">\n' + header("contact.html") + f'''<main id="main">
  {page_hero("Contact", "Contact &amp; directions", "Find the dock by Mozart's.", "Call or text Derick any time, and meet at the dock 10 minutes before your boat.", "dock-dusk", "The dock on Lake Austin at dusk")}
  <section class="section" aria-label="Contact details">
    <div class="wrap contact-grid">
      <div data-reveal>
        <p class="eyebrow">Call or text</p>
        <a class="big-phone" href="tel:{TEL}">{PHONE}</a>
        <p class="lede">Derick answers his own phone. Text is great for quick questions.</p>
        <p class="eyebrow" style="margin-top:40px">Where to board</p>
        <address>{ADDR[0]}<br>{ADDR[1]}<br>{ADDR[2]}</address>
        <p style="margin-top:20px"><a class="btn btn-outline" href="{MAPS}" rel="noopener noreferrer" target="_blank">{icon("pin")} Get directions</a></p>
        <p class="eyebrow" style="margin-top:40px">Departures</p>
        <table class="hours">
          <tr><th>Every evening</th><td>5:30 to 9:30 pm</td></tr>
          <tr><th>How often</th><td>Every 30 minutes</td></tr>
          <tr><th>Season</th><td><span class="confirm">Add season dates</span></td></tr>
        </table>
        <p style="margin-top:14px;font-weight:600;color:var(--lake)" data-tonight></p>
      </div>
      <div class="map" role="img" aria-label="Sketch of Lake Austin with the dock by Mozart's marked" data-reveal>
        <svg viewBox="0 0 600 510" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
          <path d="M-20 320 C80 280 150 340 240 300 C330 260 380 320 470 270 C530 238 580 250 640 230 L640 330 C580 342 540 330 480 360 C390 402 330 350 240 382 C150 414 90 370 -20 400Z" fill="#9CC5C9"/>
          <path d="M-20 320 C80 280 150 340 240 300 C330 260 380 320 470 270 C530 238 580 250 640 230" fill="none" stroke="#6EA6AB" stroke-width="2"/>
          <path d="M-10 200 C120 186 230 220 350 180 C440 150 520 160 620 130" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>
          <text x="36" y="176" font-family="Inter, sans-serif" font-size="16" fill="#5C6870">Lake Austin Blvd</text>
          <text x="320" y="392" font-family="Inter, sans-serif" font-size="16" fill="#2F5B5F">Lake Austin</text>
          <line x1="258" y1="236" x2="258" y2="296" stroke="#0C2230" stroke-width="2"/>
          <circle cx="258" cy="302" r="11" fill="#C43A2C" stroke="#fff" stroke-width="3"/>
          <rect x="166" y="208" width="184" height="32" rx="4" fill="#0C2230"/>
          <text x="258" y="229" font-family="Inter, sans-serif" font-size="15" font-weight="600" fill="#fff" text-anchor="middle">Board here, by Mozart's</text>
        </svg>
      </div>
    </div>
  </section>
  {cta()}
</main>
''' + FOOTER)

# ---------------------------------------------------------------- 404
write("404.html", head("Page not found | Derick's Boat Tours", "This page drifted off. Head back to Derick's Boat Tours.", "404.html").replace('<link rel="stylesheet" href="assets/css/site.css">', '<base href="/dericks-boat-tours/">\n<link rel="stylesheet" href="assets/css/site.css">') + '<body class="page-inner">\n' + header("") + f'''<main id="main" class="lost">
  <div>
    <p class="eyebrow">404</p>
    <h1>This page drifted off.</h1>
    <p class="lede" style="margin:16px auto 28px">The link may be old. The boats are still running.</p>
    <a class="btn btn-primary" href="./">Back to home {icon("arrow")}</a>
  </div>
</main>
''' + FOOTER)

# ---------------------------------------------------------------- site files
pages = ["", "tour.html", "private-groups.html", "book.html", "faq.html", "contact.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-08</lastmod></url>\n" for p in pages) + "</urlset>\n")
write("robots.txt", f"# Preview: kept out of search until launch. At launch, change to Allow: / and keep the sitemap line.\nUser-agent: *\nDisallow: /\nSitemap: {BASE}sitemap.xml\n")
write("llms.txt", f"""# Derick's Boat Tours

> Private Christmas lights boat tours on Lake Austin in Austin, Texas. One group per boat, up to 13 guests, $500 per group. Departures every 30 minutes from 5:30 to 9:30 pm from the dock by Mozart's Coffee Roasters, 3825 Lake Austin Blvd. Book online and pay on Venmo. Call or text Derick at {PHONE}.

## Pages
- [Home]({BASE}): overview, departures, why a private boat
- [The cruise]({BASE}tour.html): how the evening goes, route, the boat, what to bring
- [Private groups]({BASE}private-groups.html): family nights, date nights, team outings, groups over 13
- [Book a boat]({BASE}book.html): pick a date and time, pay $500 on Venmo
- [FAQ & policies]({BASE}faq.html): price, payment, weather, boarding, what to wear
- [Contact & directions]({BASE}contact.html): phone, boarding address, departure times
""")
write("assets/site.webmanifest", json.dumps({"name": "Derick's Boat Tours", "short_name": "Derick's Boats", "icons": [{"src": "img/brand/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}, {"src": "img/brand/icon-512.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#0C2230", "background_color": "#0C2230", "display": "browser", "start_url": "../"}, indent=1))
open(os.path.join(OUT, ".nojekyll"), "w").close()
print("built", len(os.listdir(OUT)), "entries")
