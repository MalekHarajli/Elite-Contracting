#!/usr/bin/env python3
"""
Builds the 3 Cedar Garden pages (index.html, menu.html, visit.html).

Edit the CONFIG block below (phone, DoorDash link, Instagram link, hours,
domain), edit menu_data.py for menu changes, then run:

    python3 cedar-garden/build/build.py
"""
import json
import pathlib
import sys
from html import escape

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from menu_data import MENU  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------
# CONFIG — swap the placeholders marked TODO when you have them
# ------------------------------------------------------------------
CONFIG = {
    "name": "Cedar Garden Restaurant",
    "site_url": "https://www.cedargardenscs.com",       # TODO: real domain
    "phone_display": "(586) 000-0000",                  # TODO: real phone
    "phone_tel": "+15860000000",                        # TODO: real phone, digits only
    "doordash_url": "https://www.doordash.com/search/store/cedar%20garden%20st%20clair%20shores/",  # TODO: exact store link
    "instagram_url": "",                                # TODO: add when the account is live
    "street": "23417 Greater Mack Ave",
    "city": "St. Clair Shores",
    "region": "MI",
    "zip": "48080",
    "years": "30+",
    # TODO: real hours. Leave the list empty to show "Call for today's hours".
    # Example: ("Mon – Thu", "11:00 AM – 9:00 PM", "Mo-Th 11:00-21:00")
    "hours": [],
}

C = CONFIG
ADDRESS_LINE = f'{C["street"]}, {C["city"]}, {C["region"]} {C["zip"]}'
MAPS_Q = "Cedar Garden Restaurant " + ADDRESS_LINE
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=" + MAPS_Q.replace(" ", "+").replace(",", "%2C")
MAPS_EMBED = "https://www.google.com/maps?q=" + MAPS_Q.replace(" ", "+").replace(",", "%2C") + "&output=embed"
NEARBY = ["St. Clair Shores", "Grosse Pointe", "Roseville", "Eastpointe", "Harper Woods", "Clinton Township", "Macomb County"]

# ------------------------------------------------------------------
# Icons
# ------------------------------------------------------------------
I = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 3h3l2 5-2.5 1.5a11 11 0 0 0 7 7L16 14l5 2v3a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "doordash": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.071 8.409a6.09 6.09 0 0 0-5.396-3.228H.584A.589.589 0 0 0 .17 6.184L3.894 9.93a1.752 1.752 0 0 0 1.245.516h12.049a1.554 1.554 0 1 1 .031 3.108H8.91a.589.589 0 0 0-.415 1.003l3.725 3.747a1.75 1.75 0 0 0 1.244.516h3.757c4.887 0 8.584-5.225 5.85-10.411"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "dine": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2 1-3 4-3 7s1 4 3 4"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M3 16V12l2-5h11l3 5h2v4h-2M7 16h8"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
}


def ig_href():
    return C["instagram_url"] or "#instagram-coming-soon"


# ------------------------------------------------------------------
# Shared chrome
# ------------------------------------------------------------------
def head(title, desc, path, extra_ld=None):
    url = C["site_url"] + ("/" + path if path else "/")
    ld = [restaurant_ld()]
    if extra_ld:
        ld.append(extra_ld)
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="geo.region" content="US-MI">
<meta name="geo.placename" content="St. Clair Shores">
<meta name="theme-color" content="#12301f">
<meta property="og:type" content="restaurant">
<meta property="og:site_name" content="{C['name']}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C['site_url']}/assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
{ld_html}
</head>
<body>
"""


def header(active):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'

    return f"""<div class="ribbon">Now Open for Dine-In<span class="rb-extra"> <span>·</span> Serving St. Clair Shores for {C['years']} Years</span></div>
<header class="site-header">
  <nav class="container nav" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Cedar Garden Restaurant home">
      <img src="assets/logo.png" alt="Cedar Garden Restaurant logo" width="790" height="440">
    </a>
    <ul class="nav-links" id="nav-links">
      {link("index.html", "Home", "home")}
      {link("menu.html", "Menu", "menu")}
      {link("visit.html", "Our Story &amp; Visit", "visit")}
      <li class="mobile-only"><a class="btn btn-primary" href="tel:{C['phone_tel']}">{I['phone']} Call {C['phone_display']}</a></li>
      <li class="mobile-only"><a class="btn btn-dd" href="{C['doordash_url']}" target="_blank" rel="noopener">{I['doordash']} Order on DoorDash</a></li>
    </ul>
    <div class="nav-cta">
      <a class="btn btn-dd" href="{C['doordash_url']}" target="_blank" rel="noopener">{I['doordash']} Order</a>
      <a class="btn btn-primary" href="tel:{C['phone_tel']}">{I['phone']} Call</a>
    </div>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">{I['menu']}</button>
  </nav>
</header>
"""


def footer():
    hours = hours_list()
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img class="footer-logo" src="assets/logo-light.png" alt="Cedar Garden Restaurant" width="790" height="440" loading="lazy">
        <p>Lebanese &amp; Middle Eastern cooking on Greater Mack for {C['years']} years. Proudly serving {", ".join(NEARBY[:-1])} and all of {NEARBY[-1]}.</p>
        <div class="socials">
          <a href="{ig_href()}" aria-label="Cedar Garden on Instagram" {'target="_blank" rel="noopener"' if C['instagram_url'] else ''}>{I['instagram']}</a>
          <a href="{C['doordash_url']}" aria-label="Order Cedar Garden on DoorDash" target="_blank" rel="noopener">{I['doordash']}</a>
          <a href="tel:{C['phone_tel']}" aria-label="Call Cedar Garden">{I['phone']}</a>
        </div>
      </div>
      <div>
        <h4>Visit</h4>
        <address style="font-style:normal">{C['street']}<br>{C['city']}, {C['region']} {C['zip']}</address>
        <p style="margin-top:12px"><a href="{MAPS_LINK}" target="_blank" rel="noopener">Get directions →</a></p>
      </div>
      <div>
        <h4>Hours</h4>
        {hours}
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="menu.html">Full Menu</a></li>
          <li><a href="visit.html">Our Story &amp; Visit</a></li>
          <li><a href="tel:{C['phone_tel']}">{C['phone_display']}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Cedar Garden Restaurant · St. Clair Shores, Michigan</span>
      <span>Lebanese · Mediterranean · Shawarma · Lamb Chops · Fresh Juice</span>
    </div>
  </div>
</footer>
<a class="fab" href="tel:{C['phone_tel']}">{I['phone']} Call Now</a>
<script src="js/main.js" defer></script>
</body>
</html>
"""


def hours_list():
    if not C["hours"]:
        return f'<p>Call for today\'s hours<br><a href="tel:{C["phone_tel"]}">{C["phone_display"]}</a></p>'
    rows = "".join(f"<li><span>{d}</span><span>{t}</span></li>" for d, t, _ in C["hours"])
    return f'<ul class="hours">{rows}</ul>'


def restaurant_ld():
    ld = {
        "@context": "https://schema.org",
        "@type": "Restaurant",
        "@id": C["site_url"] + "/#restaurant",
        "name": C["name"],
        "alternateName": "Cedar Garden",
        "description": "Family-owned Lebanese and Middle Eastern restaurant in St. Clair Shores, Michigan for over 30 years. Shawarma, lamb chops, shish kabob, fattoush, hommous, falafel, seafood and a fresh-squeezed juice bar. Now open for dine-in, takeout and DoorDash delivery.",
        "url": C["site_url"] + "/",
        "logo": C["site_url"] + "/assets/logo.png",
        "image": C["site_url"] + "/assets/og-image.jpg",
        "telephone": C["phone_tel"],
        "priceRange": "$$",
        "servesCuisine": ["Lebanese", "Middle Eastern", "Mediterranean", "Arabic", "Greek", "Seafood", "Juice Bar"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": C["street"],
            "addressLocality": C["city"],
            "addressRegion": C["region"],
            "postalCode": C["zip"],
            "addressCountry": "US",
        },
        "areaServed": [{"@type": "City", "name": n} for n in NEARBY[:-1]],
        "hasMenu": C["site_url"] + "/menu.html",
        "acceptsReservations": "True",
        "hasMap": MAPS_LINK,
        "potentialAction": {
            "@type": "OrderAction",
            "target": {"@type": "EntryPoint", "urlTemplate": C["doordash_url"]}
        },
    }
    same = [u for u in [C["instagram_url"]] if u]
    if same:
        ld["sameAs"] = same
    if C["hours"]:
        ld["openingHours"] = [h for _, _, h in C["hours"]]
    return ld


def ph(label, cls="", extra=""):
    """Image placeholder. Replace with: <div class="ph"><img src="assets/photo.jpg" alt="..."></div>"""
    return f'<div class="ph {cls}" data-label="{escape(label)}" role="img" aria-label="{escape(label)}" {extra}></div>'


def visit_block():
    return f"""<section class="bg-cream" id="visit">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Find Us</p>
      <h2>On Greater Mack, Since Day One</h2>
      <span class="rule"></span>
    </div>
    <div class="visit-grid reveal">
      <div>
        <h3>Location</h3>
        <p>{C['street']}<br>{C['city']}, {C['region']} {C['zip']}</p>
        <p style="margin-top:18px"><a class="btn btn-outline" href="{MAPS_LINK}" target="_blank" rel="noopener">{I['pin']} Directions</a></p>
      </div>
      <div>
        <h3>Hours</h3>
        {hours_list()}
      </div>
      <div>
        <h3>Reserve &amp; Order</h3>
        <p>Call ahead for large parties, or have dinner delivered.</p>
        <p style="margin-top:18px; display:flex; gap:10px; flex-wrap:wrap">
          <a class="btn btn-primary" href="tel:{C['phone_tel']}">{I['phone']} {C['phone_display']}</a>
          <a class="btn btn-dd" href="{C['doordash_url']}" target="_blank" rel="noopener">{I['doordash']} DoorDash</a>
        </p>
      </div>
    </div>
    <iframe class="map reveal" title="Map to Cedar Garden Restaurant, St. Clair Shores" src="{MAPS_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>
"""


# ------------------------------------------------------------------
# Pages
# ------------------------------------------------------------------
def page_home():
    dishes = [
        ("Lamb Chops", "Five charbroiled chops with hommous or baba ghannooj.", "Photo: Lamb Chops"),
        ("Shawarma", "Lamb or chicken, slow-roasted and carved to order.", "Photo: Shawarma Plate"),
        ("Fattoush", "Crisp greens, sumac and toasted pita. A house classic.", "Photo: Fattoush Salad"),
        ("Shish Combo", "Kabob, tawook and kafta straight off the grill.", "Photo: Shish Kabob"),
    ]
    dish_html = "".join(
        f'<a class="dish reveal" href="menu.html">{ph(lbl)}<h3>{n}</h3><p>{d}</p></a>' for n, d, lbl in dishes
    )
    body = f"""<main>
<section class="hero" style="padding:0">
  {ph("Hero photo: dining room or signature platter")}
  <div class="hero-inner">
    <img class="hero-logo" src="assets/logo-light.png" alt="" width="790" height="440">
    <h1>Now Open <em>for</em> Dine-In</h1>
    <p class="sub">Lebanese &amp; Middle Eastern cooking in St. Clair Shores, made from scratch for {C['years']} years. Pull up a chair.</p>
    <div class="hero-actions">
      <a class="btn btn-gold" href="tel:{C['phone_tel']}">{I['phone']} Call to Reserve</a>
      <a class="btn btn-ghost" href="menu.html">View the Menu</a>
      <a class="btn btn-dd" href="{C['doordash_url']}" target="_blank" rel="noopener">{I['doordash']} Order on DoorDash</a>
    </div>
  </div>
  <span class="scroll-cue" aria-hidden="true"></span>
</section>

<section>
  <div class="container split">
    {ph("Photo: family / kitchen / grill", "reveal")}
    <div class="reveal">
      <p class="eyebrow">A St. Clair Shores Staple</p>
      <h2>Three decades of the Lebanese table.</h2>
      <span class="rule"></span>
      <p class="lead">Charcoal-grilled kabobs, shawarma carved to order, hommous whipped daily and bread baked in house. The recipes haven't changed. Neither has the welcome.</p>
      <div class="stats">
        <div class="stat"><b>{C['years']}</b><span>Years in the Shores</span></div>
        <div class="stat"><b>100+</b><span>House Dishes</span></div>
        <div class="stat"><b>Fresh</b><span>Daily, from Scratch</span></div>
      </div>
    </div>
  </div>
</section>

<section class="bg-cream">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Signature Plates</p>
      <h2>What the Shores Orders</h2>
      <span class="rule"></span>
    </div>
    <div class="dishes">{dish_html}</div>
    <p class="center" style="margin-top:56px"><a class="btn btn-outline" href="menu.html">See the Full Menu</a></p>
  </div>
</section>

<section class="band">
  {ph("Photo: fresh juice bar")}
  <div class="band-copy" style="position:absolute; inset:0; margin:auto; display:grid; place-content:center">
    <p class="eyebrow light">The Juice Bar</p>
    <h2>Squeezed to order.</h2>
    <p>Carrot, beet, mango, guava and banana-honey smoothies, pressed fresh the moment you order.</p>
    <p style="margin:0"><a class="btn btn-ghost" href="menu.html#juice">Juice &amp; Drinks</a></p>
  </div>
</section>

<section class="bg-green">
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow light">However You Dine</p>
      <h2>Your Table Is Ready</h2>
      <span class="rule"></span>
    </div>
    <div class="ways reveal">
      <div class="way">{I['dine']}<h3>Dine In</h3><p>Our dining room is open. Bring the family, the whole family.</p><a class="link" href="tel:{C['phone_tel']}">Call to Reserve</a></div>
      <div class="way">{I['bag']}<h3>Takeout</h3><p>Call ahead and we'll have it hot and ready when you arrive.</p><a class="link" href="tel:{C['phone_tel']}">{C['phone_display']}</a></div>
      <div class="way">{I['car']}<h3>Delivery</h3><p>Shawarma, kabobs and more, brought right to your door.</p><a class="link" href="{C['doordash_url']}" target="_blank" rel="noopener">Order on DoorDash</a></div>
    </div>
  </div>
</section>

{visit_block()}
</main>
"""
    return (
        head(
            "Cedar Garden | Lebanese & Middle Eastern Restaurant in St. Clair Shores, MI",
            f"Now open for dine-in. Cedar Garden has served St. Clair Shores authentic Lebanese food for {C['years']} years: shawarma, lamb chops, kabobs, fattoush, hommous, falafel and fresh juice. Call, dine in or order on DoorDash.",
            "",
        )
        + header("home")
        + body
        + footer()
    )


def fmt_price(p):
    return p


def page_menu():
    nav = "".join(f'<li><a href="#{c["id"]}">{c["title"]}</a></li>' for c in MENU)
    cats = []
    ld_sections = []
    for c in MENU:
        groups_html = []
        ld_items = []
        for sub, items in c["groups"]:
            rows = []
            for name, price, desc, opts in items:
                price_html = f'<span class="item-price">{fmt_price(price)}</span>' if price else ""
                dots = '<span class="item-dots"></span>' if price else ""
                opts_html = ""
                if opts:
                    opts_html = '<p class="item-opts">' + " · ".join(f"{l} {p}" for l, p in opts) + "</p>"
                desc_html = f'<p class="item-desc">{escape(desc)}</p>' if desc else ""
                rows.append(
                    f'<div class="item"><div class="item-top"><h3 class="item-name">{escape(name)}</h3>{dots}{price_html}</div>{desc_html}{opts_html}</div>'
                )
                it = {"@type": "MenuItem", "name": name}
                if desc:
                    it["description"] = desc
                p = price or (opts[0][1] if opts else "")
                if p:
                    it["offers"] = {"@type": "Offer", "price": p, "priceCurrency": "USD"}
                ld_items.append(it)
            sub_html = f'<p class="menu-sub">{escape(sub)}</p>' if sub else ""
            groups_html.append(sub_html + f'<div class="menu-list">{"".join(rows)}</div>')
        note = f'<p class="note">{escape(c["note"])}</p>' if c.get("note") else ""
        cats.append(
            f'<section class="menu-cat" id="{c["id"]}"><div class="menu-cat-head reveal"><h2>{escape(c["title"])}</h2>{note}<span class="rule" style="margin:18px auto 0"></span></div>{"".join(groups_html)}</section>'
        )
        ld_sections.append({"@type": "MenuSection", "name": c["title"], "hasMenuItem": ld_items})

    menu_ld = {
        "@context": "https://schema.org",
        "@type": "Menu",
        "name": "Cedar Garden Menu",
        "url": C["site_url"] + "/menu.html",
        "inLanguage": "en",
        "hasMenuSection": ld_sections,
    }
    body = f"""<main>
<section class="page-hero">
  {ph("Photo: mezze spread")}
  <div class="inner">
    <p class="eyebrow light">Lebanese · Mediterranean · Juice Bar</p>
    <h1>The Menu</h1>
    <p>Shawarma, charbroiled kabobs, lamb chops, fresh salads and seafood. Made from scratch in St. Clair Shores.</p>
  </div>
</section>
<nav class="menu-nav" aria-label="Menu sections"><ul>{nav}</ul></nav>
<div class="menu-wrap"><div class="container">
{"".join(cats)}
</div></div>
<section class="bg-green menu-cta">
  <p class="eyebrow light">Hungry Yet?</p>
  <h2>Join us for dinner, or we'll bring it to you.</h2>
  <div class="hero-actions">
    <a class="btn btn-gold" href="tel:{C['phone_tel']}">{I['phone']} Call {C['phone_display']}</a>
    <a class="btn btn-dd" href="{C['doordash_url']}" target="_blank" rel="noopener">{I['doordash']} Order on DoorDash</a>
  </div>
  <p style="margin-top:28px; font-size:12px; color:rgba(248,245,238,.55)">Prices and availability subject to change.</p>
</section>
</main>
"""
    return (
        head(
            "Menu | Shawarma, Lamb Chops, Kabobs & Fattoush | Cedar Garden St. Clair Shores",
            "The full Cedar Garden menu: chicken & lamb shawarma, lamb chops, shish kabob, tawook, falafel, hommous, fattoush, Greek salad, seafood, kids meals, baklava and fresh-squeezed juice in St. Clair Shores, MI.",
            "menu.html",
            menu_ld,
        )
        + header("menu")
        + body
        + footer()
    )


FAQ = [
    ("Is Cedar Garden open for dine-in?",
     "Yes. Our St. Clair Shores dining room is open for dine-in. We also offer takeout and delivery through DoorDash."),
    ("What kind of food does Cedar Garden serve?",
     "Authentic Lebanese and Middle Eastern food: chicken and lamb shawarma, lamb chops, shish kabob, shish tawook, falafel, hommous, baba ghannooj, fattoush, tabbouli and Greek salads, plus seafood and a fresh-squeezed juice bar."),
    ("Do you have gyros?",
     "Our shawarma is the Lebanese cousin of the gyro: marinated lamb or chicken, roasted and sliced thin, served as a wrap, a plate or over salad."),
    ("Do you have vegetarian options?",
     "Plenty. Falafel, hommous, baba ghannooj, mjadra, stuffed grape leaves, vegetarian ghallaba and a vegetarian combo for two."),
    ("Do you cater or take large orders?",
     "Yes. Our Feast for Four feeds 6–8 people. Call the restaurant for larger parties and catering."),
    ("Where are you located?",
     f"{ADDRESS_LINE}, minutes from Grosse Pointe, Roseville, Eastpointe and Harper Woods."),
]


def page_visit():
    faq_html = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in FAQ)
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
        ],
    }
    body = f"""<main>
<section class="page-hero">
  {ph("Photo: restaurant exterior")}
  <div class="inner">
    <p class="eyebrow light">Since the Beginning</p>
    <h1>Our Story</h1>
    <p>A family table on Greater Mack, serving St. Clair Shores for {C['years']} years.</p>
  </div>
</section>

<section>
  <div class="container split">
    <div class="reveal">
      <p class="eyebrow">The Family</p>
      <h2>Rooted like the cedar.</h2>
      <span class="rule"></span>
      <p class="lead">Cedar Garden started with family recipes from Lebanon and a simple promise: cook everything fresh, and treat every guest like they're eating at home.</p>
      <p class="lead">More than thirty years later, our neighbors in the Shores still come back for the same lamb chops, the same garlic sauce and the same warm welcome.</p>
    </div>
    {ph("Photo: owners / family portrait", "reveal")}
  </div>
</section>

<section class="bg-cream">
  <div class="container">
    <div class="values reveal">
      <div class="value"><p class="num">i.</p><h3>Made Fresh</h3><p>Hommous, garlic sauce and tabbouli prepared daily. Bread baked in house.</p></div>
      <div class="value"><p class="num">ii.</p><h3>Off the Grill</h3><p>Kabobs, kafta, tawook and lamb chops charbroiled to order.</p></div>
      <div class="value"><p class="num">iii.</p><h3>For the Family</h3><p>Generous platters made for sharing, from a quick lunch to a feast for eight.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="gallery reveal">
      {ph("Photo: dining room")}
      {ph("Photo: grill")}
      {ph("Photo: mezze")}
      {ph("Photo: juice bar")}
      {ph("Photo: baklava")}
    </div>
  </div>
</section>

{visit_block()}

<section>
  <div class="container">
    <div class="section-head center reveal">
      <p class="eyebrow">Good to Know</p>
      <h2>Questions</h2>
      <span class="rule"></span>
    </div>
    <div class="faq reveal">{faq_html}</div>
  </div>
</section>
</main>
"""
    return (
        head(
            "Our Story & Visit | Family Lebanese Restaurant in St. Clair Shores | Cedar Garden",
            f"Family-owned for {C['years']} years on Greater Mack Ave in St. Clair Shores. Hours, directions and answers about dine-in, takeout, DoorDash delivery, vegetarian dishes and catering.",
            "visit.html",
            faq_ld,
        )
        + header("visit")
        + body
        + footer()
    )


def sitemap():
    urls = ["", "menu.html", "visit.html"]
    items = "".join(f"<url><loc>{C['site_url']}/{u}</loc></url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n'


if __name__ == "__main__":
    (OUT / "index.html").write_text(page_home())
    (OUT / "menu.html").write_text(page_menu())
    (OUT / "visit.html").write_text(page_visit())
    (OUT / "sitemap.xml").write_text(sitemap())
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {C['site_url']}/sitemap.xml\n")
    print("Built index.html, menu.html, visit.html, sitemap.xml, robots.txt")
