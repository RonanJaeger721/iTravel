#!/usr/bin/env python3
"""Builds the static iTravel site: python3 src/build.py  (writes HTML into the repo root)."""
from pathlib import Path
import json, hashlib
V = lambda f: hashlib.md5((Path(__file__).resolve().parent.parent / f).read_bytes()).hexdigest()[:8]

ROOT = Path(__file__).resolve().parent.parent
MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]
MONTH_OPTS = '<option value="">Flexible</option>' + "".join(f"<option>{m} 2027</option>" for m in MONTHS) + "<option>2028 or later</option>"
U = lambda i, w=1600: f"https://images.unsplash.com/photo-{i}?auto=format&fit=crop&w={w}&q=72"
WA_H = "263720030199"
WA_C = "263720030199"
SITE = "https://itravel.co.zw"

def wa(num, text):
    from urllib.parse import quote
    return f"https://wa.me/{num}?text={quote(text)}"

SVG = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "left": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>',
 "right": '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "plane": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 12V3h9l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20a6.5 6.5 0 0 0-4-6"/></svg>',
 "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2zM4 19V5"/></svg>',
 "cap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2 9 2 12 0v-5"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
 "cog": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/></svg>',
 "landmark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 21h18"/></svg>',
 "trophy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 4h10v5a5 5 0 0 1-10 0zM7 6H4a3 3 0 0 0 3 4M17 6h3a3 3 0 0 1-3 4M12 14v4M8 21h8"/></svg>',
}

NAV = [("/", "Home"), ("/holidays/", "iTravel Holidays"), ("/club/", "iTravel Club"), ("/education/", "iTravel Education"), ("/corporate/", "iTravel Corporate"), ("/about/", "About"), ("/contact/", "Contact")]

def head(title, desc, path, og_img):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{og_img}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#03162d">
<link rel="icon" href="/assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css?v={V('assets/css/site.css')}">
</head>"""

def header(path, light=False):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a class="m" href="{h}">{t}<small>{"0" + str(i+1)}</small></a>' for i, (h, t) in enumerate(NAV))
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr{' light' if light else ''}">
  <div class="bar">
    <a class="brand" href="/" aria-label="iTravel Holidays home"><img class="lt" src="/assets/img/logo-mark-light.webp" alt="iTravel Holidays" width="560" height="301"><img class="dk" src="/assets/img/logo-mark.webp" alt="" width="560" height="301"></a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <div class="cta">
      <a class="btn hide-m" href="{wa(WA_H, "Hi iTravel! I'd like help planning a trip.")}" target="_blank" rel="noopener">{SVG['wa']}Plan my trip</a>
      <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span></button>
    </div>
  </div>
</header>
<div class="mnav" id="mnav" aria-hidden="true">{mlinks}
  <div class="btns"><a class="btn wa" href="{wa(WA_H, "Hi iTravel! I'd like help planning a trip.")}" target="_blank" rel="noopener">{SVG['wa']}WhatsApp us</a><a class="btn ghost" href="tel:+263772547877">Call +263 77 254 7877</a></div>
</div>
"""

def footer(extra_js=""):
    return f"""
<footer class="ftr">
  <div class="wrap">
    <div class="top">
      <div class="lg"><img src="/assets/img/logo-light.webp" alt="iTravel Holidays" width="560" height="413" loading="lazy">
        <p>Holiday packages, luxury small-group journeys and educational tours from Harare to the world. Catch flights. Collect moments.</p>
        <div class="soc"><a href="https://www.facebook.com/share/1HFRSdkbss/" target="_blank" rel="noopener" aria-label="iTravel Holidays on Facebook">{SVG['fb']}</a><a href="{wa(WA_H, 'Hi iTravel!')}" target="_blank" rel="noopener" aria-label="WhatsApp">{SVG['wa']}</a></div>
      </div>
      <div><h4>Explore</h4><ul><li><a href="/holidays/">Holiday packages</a></li><li><a href="/holidays/#layby">Pay in Installments</a></li><li><a href="/corporate/">Corporate Retreats</a></li><li><a href="/club/">iTravel Club</a></li><li><a href="/education/">iTravel Education</a></li><li><a href="/about/">About us</a></li><li><a href="/contact/">Contact</a></li></ul></div>
      <div><h4>Popular</h4><ul><li><a href="/holidays/?dest=dubai#packages">Dubai</a></li><li><a href="/holidays/?dest=zanzibar#packages">Zanzibar</a></li><li><a href="/holidays/?dest=thailand#packages">Thailand</a></li><li><a href="/holidays/?dest=capetown#packages">Cape Town</a></li><li><a href="/holidays/?dest=doha-maldives#packages">Doha &amp; Maldives</a></li></ul></div>
      <div><h4>Talk to us</h4><ul>
        <li>Harare, Zimbabwe</li>
        <li><a href="{wa(WA_H, 'Hi iTravel!')}" target="_blank" rel="noopener">WhatsApp: 0720 030 199</a></li>
        <li><a href="tel:+263772547877">Calls: +263 77 254 7877</a></li>
        <li><a href="mailto:info@itravel.co.zw">info@itravel.co.zw</a></li></ul></div>
    </div>
    <div class="bot"><span>© <span data-year>2026</span> iTravel Holidays. iTravel Club is a subsidiary of iTravel Holidays. All rights reserved.</span>
      <a class="credit" href="https://www.jaegermedia.co.zw/" target="_blank" rel="noopener" title="Visit Jaeger Media">Designed &amp; Developed by Jaeger Media &amp; Technologies (Pvt) Ltd ↗</a></div>
  </div>
</footer>
<a class="fab" href="{wa(WA_H, "Hi iTravel! I'd like help planning a trip.")}" target="_blank" rel="noopener" aria-label="Chat with iTravel on WhatsApp">{SVG['wa']}</a>
<script src="/assets/js/data.js?v={V('assets/js/data.js')}"></script>
<script src="/assets/js/site.js?v={V('assets/js/site.js')}"></script>
<script src="/assets/js/chat.js?v={V('assets/js/chat.js')}"></script>{extra_js}
</body>
</html>"""

ENQ = f"""
<dialog class="dlg" id="enq" aria-labelledby="enq-t">
  <div class="dh"><img src="" alt=""><div><small></small><h3 id="enq-t"></h3></div><button class="x" type="button" aria-label="Close">×</button></div>
  <form class="form" novalidate>
    <div class="fl"><label for="e-name">Your name</label><input id="e-name" name="name" required autocomplete="name" data-msg="Please tell us your name."><div class="err"></div></div>
    <div class="row">
      <div class="fl"><label for="e-pax">Travellers</label><select id="e-pax" name="pax" required><option>1 adult</option><option selected>2 adults</option><option>Family (2 adults + kids)</option><option>Group of 4–6</option><option>Group of 7+</option></select></div>
      <div class="fl"><label for="e-month">Preferred month</label><select id="e-month" name="month">{MONTH_OPTS}</select></div>
    </div>
    <div class="fl"><label for="e-note">Anything else? <span class="hint">(optional)</span></label><textarea id="e-note" name="note" placeholder="e.g. honeymoon, room type, budget, dates"></textarea></div>
    <div class="acts"><button class="btn wa" type="submit">{SVG['wa']}Continue on WhatsApp</button><span class="hint">Opens WhatsApp with your details filled in. Nothing is booked until our team confirms.</span></div>
  </form>
</dialog>"""

LB = '<dialog class="lb" id="lb" aria-label="Image viewer"><button class="x" type="button" aria-label="Close">×</button><img src="" alt=""></dialog>'

def page_hero(eyebrow, h1, lead, img, crumb, alt=""):
    return f"""<section class="phero"><img src="{img}" alt="{alt}" fetchpriority="high">
  <div class="wrap"><div class="crumbs"><a href="/">Home</a><span>/</span><span>{crumb}</span></div>
  <h1 class="rv">{h1}</h1><p class="lead rv d1">{lead}</p><span class="eyebrow w rv d2" style="margin-top:14px">{eyebrow}</span></div></section>"""

# ---------------- HOME ----------------
STYLES = ["Beach & island", "City break", "Family", "Couples", "Culture"]
style_opts = "".join(f"<option>{s}</option>" for s in STYLES)
home = head("iTravel Holidays | Catch flights. Collect moments.",
            "Holiday packages from Harare with flights, visas and breakfast included: Dubai, Zanzibar, Thailand, Mauritius and more. Plus iTravel Club luxury small-group journeys and Global Education Tours for schools.",
            "/", U("1573843981267-be1999ff37cd", 1200)) + header("/") + f"""
<main id="main">
<section class="hero">
  <div class="bg"><img src="{U('1573843981267-be1999ff37cd', 2000)}" srcset="{U('1573843981267-be1999ff37cd', 900)} 900w, {U('1573843981267-be1999ff37cd', 1400)} 1400w, {U('1573843981267-be1999ff37cd', 2200)} 2200w" sizes="100vw" alt="Overwater villas in the Maldives at sunrise" fetchpriority="high"></div>
  <svg class="flight" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <defs><linearGradient id="trail" x1="0" x2="1"><stop offset="0" stop-color="#6ac414" stop-opacity="0"/><stop offset=".35" stop-color="#6ac414"/><stop offset="1" stop-color="#f95701"/></linearGradient></defs>
    <path id="fp" class="trail" d="M-60 470 C 240 200, 760 100, 1250 210"/>
    <g id="plane" opacity="0"><path transform="rotate(90) scale(1.9) translate(-11.5 -12)" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></g>
  </svg>
  <div class="inner">
    <div>
      <h1 class="rv d1">Catch flights. <span class="sc">Collect moments.</span></h1>
      <p class="sub rv d2">Discover a world of extraordinary possibilities with iTravel Holidays. From bespoke luxury holiday packages to exclusive small-group journeys by iTravel Club, transformative global educational tours and thoughtfully curated corporate retreats, we bring the world closer through exceptional travel experiences designed to inspire, connect and create lasting memories.</p>
      <div class="acts rv d3"><a class="btn" href="/holidays/">Browse packages {SVG['arrow']}</a><a class="btn glass" href="/club/">Join the iTravel Club</a></div>
    </div>
    <form class="pass rv d2" id="finder" aria-label="Find a holiday">
      <div class="top"><span>Boarding pass</span><span>iTravel · {SVG['plane'].replace('<svg', '<svg width="14" height="14" style="vertical-align:-2px"')}</span></div>
      <div class="route"><div class="code">HRE<small>Harare</small></div><div class="line">{SVG['plane']}</div><div class="code" style="text-align:right"><span id="f-code">ANY</span><small id="f-city">Anywhere</small></div></div>
      <div class="perf"></div>
      <div class="fld"><label for="f-dest">Where to?</label><select id="f-dest"><option value="">Anywhere, show me everything</option></select></div>
      <div class="grid2" style="margin-top:12px">
        <div class="fld"><label for="f-style">Travel style</label><select id="f-style"><option value="">Any style</option>{style_opts}</select></div>
        <div class="fld"><label for="f-when">When</label><select id="f-when" aria-describedby="f-note">{MONTH_OPTS}</select></div>
      </div>
      <div class="go"><button class="btn" type="submit">Find my trip {SVG['arrow']}</button><button class="btn wa" type="button" id="f-wa" aria-label="Ask about this trip on WhatsApp">{SVG['wa']}</button></div>
      <p class="note" id="f-note">Every package includes flights, visa and breakfast. Prices are per person.</p>
    </form>
  </div>
</section>

<div class="ribbon" aria-hidden="true"><div class="track">{"".join(f"<span>{d}</span>" for d in ["Dubai","Zanzibar","Phuket & Bangkok","Bali","Mauritius","Cape Town","Seychelles","Japan","Egypt","Singapore","Doha","Sri Lanka","Vietnam","Maldives","Hong Kong & Macau","Kuala Lumpur"]*2)}</div></div>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">What we do</span><h2 class="rv d1">Four ways to <span class="sc">see the world.</span></h2></div>
      <p class="lead rv d2" style="max-width:40ch">For individuals, families, groups, schools, universities and organisations, we bring the details together so you can focus on the experience.</p></div>
    <div class="ways">
      <a class="way on rv" href="/holidays/"><img loading="lazy" src="{U('1573843981267-be1999ff37cd', 1200)}" alt="Overwater villas in the Maldives"><span class="n">01</span><span class="tag">16 destinations · pay in installments</span><h3>Luxury Holidays</h3><div class="more"><p>Exceptional holiday packages, luxury escapes, beach breaks, safaris and bespoke getaways across the world.</p></div><span class="btn">See packages {SVG['arrow']}</span></a>
      <a class="way rv d1" href="/club/"><img loading="lazy" src="{U('1729490322330-fcf63a03df7e', 1200)}" alt="Friends on a yacht at sea"><span class="n">02</span><span class="tag">2027 Journey Collection</span><h3>iTravel Club</h3><div class="more"><p>Exclusive small-group journeys for curious travellers seeking extraordinary destinations, meaningful connections and experiences beyond the ordinary.</p></div><span class="btn">See packages {SVG['arrow']}</span></a>
      <a class="way rv d2" href="/education/"><img loading="lazy" src="{U('1552832230-c0197dd311b5', 1200)}" alt="The Colosseum in Rome"><span class="n">03</span><span class="tag">Schools · universities · institutions</span><h3>Global Educational Tours</h3><div class="more"><p>Transformative international learning experiences, cultural exchanges and educational adventures for schools and institutions worldwide.</p></div><span class="btn">See packages {SVG['arrow']}</span></a>
      <a class="way rv d3" href="/corporate/"><img loading="lazy" src="{U('1550096141-7263640aa48c', 1200)}" alt="A team gathered on a lawn at a coastal resort"><span class="n">04</span><span class="tag">Teams · executives · incentives</span><h3>Corporate Retreats</h3><div class="more"><p>Curated corporate escapes, executive retreats, incentive travel and team experiences designed to inspire, connect and recharge.</p></div><span class="btn">See packages {SVG['arrow']}</span></a>
    </div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Popular packages</span><h2 class="rv d1">Flights, visa &amp; breakfast, <span class="sc">sorted.</span></h2></div>
      <div class="rail-ctl rv d2"><button data-rail="prev" aria-label="Previous packages">{SVG['left']}</button><button data-rail="next" aria-label="Next packages">{SVG['right']}</button></div></div>
    <div class="rail" id="rail" aria-label="Featured holiday packages"></div>
    <p style="margin-top:28px;display:flex;gap:28px;flex-wrap:wrap" class="rv"><a class="link" href="/holidays/#layby">Pay in installments: book now, pay over time</a><a class="link" href="/corporate/">Corporate Retreats</a><a class="link" href="/holidays/">See all 16 packages {SVG['arrow'].replace('<svg','<svg width="16" height="16"')}</a></p>
  </div>
</section>

<section class="sec navy">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">iTravel Club · 2027 Journey Collection</span><h2 class="rv d1">Six journeys. <span class="sc">Small groups.</span> Lasting connections.</h2>
      <p class="lead rv d2">Luxury small-group travel with like-minded people. Explore, connect, experience, belong.</p></div>
      <a class="btn rv d2" href="{wa(WA_C, "Hi iTravel Club! I'd like to join and hear about the 2027 Journey Collection.")}" target="_blank" rel="noopener">{SVG['wa']}Join the Club</a></div>
    <div class="jr" id="journey"><div class="stage" aria-hidden="true"></div><ol></ol></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Why travel with us</span><h2 class="rv d1">We don't do <span class="sc">ordinary.</span></h2></div></div>
    <div class="why">
      <div class="rv"><div class="ic">{SVG['shield']}</div><h3>Safety first</h3><p>Every package meets high safety standards, with vetted partners and hotels.</p></div>
      <div class="rv d1"><div class="ic">{SVG['clock']}</div><h3>24/7 support</h3><p>Our team is a message away before you fly and while you're away.</p></div>
      <div class="rv d2"><div class="ic">{SVG['tag']}</div><h3>Best price guarantee</h3><p>Competitive prices without cutting corners on the experience.</p></div>
      <div class="rv d3"><div class="ic">{SVG['heart']}</div><h3>Passion for travel</h3><p>Travel lovers who handpick every destination and experience.</p></div>
    </div>
    <div class="stats">
      <div class="rv"><b>500+</b><span>Happy travellers</span></div>
      <div class="rv d1"><b>16</b><span>Packaged destinations</span></div>
      <div class="rv d2"><b>10+</b><span>Years of experience</span></div>
      <div class="rv d3"><b>5★</b><span>Average traveller rating</span></div>
    </div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap quote">
    <div class="mk rv" aria-hidden="true">“</div>
    <div><blockquote class="rv d1">Booking through iTravel was incredibly easy and made our trip stress-free. The team was extremely helpful with tips and guidance before we left.</blockquote>
      <cite class="rv d2"><span class="stars" aria-label="5 out of 5">★★★★★</span> Shwan Pull <span>· Dubai, UAE</span></cite></div>
  </div>
</section>

<section class="sec" style="padding-top:clamp(60px,8vw,110px)">
  <div class="wrap">
    <div class="band rv"><img loading="lazy" src="{U('1565444007614-6b38c78224df', 1800)}" alt="">
      <span class="eyebrow w">Ready when you are</span>
      <h2 style="margin-top:16px">Tell us where. <span class="sc" style="color:#ffb27a">We'll handle the rest.</span></h2>
      <p>Send us a message with your dream destination, dates and budget. Our consultants will come back with a tailored quote.</p>
      <div class="acts"><a class="btn wa" href="{wa(WA_H, "Hi iTravel! I'd like a quote for a holiday.")}" target="_blank" rel="noopener">{SVG['wa']}Chat on WhatsApp</a><a class="btn glass" href="/contact/">Other ways to reach us</a></div>
    </div>
  </div>
</section>
</main>
""" + ENQ + footer()

# ---------------- HOLIDAYS ----------------
holidays = head("Holiday Packages | iTravel Holidays",
                "16 holiday packages from Harare with flights, visa and breakfast included, payable in easy installments. Dubai, Zanzibar, Thailand, Bali, Mauritius, Cape Town, Japan, Egypt and more - prices per person.",
                "/holidays/", U("1512453979798-5ea266f8880c", 1200)) + header("/holidays/") + page_hero(
    "Flights · Visa · Breakfast included", 'Holiday <span class="sc" style="color:#ffb27a">packages</span>',
    "Discover a world of extraordinary escapes, thoughtfully curated for unforgettable experiences. From tropical island retreats and vibrant city breaks to luxury beach holidays and cultural adventures, explore our handpicked holiday collections designed to make travelling effortless. Enjoy carefully planned packages, with flexible payment options to make your next journey a reality.",
    U("1589394815804-964ed0be2eb5", 2000), "Holidays", "Longtail boat in turquoise water, Phi Phi, Thailand") + f"""
<main id="main">
<section class="sec" id="packages" style="padding-top:40px">
  <div class="wrap">
    <div class="filters" role="search">
      <div class="chips" role="group" aria-label="Region">{"".join(f'<button class="chip" data-region="{r}" aria-pressed="{str(r=="All").lower()}">{r}</button>' for r in ["All","Africa","Middle East","Asia","Indian Ocean"])}</div>
      <label class="sr" for="p-style">Travel style</label><select id="p-style"><option value="">Any style</option>{style_opts}</select>
      <label class="sr" for="p-sort">Sort</label><select id="p-sort"><option value="featured">Featured</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option></select>
      <label class="sr" for="p-q">Search destinations</label><input id="p-q" type="search" placeholder="Search a destination…">
      <span class="count" id="p-count" aria-live="polite"></span>
    </div>
    <div class="pgrid" id="pgrid"></div>
    <p class="fine">Prices are per person sharing, from iTravel's current package list, and include return flights, visa and daily breakfast unless stated. Final pricing depends on travel dates and availability and is confirmed by our consultants before booking.</p>
  </div>
</section>
<section class="sec navy" id="layby">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Pay in Installments</span><h2 class="rv d1">Book it now. <span class="sc">Pay in easy installments.</span></h2>
      <p class="lead rv d2">Every holiday package can be paid off in installments before you travel, so your dream trip fits your budget instead of waiting for it.</p></div>
      <a class="btn rv d2" href="{wa(WA_H, "Hi iTravel! I'd like to book a holiday and pay in installments. Please send me the options.")}" target="_blank" rel="noopener">{SVG['wa']}Pay in installments</a></div>
    <div class="steps">
      <div class="rv"><b>Choose your trip</b><span>Pick any package, or ask us to tailor one.</span></div>
      <div class="rv d1"><b>Secure your spot</b><span>Confirm your booking with the first payment.</span></div>
      <div class="rv d2"><b>Pay as you go</b><span>Spread the balance in easy installments.</span></div>
      <div class="rv d3"><b>Pack your bags</b><span>Settle in full before departure and fly.</span></div>
      <div class="rv d4"><b>Collect moments</b><span>Travel stress-free with nothing left to pay.</span></div>
    </div>
    <p class="rv" style="margin-top:22px;color:rgba(255,255,255,.7);font-size:.9rem">Installment amounts and dates are agreed with our consultants when you book.</p>
  </div>
</section>

<section class="sec sand">
  <div class="wrap split">
    <div><span class="eyebrow rv">Tailor-made</span><h2 class="rv d1" style="margin-top:14px">Don't see your <span class="sc">dream trip?</span></h2>
      <p class="lead rv d2" style="margin-top:16px">Honeymoons, family reunions, group trips and church travel. Tell us the idea and we'll build the itinerary, flights and stays around it.</p>
      <ul class="ticks rv d3"><li>Flights from Harare with the best connections</li><li>Visa guidance and paperwork support</li><li>Hotels, transfers and tours in one quote</li></ul>
      <a class="btn wa rv d3" href="{wa(WA_H, "Hi iTravel! I'd like a tailor-made trip quote.")}" target="_blank" rel="noopener">{SVG['wa']}Request a custom quote</a></div>
    <div class="media rv d1"><img loading="lazy" src="{U('1553829176-61484f865ac3', 1200)}" alt="Granite boulders and turquoise water in the Seychelles"><div class="float">Seychelles · 5 nights · from US$2,700 pp</div></div>
  </div>
</section>
</main>""" + ENQ + footer()

# ---------------- CLUB ----------------
club = head("iTravel Club | Luxury small-group journeys | We don't do ordinary",
            "iTravel Club is a curated travel lifestyle community for luxury small-group journeys. Explore the 2027 Journey Collection: Dubai, Thailand, Zanzibar, Bali, a Mediterranean cruise and Japan.",
            "/club/", U("1613395877344-13d4a8e0d49e", 1200)) + header("/club/") + page_hero(
    "A subsidiary of iTravel Holidays", 'More than just a <span class="sc" style="color:#ffb27a">holiday.</span>',
    "iTravel Club is a curated travel lifestyle community that brings together like-minded people for luxury small-group journeys and unforgettable experiences.",
    U("1613395877344-13d4a8e0d49e", 2000), "iTravel Club", "Santorini at golden hour") + f"""
<main id="main">
<nav class="subnav" aria-label="iTravel Club"><div class="wrap"><a href="#personas"><b>The Traveller Personas</b><span>Discover your travel personality and shop the T-shirt collection.</span></a><a href="#shop"><b>The Club Shop</b><span>Shop travel accessories, lifestyle merchandise and Club essentials.</span></a><a href="#join"><b>Join the Club</b><span>Discover our journeys, experiences and exclusive Club offerings.</span></a></div></nav>
<section class="sec navy">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Our travel philosophy</span><h2 class="rv d1">Different destinations. <span class="sc">Same vibe.</span></h2></div>
      <p class="lead rv d2" style="max-width:42ch">Small groups, big connections. Curated journeys, extraordinary destinations, and a community that belongs.</p></div>
    <div class="pillars">
      <div class="pillar rv"><span class="no">01</span><b>Explore</b><span>New places, new perspectives.</span></div>
      <div class="pillar rv d1"><span class="no">02</span><b>Connect</b><span>Amazing people, meaningful conversations.</span></div>
      <div class="pillar rv d2"><span class="no">03</span><b>Experience</b><span>Unique moments that become lasting memories.</span></div>
      <div class="pillar rv d3"><span class="no">04</span><b>Belong</b><span>A community of like-minded travellers.</span></div>
      <div class="pillar rv d4"><span class="no">05</span><b>Travel better</b><span>Handpicked destinations, premium stays and curated itineraries.</span></div>
    </div>
    <p class="rv" style="margin-top:34px;font-family:var(--f-d);font-style:italic;font-size:clamp(1.4rem,2.4vw,2rem);color:#fff">Travel changes you. <span style="color:#ffb27a">New places, bolder stories, a brighter you.</span></p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Luxury small-group journeys</span><h2 class="rv d1">The 2027 <span class="sc">Journey Collection</span></h2>
      <p class="lead rv d2">Incredible destinations. Curated dates. Luxury experiences. Reserve your interest and we'll send the full itinerary and pricing.</p></div></div>
    <div class="jgrid" id="jgrid"></div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap split">
    <div class="media rv"><img loading="lazy" src="{U('1729490322330-fcf63a03df7e', 1200)}" alt="Friends on a luxury yacht at sea"><div class="float">Small groups · Handpicked stays · Gourmet dining</div></div>
    <div><span class="eyebrow rv">What makes it special</span><h2 class="rv d1" style="margin-top:14px">Real experiences. <span class="sc">Real people.</span></h2>
      <ul class="ticks rv d2">
        <li><span><b>Handpicked destinations</b>: iconic places, incredible stays</span></li>
        <li><span><b>Small groups</b>: travel with like-minded people</span></li>
        <li><span><b>Unique experiences</b>: culture, adventure, wellness and more</span></li>
        <li><span><b>Seamless travel</b>: flights, accommodation and curated itineraries</span></li>
        <li><span><b>Memories for a lifetime</b>: more than a trip, it's a lifestyle</span></li>
      </ul>
      <p class="rv d3" style="font-family:var(--f-d);font-style:italic;font-size:1.3rem">It's the people that make the journey special.</p></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Who is iTravel Club for?</span><h2 class="rv d1">If you crave more, <span class="sc">you belong here.</span></h2></div><p class="lead rv d2" style="max-width:34ch">Different personalities. Same vibe.</p></div>
    <div class="who">
      <div class="rv"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg></i>The Explorers<small>Always curious. Always exploring.</small></div><div class="rv d1"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M6 3v8a2 2 0 0 0 2 2v8M10 3v8M8 3v6M16 21V3c2.5 1 4 3.5 4 7h-4"/></svg></i>The Foodies<small>Good food. Bigger trips. Happier us.</small></div><div class="rv d2"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M2 20l7-12 4 6 3-4 6 10z"/></svg></i>The Adventurers<small>New places. Bigger stories.</small></div>
      <div class="rv"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 6h18M5 10h14M7 6v15M17 6v15M4 3l8 1 8-1"/></svg></i>The Culture Lovers<small>Different places. Richer perspectives.</small></div><div class="rv d1"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 9c-1 4-1 8 0 12M12 9C9 5 5 5 3 7M12 9c3-4 7-4 9-2M12 9c-2-3-2-6 0-7M12 9c3 0 5 2 5 4M3 21h18"/></svg></i>The Beach Seekers<small>Turquoise waters. Salty air. Happier days.</small></div><div class="rv d2"><i><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 21V9h6v12M9 21V4h7v17M16 21v-9h5v9M2 21h20M12 8h1M12 12h1M12 16h1"/></svg></i>The City Chasers<small>Iconic cities. Unforgettable moments.</small></div>
    </div>
  </div>
</section>

<section class="sec sand" id="personas">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">The Traveller Personas</span><h2 class="rv d1">Different Personalities. <span class="sc">Shared Passports.</span></h2>
      <p class="lead rv d2">Not every traveller travels the same way. Some chase adventure, others chase sunsets, good food, beautiful destinations and unforgettable experiences. Meet the iTravel Club Traveller Personas, a collection of travel-inspired T-shirts celebrating the different personalities that make every journey unique.</p>
      <p class="rv d2" style="margin-top:10px;font-weight:700;color:var(--navy)">Whatever your travel personality, there's a shirt with your name on it.</p></div>
      <div class="rail-ctl rv d2"><button type="button" data-srail="-1" aria-label="Previous personas">{SVG['left']}</button><button type="button" data-srail="1" aria-label="Next personas">{SVG['right']}</button></div></div>
    <div class="shirts" id="shirts"></div>
    <div class="rv" style="margin-top:26px"><a class="btn navy" href="{wa(WA_C, "Hi iTravel Club! I'd like to shop the Traveller Personas T-shirts. Please share sizes, prices and availability.")}" target="_blank" rel="noopener">{SVG['wa']}Shop the Personas</a></div>
  </div>
</section>
<section class="sec" id="shop">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">The Club Shop</span><h2 class="rv d1">Travel Essentials. <span class="sc">Club Style.</span></h2>
      <p class="lead rv d2">Every great journey deserves the right essentials. Welcome to The Club Shop, your destination for thoughtfully selected travel accessories, lifestyle essentials and exclusive iTravel Club merchandise. From passport holders and luggage tags to travel organisers and everyday travel companions, we've got the little things that make travelling more organised, stylish and enjoyable.</p>
      <p class="rv d2" style="margin-top:10px;font-weight:700;color:var(--navy)">Pack well. Travel beautifully. Represent the Club.</p></div></div>
    <div class="scoll">
      <div class="rv"><b>The Travel Edit</b><span>Passport holders, luggage tags, organisers and packing cubes</span></div>
      <div class="rv d1"><b>The Club Collection</b><span>T-shirts, caps, tote bags and branded merchandise</span></div>
      <div class="rv d2"><b>The Journey Essentials</b><span>Travel bottles, pouches, journals and travel accessories</span></div>
    </div>
    <div class="prods"><div class="prod rv d0"><span class="no">01</span><small>The Travel Edit</small><b>Passport Holders</b><span>Keep your travel documents together in style.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Passport Holders. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d1"><span class="no">02</span><small>The Travel Edit</small><b>Luggage Tags</b><span>Give your luggage a signature identity.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Luggage Tags. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d2"><span class="no">03</span><small>The Travel Edit</small><b>Travel Organisers</b><span>Keep your travel essentials neatly organised.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Travel Organisers. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d0"><span class="no">04</span><small>The Travel Edit</small><b>Packing Cubes</b><span>Pack smarter and make more room for adventure.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Packing Cubes. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d1"><span class="no">05</span><small>The Club Collection</small><b>Club Caps</b><span>Wear your travel personality everywhere.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Club Caps. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d2"><span class="no">06</span><small>The Club Collection</small><b>Travel Tote Bags</b><span>Your everyday companion, wherever you go.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Travel Tote Bags. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d0"><span class="no">07</span><small>The Travel Edit</small><b>Luggage Straps</b><span>A little extra security with a Club touch.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Luggage Straps. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d1"><span class="no">08</span><small>The Journey Essentials</small><b>Travel Pouches</b><span>For all the little things you need on the go.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Travel Pouches. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d2"><span class="no">09</span><small>The Journey Essentials</small><b>Travel Bottles &amp; Mugs</b><span>Take your favourite travel companion everywhere.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Travel Bottles & Mugs. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div><div class="prod rv d0"><span class="no">10</span><small>The Journey Essentials</small><b>Travel Journals</b><span>Document the places, people and moments.</span><a class="link" href="{wa(WA_C, "Hi iTravel Club! I'd like to order from The Club Shop: Travel Journals. Please share prices and availability.")}" target="_blank" rel="noopener">Order on WhatsApp</a></div></div>
    <div class="gift rv">
      <div><span class="eyebrow w">Gifting</span><h3>The Frequent Traveller Box</h3><p>A passport holder, luggage tag, travel pouch, journal and Club T-shirt in one box. A lovely gift for the traveller in your life.</p></div>
      <a class="btn" href="{wa(WA_C, "Hi iTravel Club! I'd like to order The Frequent Traveller Box. Please share the price and availability.")}" target="_blank" rel="noopener">{SVG['wa']}Explore the Club Shop</a>
    </div>
    <p class="rv" style="margin-top:30px;font-family:var(--f-d);font-style:italic;font-size:clamp(1.3rem,2.2vw,1.8rem);color:var(--navy);text-align:center">We don't just take you places. <span style="color:var(--orange)">We celebrate the kind of traveller you are.</span></p>
    <p class="fine" style="text-align:center">Open to everyone, not just iTravel travellers. Orders, prices and availability are confirmed on WhatsApp.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Be part of the journey</span><h2 class="rv d1">Membership <span class="sc">perks</span></h2></div></div>
    <div class="benefits">
      <div class="rv"><b>Join the club</b><span>Be part of our travel community</span></div>
      <div class="rv d1"><b>Get early access</b><span>To new journeys and exclusive deals</span></div>
      <div class="rv d2"><b>Travel updates</b><span>Be the first to know</span></div>
      <div class="rv d3"><b>Exclusive merchandise</b><span>T-shirts and travel accessories</span></div>
      <div class="rv d4"><b>Make it a lifestyle</b><span>Travel. Connect. Belong.</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">From the Club</span><h2 class="rv d1">Real experiences. <span class="sc">Real people.</span></h2>
      <p class="lead rv d2">Different personalities, shared passports. Swipe through the Club story and tap any slide to view it full size.</p></div>
      <div class="rail-ctl rv d2"><button data-rail2="prev" aria-label="Previous slides">{SVG['left']}</button><button data-rail2="next" aria-label="Next slides">{SVG['right']}</button></div></div>
    <div class="slides" id="slides"><button data-lb="/assets/img/flyer_club_holiday.webp" aria-label="01 · More than just a holiday"><img loading="lazy" src="/assets/img/flyer_club_holiday.webp" alt="01 · More than just a holiday"><span>01 · More than just a holiday</span></button><button data-lb="/assets/img/flyer_whatis.webp" aria-label="02 · What is iTravel Club?"><img loading="lazy" src="/assets/img/flyer_whatis.webp" alt="02 · What is iTravel Club?"><span>02 · What is iTravel Club?</span></button><button data-lb="/assets/img/club03.webp" aria-label="03 · Our travel philosophy"><img loading="lazy" src="/assets/img/club03.webp" alt="03 · Our travel philosophy"><span>03 · Our travel philosophy</span></button><button data-lb="/assets/img/club05.webp" aria-label="05 · Meet the travel personalities"><img loading="lazy" src="/assets/img/club05.webp" alt="05 · Meet the travel personalities"><span>05 · Meet the travel personalities</span></button><button data-lb="/assets/img/club06.webp" aria-label="06 · Real experiences, real people"><img loading="lazy" src="/assets/img/club06.webp" alt="06 · Real experiences, real people"><span>06 · Real experiences, real people</span></button><button data-lb="/assets/img/club07.webp" aria-label="07 · What makes it special?"><img loading="lazy" src="/assets/img/club07.webp" alt="07 · What makes it special?"><span>07 · What makes it special?</span></button><button data-lb="/assets/img/club08.webp" aria-label="08 · Who is iTravel Club for?"><img loading="lazy" src="/assets/img/club08.webp" alt="08 · Who is iTravel Club for?"><span>08 · Who is iTravel Club for?</span></button><button data-lb="/assets/img/club09.webp" aria-label="09 · Be part of the journey"><img loading="lazy" src="/assets/img/club09.webp" alt="09 · Be part of the journey"><span>09 · Be part of the journey</span></button><button data-lb="/assets/img/flyer_community.webp" aria-label="10 · More than a destination"><img loading="lazy" src="/assets/img/flyer_community.webp" alt="10 · More than a destination"><span>10 · More than a destination</span></button></div>
  </div>
</section>

<section class="sec sand" id="join">
  <div class="wrap split">
    <div><span class="eyebrow rv">Join iTravel Club</span><h2 class="rv d1" style="margin-top:14px">Different personalities. <span class="sc">Shared passports.</span></h2>
      <p class="lead rv d2" style="margin-top:16px">Leave your details and the journey you're eyeing. We'll add you to the club list and share early access to new departures.</p>
      <div class="flyers rv d3" style="margin-top:30px;grid-template-columns:repeat(3,1fr)">
        <button data-lb="/assets/img/flyer_journey2027.webp" aria-label="2027 Journey Collection flyer"><img loading="lazy" src="/assets/img/flyer_journey2027.webp" alt="2027 Journey Collection flyer"></button>
        <button data-lb="/assets/img/flyer_club_holiday.webp" aria-label="More than just a holiday flyer"><img loading="lazy" src="/assets/img/flyer_club_holiday.webp" alt="More than just a holiday flyer"></button>
        <button data-lb="/assets/img/flyer_community.webp" aria-label="More than a destination, a community flyer"><img loading="lazy" src="/assets/img/flyer_community.webp" alt="More than a destination flyer"></button>
      </div></div>
    <form class="card form rv d1" data-wa-form="club" data-intro="Hi iTravel Club! I'd like to join." novalidate>
      <div class="row">
        <div class="fl"><label for="c-name">Full name</label><input id="c-name" name="name" data-label="Name" required autocomplete="name" data-msg="Please tell us your name."><div class="err"></div></div>
        <div class="fl"><label for="c-phone">WhatsApp number</label><input id="c-phone" name="phone" data-label="WhatsApp" type="tel" required autocomplete="tel" placeholder="+263 …" data-msg="Please add a valid number."><div class="err"></div></div>
      </div>
      <div class="fl"><label for="c-email">Email <span class="hint">(optional)</span></label><input id="c-email" name="email" data-label="Email" type="email" autocomplete="email"></div>
      <div class="row">
        <div class="fl"><label for="c-j">Journey of interest</label><select id="c-j" name="journey" data-label="Journey"><option>Not sure yet</option><option>Dubai · Feb 2027</option><option>Thailand · Apr 2027</option><option>Zanzibar · Aug 2027</option><option>Bali · Sep 2027</option><option>Europe Cruise · Oct–Nov 2027</option><option>Japan · Nov 2027</option></select></div>
        <div class="fl"><label for="c-p">Your travel persona</label><select id="c-p" name="personality" data-label="Persona"><option>Not sure yet</option><option>Sassy Jetsetter</option><option>Road Trip Rebel</option><option>Runner at Heart</option><option>The Foodie</option><option>Safari Soul</option><option>Island Lover</option><option>Last-Minute Legend</option><option>Adrenaline Junkie</option><option>History Hunter</option></select></div>
      </div>
      <div class="acts"><button class="btn wa" type="submit">{SVG['wa']}Send on WhatsApp</button><span class="hint">Opens WhatsApp to 0720 030 199 with your details filled in.</span></div>
      <p class="sent hint" hidden>WhatsApp opened in a new tab. Press send there to reach the iTravel Club team.</p>
    </form>
  </div>
</section>
</main>""" + LB + footer()

# ---------------- EDUCATION ----------------
education = head("iTravel Education | Global Educational Tours for Schools, Universities & Institutions",
                 "Learning beyond the classroom. Structured, safe international educational tours for schools, universities and institutions. Destinations include Singapore, France, Italy, Germany, Spain, China, Japan, Dubai, Denmark, the UK and Taiwan.",
                 "/education/", U("1552832230-c0197dd311b5", 1200)) + header("/education/") + page_hero(
    "iTravel Education · Global Educational Tours", 'Learning beyond <span class="sc" style="color:#ffb27a">the classroom.</span>',
    "We partner with schools, universities and institutions to design safe, structured and enriching international tours that combine academics, industry exposure, cultural learning and personal growth.",
    U("1539635278303-d4002c07eae3", 2000), "Education Tours", "Students exploring abroad together") + f"""
<main id="main">
<section class="sec">
  <div class="wrap split">
    <div><span class="eyebrow rv">Executive summary</span><h2 class="rv d1" style="margin-top:14px">Connecting learners <span class="sc">with the world.</span></h2>
      <p class="lead rv d2" style="margin-top:16px">iTravel Club, the travel lifestyle division of iTravel Holidays, runs Global Education Tours: an international educational travel programme where students experience international education, explore industries, visit universities, take part in cultural exchanges and discover global innovation.</p>
      <div class="vm rv d3">
        <div><b>Our vision</b><p>To become a trusted educational travel partner for schools, universities and institutions, connecting young learners to international opportunities through purposeful travel.</p></div>
        <div><b>Our mission</b><p>To expand educational opportunities beyond the classroom and develop confident, independent and globally aware young people.</p></div>
      </div></div>
    <div class="media rv d1"><img loading="lazy" src="{U('1560969184-10fe8719e047', 1200)}" alt="Brandenburg Gate, Berlin"><div class="float">Germany · Innovation, science &amp; industry</div></div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Global Learning Journeys</span><h2 class="rv d1">Beyond Classrooms. <span class="sc">Beyond Borders.</span></h2>
      <p class="lead rv d2">The world is your classroom. Each destination is a signature educational tour with its own learning theme, experiences and inclusions. Travel dates are planned around each school's calendar, and customised destinations are available based on your school's objectives and budget.</p></div></div>
    <div class="fmts rv"><div><b>Junior Discovery Tours</b><span>Ages 12 to 17. Designed around school subjects, practical learning and exposure.</span></div><div><b>Global Academic Tours</b><span>Ages 18+. Designed around universities, careers, business, technology and professional development.</span></div></div>
    <div class="cal" id="cal"></div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Signature collections</span><h2 class="rv d1">Tours grouped by <span class="sc">learning goal.</span></h2></div>
      <p class="lead rv d2" style="max-width:40ch">Every journey has a learning objective, an experiential component and a memorable cultural experience.</p></div>
    <div class="ecoll"><div class="rv d0"><b>Future Innovators</b><span>Japan, Singapore, Taiwan</span></div><div class="rv d1"><b>Global Business Leaders</b><span>Dubai, China, Singapore</span></div><div class="rv d2"><b>Young Engineers</b><span>Germany, Japan, Taiwan</span></div><div class="rv d0"><b>Art &amp; Heritage Explorers</b><span>Italy, France, Spain</span></div><div class="rv d1"><b>Green Future Explorers</b><span>Denmark, Singapore</span></div><div class="rv d2"><b>Global Scholars</b><span>United Kingdom, France, Germany</span></div></div>
    <div class="einc">
      <div class="rv"><h3>Standard inclusions</h3><ul class="ticks"><li>Return economy-class international flights</li><li>Hotel accommodation</li><li>Daily breakfast</li><li>Airport transfers</li><li>Scheduled educational excursions</li><li>Selected attraction and museum entrance fees</li><li>Group ground transportation</li><li>Professional tour coordination</li><li>Educational activity booklet</li><li>Travel insurance</li><li>Pre-departure orientation for students and parents</li><li>Emergency contact and group support arrangements</li></ul></div>
      <div class="rv d1"><h3>Available at additional cost</h3><ul class="dots"><li>Lunch and dinner packages</li><li>Visa application assistance and applicable visa fees</li><li>Additional excursions</li><li>Specialised academic workshops</li><li>Additional nights</li><li>Single-room accommodation</li><li>Extra baggage allowance where available</li></ul>
        <p class="fine" style="margin-top:18px">All visits to universities, companies, research centres and industrial facilities are subject to availability, institutional approval and age requirements. Flights, visa fees and other inclusions are confirmed in each final quotation.</p></div>
    </div>
    <div class="models" style="margin-top:34px">
      <div class="model rv"><span class="k">For schools</span><h3>School Partnership Programme</h3><p>Schools choose a destination and iTravel curates an annual educational tour for their students.</p></div>
      <div class="model hl rv d1"><span class="k">Holidays</span><h3>International Student Discovery Camps</h3><p>Holiday-based international learning experiences combining education, cultural immersion and recreation.</p></div>
      <div class="model rv d2"><span class="k">Older students</span><h3>University &amp; Career Exposure Tours</h3><p>Tailored journeys for older students exploring university options, career paths and international industries.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Our educational programmes</span><h2 class="rv d1">What learners <span class="sc">experience</span></h2></div></div>
    <div class="tiles four">
      <div class="tile rv"><div class="ic">{SVG['cap']}</div><div><b>University &amp; career exposure</b><span>International university visits, student engagement and career exploration.</span></div></div>
      <div class="tile rv d1"><div class="ic">{SVG['cog']}</div><div><b>STEM &amp; innovation tours</b><span>Robotics, technology, science and innovation centres.</span></div></div>
      <div class="tile rv d2"><div class="ic">{SVG['chart']}</div><div><b>Industry &amp; factory visits</b><span>Manufacturing, automotive, electronics and global industries.</span></div></div>
      <div class="tile rv d3"><div class="ic">{SVG['globe']}</div><div><b>Cultural exchange programmes</b><span>Interaction with international students, cultural immersion and language exposure.</span></div></div>
      <div class="tile rv"><div class="ic">{SVG['landmark']}</div><div><b>History &amp; heritage tours</b><span>World history, museums, architecture and civilisations.</span></div></div>
      <div class="tile rv d1"><div class="ic">{SVG['trophy']}</div><div><b>Sports &amp; youth exchange</b><span>International sporting experiences, training and teamwork.</span></div></div>
      <div class="tile rv d2"><div class="ic">{SVG['users']}</div><div><b>Leadership &amp; entrepreneurship</b><span>Business exposure, entrepreneurship workshops and leadership development.</span></div></div>
      <div class="tile rv d3"><div class="ic">{SVG['book']}</div><div><b>Language &amp; study programmes</b><span>Immersive learning and cultural experiences that build confidence and global competence.</span></div></div>
    </div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap gains">
    <div><span class="eyebrow rv">Why it matters</span><h2 class="rv d1" style="margin:14px 0 26px">Real learning <span class="sc">in the real world.</span></h2>
      <ol class="nums rv d2">
        <li><b>Broader perspectives</b><span>Builds global awareness and open-mindedness.</span></li>
        <li><b>Real-world learning</b><span>Connects classroom knowledge to real-life applications.</span></li>
        <li><b>Personal growth</b><span>Builds confidence, independence and leadership skills.</span></li>
        <li><b>Global networks</b><span>Creates lasting friendships and future opportunities worldwide.</span></li>
        <li><b>Future readiness</b><span>Inspires higher education, career goals and innovation.</span></li>
      </ol></div>
    <div class="card rv d1"><h3 style="margin-bottom:16px">What the school gains</h3>
      <ul class="ticks" style="margin:0"><li>International learning opportunities</li><li>A stronger extracurricular offering</li><li>Practical career &amp; industry exposure</li><li>Cultural awareness &amp; global citizenship</li><li>Student leadership &amp; independence</li><li>International networking opportunities</li><li>Memorable, life-changing experiences</li><li>A distinguished educational programme</li></ul></div>
  </div>
</section>

<section class="sec navy">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Implementation process</span><h2 class="rv d1">From first meeting <span class="sc">to take-off.</span></h2>
      <p class="lead rv d2">A simple, structured process from planning to travel.</p></div></div>
    <div class="steps eight">
      <div class="rv"><b>Introductory meeting</b><span>Discuss the programme with school leadership.</span></div>
      <div class="rv d1"><b>Identify objectives</b><span>Confirm student groups, interests and learning goals.</span></div>
      <div class="rv d2"><b>Select a destination</b><span>Choose the most suitable destination and travel period.</span></div>
      <div class="rv d3"><b>Develop the programme</b><span>Design the itinerary and educational activities.</span></div>
      <div class="rv"><b>Present to parents</b><span>Share the detailed proposal and quotation.</span></div>
      <div class="rv d1"><b>Confirm participation</b><span>Registrations, consent and bookings.</span></div>
      <div class="rv d2"><b>Prepare for departure</b><span>Pre-departure briefings and final travel checks.</span></div>
      <div class="rv d3"><b>The global learning experience</b><span>Students embark on their international journey.</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">How our school partnership works</span><h2 class="rv d1">Flexible models for <span class="sc">every school</span></h2></div></div>
    <div class="models">
      <div class="model rv"><span class="k">Model 1</span><h3>Dedicated school tours</h3><p>An exclusive educational tour designed for your school.</p></div>
      <div class="model hl rv d1"><span class="k">Model 2</span><h3>Collaborative school departures</h3><p>Join a shared tour with other participating schools, on dates agreed together.</p></div>
      <div class="model rv d2"><span class="k">Model 3</span><h3>Annual educational travel partnership</h3><p>A longer-term partnership with a planned programme of destinations and learning themes.</p></div>
    </div>
    <div class="role rv">
      <h3>Our role as your travel partner</h3>
      <ul>{"".join(f"<li>{x}</li>" for x in ["Programme development","International ground coordination","Flights &amp; accommodation","Educational visit arrangements","Itinerary development","Travel documentation guidance","Travel insurance","Booking administration","Pre-departure preparation","On-tour coordination"])}</ul>
    </div>
  </div>
</section>

<section class="sec sand">
  <div class="wrap split rev">
    <div><span class="eyebrow rv">Student safety &amp; welfare</span><h2 class="rv d1" style="margin-top:14px">Student welfare is <span class="sc">central to everything.</span></h2>
      <ul class="ticks rv d2"><li>Age-appropriate activities &amp; accommodation</li><li>Responsible supervision (teachers &amp; accompanying adults)</li><li>Travel insurance &amp; emergency procedures</li><li>Parent/guardian consent &amp; pre-departure briefings</li><li>Clear travel, behavioural &amp; safeguarding guidelines</li><li>Medical &amp; dietary information coordination</li><li>Vetted international partners, experienced tour leaders and 24/7 on-tour support</li></ul>
      <div class="fin rv d3"><b>Financial arrangements</b><p>We provide customised quotations based on your school's destination, number of students and adults, travel duration, accommodation and activities, and meals, insurance and applicable fees.</p><p>Where supplier conditions permit, structured installment payment arrangements may be offered to make planning easier for families.</p></div></div>
    <div class="media rv d1"><img loading="lazy" src="{U('1533929736458-ca588d08c8be', 1200)}" alt="Tower Bridge, London"><div class="float">United Kingdom · universities, academic exposure &amp; history</div></div>
  </div>
</section>


<section class="sec" id="partner">
  <div class="wrap split">
    <div><span class="eyebrow rv">Partner with iTravel Club</span><h2 class="rv d1" style="margin-top:14px">Let's take your <span class="sc">students further.</span></h2>
      <p class="lead rv d2" style="margin-top:16px">We'd welcome the opportunity to arrange an introductory meeting with your school leadership team to discuss potential destinations, student groups, educational objectives and suitable travel periods.</p>
      <p class="rv d2">The future belongs to young people who understand the world, appreciate different cultures and can confidently engage with global opportunities. Let us take education beyond the classroom and create experiences that inspire curiosity, ambition and lifelong learning.</p>
      <p class="rv d3" style="margin:26px 0 10px;font-weight:700;color:var(--navy)">The School Partnership Proposal, brochure &amp; flyers</p>
      <div class="flyers docs rv d3">
        <button data-lb="/assets/img/edu_proposal_a.webp" aria-label="School Partnership Proposal, pages 1 to 8"><img loading="lazy" src="/assets/img/edu_proposal_a.webp" alt="School Partnership Proposal pages"></button>
        <button data-lb="/assets/img/edu_proposal_b.webp" aria-label="School Partnership Proposal, pages 9 to 16"><img loading="lazy" src="/assets/img/edu_proposal_b.webp" alt="School Partnership Proposal pages"></button>
        <button data-lb="/assets/img/edu_brochure.webp" aria-label="Global Education Tours brochure"><img loading="lazy" src="/assets/img/edu_brochure.webp" alt="Global Education Tours brochure"></button>
        <button data-lb="/assets/img/flyer_edu_tours.webp" aria-label="Global Educational Tours flyer"><img loading="lazy" src="/assets/img/flyer_edu_tours.webp" alt="Global Educational Tours flyer"></button>
      </div></div>
    <form class="card form rv d1" data-wa-form="club" data-intro="Hi iTravel Club! We would like to discuss iTravel Education tours for our school or university." novalidate>
      <div class="fl"><label for="s-school">School, university or institution</label><input id="s-school" name="school" data-label="School" required data-msg="Please add your school's name."><div class="err"></div></div>
      <div class="row">
        <div class="fl"><label for="s-name">Contact person</label><input id="s-name" name="contact" data-label="Contact" required autocomplete="name" data-msg="Please add a contact name."><div class="err"></div></div>
        <div class="fl"><label for="s-role">Role</label><input id="s-role" name="role" data-label="Role" placeholder="e.g. Head, Deputy, Teacher"></div>
      </div>
      <div class="row">
        <div class="fl"><label for="s-phone">Phone / WhatsApp</label><input id="s-phone" name="phone" data-label="Phone" type="tel" required autocomplete="tel" data-msg="Please add a valid number."><div class="err"></div></div>
        <div class="fl"><label for="s-n">Estimated students</label><select id="s-n" name="students" data-label="Estimated students"><option>10–20</option><option>21–40</option><option>41–60</option><option>60+</option><option>Not sure yet</option></select></div>
      </div>
      <div class="row">
        <div class="fl"><label for="s-dest">Destination of interest</label><select id="s-dest" name="destination" data-label="Destination"><option>Open to recommendations</option><option>Singapore</option><option>France</option><option>Italy</option><option>Germany</option><option>Spain</option><option>China</option><option>Japan</option><option>Dubai, UAE</option><option>Denmark</option><option>United Kingdom</option><option>Taiwan</option><option>Custom destination</option></select></div>
        <div class="fl"><label for="s-m">Partnership model</label><select id="s-m" name="model" data-label="Model"><option>Not sure yet</option><option>Dedicated school tour</option><option>Collaborative school departure</option><option>Annual educational travel partnership</option></select></div>
      </div>
      <div class="fl"><label for="s-dates">Preferred travel period <span class="hint">(optional)</span></label><input id="s-dates" name="dates" data-label="Preferred travel period" placeholder="e.g. August school holidays">
      </div>
      <div class="acts"><button class="btn wa" type="submit">{SVG['wa']}Send on WhatsApp</button><a class="btn ghost" href="mailto:info@itravel.co.zw?subject=Global%20Education%20Tours%20enquiry" style="color:var(--navy)">{SVG['mail']}Email instead</a></div>
      <p class="hint">WhatsApp opens to 0720 030 199 with your details filled in. Nothing is sent until you press send.</p>
      <p class="sent hint" hidden>WhatsApp opened in a new tab. Press send there to reach our education team.</p>
    </form>
  </div>
</section>
</main>
<dialog class="dlg cpk" id="edlg" aria-labelledby="edlg-t">
  <div class="dh"><img src="" alt=""><div><small></small><h3 id="edlg-t"></h3></div><button class="x" type="button" aria-label="Close">×</button></div>
  <div class="cpk-b"></div>
</dialog>""" + LB + footer()

# ---------------- ABOUT ----------------
about = head("About iTravel Holidays | More Than Travel. A World of Experiences.",
             "iTravel Holidays is a travel and experiences company curating luxury holidays, iTravel Club small-group journeys, global educational tours and corporate retreats.",
             "/about/", U("1565444007614-6b38c78224df", 1200)) + header("/about/") + page_hero(
    "About iTravel Holidays", 'More than travel. <span class="sc" style="color:#ffb27a">A world of experiences.</span>',
    "At iTravel Holidays, we believe travel is more than reaching a destination. It is about discovering new worlds, embracing different cultures, creating meaningful connections and collecting moments that last a lifetime.",
    U("1565444007614-6b38c78224df", 2000), "About", "View of clouds at sunset from an aeroplane window") + f"""
<main id="main">
<section class="sec">
  <div class="wrap split">
    <div><span class="eyebrow rv">Who we are</span><h2 class="rv d1" style="margin-top:14px">Journeys for those who want to <span class="sc">explore differently.</span></h2>
      <p class="lead rv d2" style="margin-top:16px">We are a travel and experiences company passionate about curating exceptional journeys for individuals, families, groups, schools and organisations around the world.</p>
      <p class="rv d3">From handpicked luxury holidays and bespoke getaways to exclusive small-group adventures through iTravel Club, our experiences are thoughtfully designed for those who want to explore the world differently.</p>
      <p class="rv d3">Beyond leisure travel, we create opportunities for learning and connection through international educational tours, cultural experiences and professionally curated corporate retreats.</p>
      <p class="rv d3">Our approach is built around thoughtful planning, personalised experiences and a commitment to making every journey memorable. Whether it is a relaxing escape, an extraordinary adventure, an educational discovery or a corporate getaway, we bring the details together so you can focus on what matters most: the experience.</p>
      <p class="rv d3" style="font-family:var(--f-d);font-style:italic;font-size:1.3rem;color:var(--navy)">We are here to open doors to the world, one remarkable journey at a time.</p></div>
    <div class="media rv d1"><img loading="lazy" src="{U('1575999502951-4ab25b5ca889', 1200)}" alt="Turquoise water and white sand in Zanzibar"><div class="float">Catch flights. Collect moments.</div></div>
  </div>
</section>
<section class="sec sand">
  <div class="wrap">
    <div class="vmv">
      <div class="rv"><img loading="lazy" src="{U('1573843981267-be1999ff37cd', 700)}" alt="Overwater villas at sunrise"><b>Our Vision</b><p>To inspire a world of travellers to explore, discover and experience more.</p></div>
      <div class="rv d1"><img loading="lazy" src="{U('1729490322330-fcf63a03df7e', 700)}" alt="Travellers sharing a moment at sea"><b>Our Mission</b><p>To curate exceptional, accessible and meaningful travel experiences around the world.</p></div>
      <div class="rv d2"><img loading="lazy" src="{U('1552832230-c0197dd311b5', 700)}" alt="The Colosseum in Rome"><b>Our Values</b><p>Excellence, discovery, personal connection, integrity and unforgettable experiences.</p></div>
    </div>
  </div>
</section>
<section class="sec navy">
  <div class="wrap" style="text-align:center;max-width:860px">
    <span class="eyebrow rv" style="justify-content:center">Our philosophy</span>
    <h2 class="rv d1" style="margin-top:16px">We don't just plan trips. <span class="sc">We create experiences,</span> inspire discovery and turn destinations into lasting memories.</h2>
    <p class="rv d2" style="margin-top:22px;color:rgba(255,255,255,.75);font-weight:600">iTravel Holidays | Catch Flights. Collect Moments.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">The iTravel family</span><h2 class="rv d1">Four brands. <span class="sc">One promise.</span></h2></div></div>
    <div class="models four">
      <a class="model rv" href="/holidays/"><span class="k">iTravel Holidays</span><h3>Luxury holidays</h3><p>Luxury holidays and bespoke travel experiences.</p><span class="link" style="margin-top:auto;align-self:flex-start">Browse packages</span></a>
      <a class="model hl rv d1" href="/club/"><span class="k">iTravel Club</span><h3>Small-group journeys</h3><p>Exclusive small-group journeys and curated experiences.</p><span class="link" style="margin-top:auto;align-self:flex-start;color:#fff">Meet the Club</span></a>
      <a class="model rv d2" href="/education/"><span class="k">iTravel Education</span><h3>Educational tours</h3><p>Global educational tours and cultural exchanges.</p><span class="link" style="margin-top:auto;align-self:flex-start">Partner with us</span></a>
      <a class="model rv d3" href="/corporate/"><span class="k">iTravel Corporate</span><h3>Corporate retreats</h3><p>Corporate retreats, incentive travel and executive experiences.</p><span class="link" style="margin-top:auto;align-self:flex-start">Plan a retreat</span></a>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0">
  <div class="wrap"><div class="band rv"><img loading="lazy" src="{U('1537996194471-e657df975ab4', 1800)}" alt="">
    <span class="eyebrow w">Let's go somewhere</span><h2 style="margin-top:16px">Your next story <span class="sc" style="color:#ffb27a">starts here.</span></h2>
    <p>Browse our packages or tell us what you have in mind.</p>
    <div class="acts"><a class="btn" href="/holidays/">Browse packages {SVG['arrow']}</a><a class="btn glass" href="/contact/">Contact us</a></div></div></div>
</section>
</main>""" + footer()

# ---------------- CORPORATE ----------------
import re as _re
_CJ = (ROOT / "assets/js/corp.js").read_text(encoding="utf-8")
_cats = [("executive","Executive Escapes","Leadership retreats, strategic planning and executive networking.","1573167507387-6b4b98cb7c13","People in a meeting around a boardroom table"),
         ("team","Team Recharge","Team building, collaboration, adventure and employee engagement.","1775123465209-68d1af71060d","Two people kayaking on a calm lake"),
         ("reward","Reward Journeys","Incentive travel, employee recognition and corporate celebrations.","1513415277900-a62401e19be4","Turquoise lagoon in Mauritius"),
         ("summit","Vision Summits","Conferences, annual planning and organisational gatherings.","1606836591695-4d58a73eba1e","Delegates seated at a conference"),
         ("mindful","Mindful Escapes","Wellness, relaxation and rejuvenation.","1759825413471-bb6053963209","Resort pool with lounge chairs"),
         ("global","Global Perspectives","International business exposure, professional networking and educational journeys.","1508964942454-1a56651d54ac","Supertrees at Gardens by the Bay, Singapore")]
_dests = ["Victoria Falls, Zimbabwe","Chobe, Botswana","Cape Town, South Africa","Lake Malawi, Malawi","Bazaruto Archipelago, Mozambique","Namibia","Dubai, United Arab Emirates","Singapore","Tokyo & Kyoto, Japan","Zanzibar, Tanzania","Okavango Delta, Botswana","Mauritius","Kuala Lumpur, Malaysia","Bangkok, Thailand"]
_pkgs = [m for m in _re.findall(r'name: "([^"]+)", dest:', _CJ)]
_opt = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
_services = [("landmark","Accommodation arrangements","Lodges, resorts and hotels matched to your group and objectives."),
             ("plane","Flight and transport coordination","Flights, transfers and ground transport planned as one."),
             ("heart","Dining and group catering","Welcome dinners, group meals and celebration evenings."),
             ("users","Meeting and conference facilities","Private meeting rooms and venues with refreshments."),
             ("globe","Curated destination experiences","Excursions and activities chosen around your people."),
             ("shield","Dedicated group coordination","One team handling the details before and during travel.")]
corporate = head("iTravel Corporate | Corporate Retreats & Experiences, Beyond the Boardroom",
                 "Corporate retreats, executive escapes, team-building, incentive travel and international business journeys from iTravel Corporate. Victoria Falls, Chobe, Cape Town, Dubai, Singapore and more. Tailor-made pricing.",
                 "/corporate/", U("1603201236596-eb1a63eb0ede", 1200)) + header("/corporate/") + page_hero(
    "iTravel Corporate", 'Corporate Retreats &amp; Experiences. <span class="sc" style="color:#ffb27a">Beyond the Boardroom.</span>',
    "Bring your people together through extraordinary journeys. From executive escapes and team-building retreats to incentive travel and international business discovery, iTravel Corporate curates meaningful experiences designed around your people, purpose and ambitions.",
    U("1603201236596-eb1a63eb0ede", 2000), "iTravel Corporate", "Victoria Falls, Zimbabwe") + f"""
<main id="main">
<section class="sec" id="corporate" style="padding-bottom:40px">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Retreat collections</span><h2 class="rv d1">Six ways to <span class="sc">bring your people together.</span></h2></div>
      <div class="r rv d2" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#proposal">Request a Corporate Proposal</a><a class="btn ghost" href="#retreats" style="color:var(--navy)">Explore Our Retreats</a></div></div>
    <div class="ccats">
      {"".join(f'<button class="ccat rv d{i%3}" type="button" data-cat="{c}"><img loading="lazy" src="{U(img, 900)}" alt="{alt}" width="900" height="640"><span><b>{n}</b><small>{d}</small><em>View retreats {SVG["arrow"]}</em></span></button>' for i,(c,n,d,img,alt) in enumerate(_cats))}
    </div>
  </div>
</section>
<section class="sec sand" id="featured">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Featured retreats</span><h2 class="rv d1">Destinations that <span class="sc">move teams.</span></h2></div>
      <p class="lead rv d2" style="max-width:40ch">Tailor-made pricing. Request a Corporate Proposal and we will shape any retreat around your group, objectives and budget.</p></div>
    <div class="pgrid" id="cfeat"></div>
  </div>
</section>
<section class="sec" id="retreats">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Explore all retreats</span><h2 class="rv d1">Every retreat, <span class="sc">one place.</span></h2></div></div>
    <div class="filters" role="search">
      <div class="chips" role="group" aria-label="Retreat category"><button class="chip" data-c="" aria-pressed="true">All retreats</button>{"".join(f'<button class="chip" data-c="{c}" aria-pressed="false">{n}</button>' for c,n,*_ in _cats)}</div>
      <label class="sr" for="c-reg">Region</label><select id="c-reg"><option value="">All regions</option>{_opt(["Southern Africa","East Africa & Indian Ocean","Middle East","Asia"])}</select>
      <span class="count" id="c-count" aria-live="polite"></span>
    </div>
    <div class="pgrid" id="call"></div>
  </div>
</section>
<section class="sec sand">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">The iTravel Corporate Standard</span><h2 class="rv d1">Included in how <span class="sc">we plan.</span></h2></div>
      <p class="lead rv d2" style="max-width:42ch">Core services available across our corporate packages, with optional enhancements to make the retreat your own.</p></div>
    <div class="tiles">{"".join(f'<div class="tile rv d{i%3}"><div class="ic">{SVG[ic]}</div><div><b>{t}</b><span>{d}</span></div></div>' for i,(ic,t,d) in enumerate(_services))}</div>
    <div class="enh rv"><b>Optional enhancements</b><ul>{"".join(f"<li>{x}</li>" for x in ["Professional retreat facilitators","Team-building specialists","Personalised corporate gifts","Branded event materials","Photography and videography","Awards ceremonies and gala dinners","Spa and wellness treatments","Visa assistance","Travel insurance assistance","Premium transport and private charters"])}</ul></div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Experience levels</span><h2 class="rv d1">Customised to <span class="sc">your standard.</span></h2></div>
      <p class="lead rv d2" style="max-width:40ch">Tailor-made pricing. Request a Corporate Proposal for a quotation at the level that suits your organisation.</p></div>
    <div class="models">
      <div class="model rv"><span class="k">Level one</span><h3>Essential</h3><p>Comfortable accommodation, practical transport arrangements and selected experiences.</p></div>
      <div class="model hl rv d1"><span class="k">Level two</span><h3>Signature</h3><p>Premium accommodation, curated dining, organised activities and enhanced coordination.</p></div>
      <div class="model rv d2"><span class="k">Level three</span><h3>Luxury</h3><p>Exclusive properties, private experiences, premium transportation and bespoke arrangements.</p></div>
    </div>
  </div>
</section>
<section class="sec sand" id="proposal">
  <div class="wrap split">
    <div><span class="eyebrow rv">Corporate proposal</span><h2 class="rv d1" style="margin-top:14px">Request a <span class="sc">Corporate Proposal.</span></h2>
      <p class="lead rv d2" style="margin-top:16px">Tell us about your organisation and objectives. Our team will come back with a tailored itinerary and quotation.</p>
      <ul class="ticks rv d3"><li>Tailor-made pricing for your group</li><li>Any retreat can be customised</li><li>One team coordinating every detail</li></ul></div>
    <form class="card form rv d1" id="cform" data-wa-form="holidays" data-intro="Hi iTravel Corporate! We'd like to request a corporate proposal." novalidate>
      <div class="row">
        <div class="fl"><label for="k-name">Full name</label><input id="k-name" name="name" data-label="Name" required autocomplete="name" data-msg="Please add your full name."><div class="err"></div></div>
        <div class="fl"><label for="k-co">Company or organisation</label><input id="k-co" name="company" data-label="Company" required autocomplete="organization" data-msg="Please add your company or organisation."><div class="err"></div></div>
      </div>
      <div class="row">
        <div class="fl"><label for="k-pos">Position</label><input id="k-pos" name="position" data-label="Position" autocomplete="organization-title"></div>
        <div class="fl"><label for="k-mail">Email address</label><input id="k-mail" name="email" data-label="Email" type="email" required autocomplete="email" data-msg="Please add a valid email address."><div class="err"></div></div>
      </div>
      <div class="row">
        <div class="fl"><label for="k-phone">Phone or WhatsApp number</label><input id="k-phone" name="phone" data-label="Phone" type="tel" required autocomplete="tel" data-msg="Please add a valid number."><div class="err"></div></div>
        <div class="fl"><label for="k-dest">Preferred destination</label><select id="k-dest" name="destination" data-label="Destination"><option>Not sure yet</option>{_opt(_dests)}</select></div>
      </div>
      <div class="row">
        <div class="fl"><label for="k-pkg">Selected retreat package</label><select id="k-pkg" name="package" data-label="Package"><option>Tailor-made / not sure yet</option>{_opt(_pkgs)}</select></div>
        <div class="fl"><label for="k-obj">Retreat objective</label><select id="k-obj" name="objective" data-label="Objective"><option>Leadership planning</option><option>Team building</option><option>Employee rewards</option><option>Conferences</option><option>Wellness</option><option>International business exposure</option></select></div>
      </div>
      <div class="row">
        <div class="fl"><label for="k-pax">Number of travellers</label><input id="k-pax" name="travellers" data-label="Travellers" type="number" min="1" inputmode="numeric" required data-msg="Please add the number of travellers."><div class="err"></div></div>
        <div class="fl"><label for="k-when">Preferred travel dates</label><input id="k-when" name="dates" data-label="Dates" placeholder="e.g. March 2027, flexible"></div>
      </div>
      <div class="row">
        <div class="fl"><label for="k-bud">Estimated budget <span class="hint">(optional)</span></label><input id="k-bud" name="budget" data-label="Budget" placeholder="Per person or total"></div>
        <div class="fl"><label for="k-lvl">Preferred experience level</label><select id="k-lvl" name="level" data-label="Level"><option>Not sure yet</option><option>Essential</option><option>Signature</option><option>Luxury</option></select></div>
      </div>
      <div class="fl"><label for="k-note">Additional requirements <span class="hint">(optional)</span></label><textarea id="k-note" name="note" data-label="Requirements" placeholder="Meeting space, dietary needs, activities, enhancements…"></textarea></div>
      <div class="acts"><button class="btn wa" type="submit">{SVG['wa']}Send on WhatsApp</button><span class="hint">Opens WhatsApp with your details filled in. Nothing is booked until our team confirms.</span></div>
      <p class="sent hint" hidden>WhatsApp opened in a new tab. Press send there to reach our team.</p>
    </form>
  </div>
</section>
<section class="sec navy">
  <div class="wrap" style="text-align:center;max-width:760px">
    <h2 class="rv">Your People. Your Purpose. <span class="sc">Our Journey.</span></h2>
    <p class="lead rv d1" style="margin:18px auto 28px;color:rgba(255,255,255,.8)">Whether you are planning a leadership getaway, rewarding exceptional performance or bringing your organisation together, we create extraordinary experiences tailored to your objectives.</p>
    <a class="btn rv d2" href="#proposal">Let's Plan Your Corporate Retreat {SVG['arrow']}</a>
  </div>
</section>
</main>
<dialog class="dlg cpk" id="cpk" aria-labelledby="cpk-t">
  <div class="dh"><img src="" alt=""><div><small></small><h3 id="cpk-t"></h3></div><button class="x" type="button" aria-label="Close">×</button></div>
  <div class="cpk-b"></div>
</dialog>""" + footer(f'\n<script src="/assets/js/corp.js?v={V("assets/js/corp.js")}"></script>')

# ---------------- CONTACT ----------------
contact = head("Contact iTravel Holidays | Harare, Zimbabwe",
               "Talk to iTravel Holidays in Harare. WhatsApp 0720 030 199 or call +263 77 254 7877 Tours, or email info@itravel.co.zw.",
               "/contact/", U("1553697388-94e804e2f0f6", 1200)) + header("/contact/", light=True) + f"""
<main id="main">
<section class="sec" style="padding-top:150px">
  <div class="wrap">
    <div class="head"><div class="l"><span class="eyebrow rv">Contact</span><h1 class="rv d1" style="margin-top:14px;font-size:clamp(2.6rem,6vw,4.8rem)">Let's plan your <span class="sc">next trip.</span></h1>
      <p class="lead rv d2" style="margin-top:16px">The fastest way to reach us is WhatsApp. Share your destination, dates and number of travellers and we'll come back with options.</p></div></div>
    <div class="cgrid">
      <div class="clist">
        <a class="rv" href="{wa(WA_H, "Hi iTravel! I'd like help planning a trip.")}" target="_blank" rel="noopener"><span class="ic wa">{SVG['wa']}</span><span><small>WhatsApp business line</small><b>0720 030 199</b></span></a>
        <a class="rv d2" href="tel:+263772547877"><span class="ic">{SVG['phone']}</span><span><small>Call us</small><b>+263 77 254 7877</b></span></a>
        <a class="rv d2" href="mailto:info@itravel.co.zw"><span class="ic">{SVG['mail']}</span><span><small>Email</small><b>info@itravel.co.zw</b></span></a>
        <div class="rv d3"><span class="ic">{SVG['pin']}</span><span><small>Based in</small><b>Harare, Zimbabwe</b></span></div>
      </div>
      <form class="card form rv d1" data-wa-form="holidays" data-intro="Hi iTravel! I'd like help planning a trip." novalidate>
        <h3 style="margin-bottom:6px">Trip planner</h3>
        <div class="row">
          <div class="fl"><label for="t-name">Full name</label><input id="t-name" name="name" data-label="Name" required autocomplete="name" data-msg="Please tell us your name."><div class="err"></div></div>
          <div class="fl"><label for="t-phone">WhatsApp number</label><input id="t-phone" name="phone" data-label="WhatsApp" type="tel" required autocomplete="tel" placeholder="+263 …" data-msg="Please add a valid number."><div class="err"></div></div>
        </div>
        <div class="row">
          <div class="fl"><label for="t-dest">Where to?</label><select id="t-dest" name="destination" data-label="Destination"><option>Open to ideas</option>{"".join(f"<option>{d}</option>" for d in ["Dubai","Phuket & Bangkok","Zanzibar","Kuala Lumpur","Bali","Mauritius","Cape Town","Hong Kong & Macau","Seychelles","Japan","Egypt","Singapore","Doha","Sri Lanka","Vietnam","Doha & Maldives"])}</select></div>
          <div class="fl"><label for="t-when">When</label><select id="t-when" name="when" data-label="Travel month">{MONTH_OPTS}</select></div>
        </div>
        <div class="row">
          <div class="fl"><label for="t-pax">Travellers</label><select id="t-pax" name="pax" data-label="Travellers"><option>1 adult</option><option selected>2 adults</option><option>Family</option><option>Group of 4–6</option><option>Group of 7+</option></select></div>
          <div class="fl"><label for="t-type">Occasion</label><select id="t-type" name="occasion" data-label="Occasion"><option>Holiday</option><option>Honeymoon</option><option>Family trip</option><option>Group / corporate</option><option>Birthday / celebration</option></select></div>
        </div>
        <div class="fl"><label for="t-note">Anything else? <span class="hint">(optional)</span></label><textarea id="t-note" name="note" data-label="Notes" placeholder="Budget, hotel preferences, must-sees…"></textarea></div>
        <div class="acts"><button class="btn wa" type="submit">{SVG['wa']}Send on WhatsApp</button><span class="hint">Opens WhatsApp with your details filled in.</span></div>
        <p class="sent hint" hidden>WhatsApp opened in a new tab. Press send there to reach our team.</p>
      </form>
    </div>
  </div>
</section>
</main>""" + footer()

pages = {"corporate/index.html": corporate, "index.html": home, "holidays/index.html": holidays, "club/index.html": club, "education/index.html": education, "about/index.html": about, "contact/index.html": contact}
for p, html in pages.items():
    out = ROOT / p; out.parent.mkdir(parents=True, exist_ok=True); out.write_text(html, encoding="utf-8")

# 404
nf = head("Page not found | iTravel Holidays", "This page has moved.", "/404", U("1565444007614-6b38c78224df", 1200)) + header("", light=True) + f"""
<main id="main"><section class="sec" style="padding-top:170px;min-height:70vh"><div class="wrap"><span class="eyebrow">404</span><h1 style="margin:14px 0 18px">Looks like this flight <span class="sc">was rerouted.</span></h1><p class="lead">The page you're after has moved. Try one of these instead.</p><div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px"><a class="btn" href="/">Home</a><a class="btn navy" href="/holidays/">Holiday packages</a><a class="btn ghost" style="color:var(--navy)" href="/contact/">Contact</a></div></div></section></main>""" + footer()
(ROOT / "404.html").write_text(nf, encoding="utf-8")

# sitemap + robots
urls = ["/", "/holidays/", "/club/", "/education/", "/corporate/", "/about/", "/contact/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(pages) + 1, "pages")
