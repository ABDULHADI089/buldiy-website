# build.py - v2.0.0 - 2026-12-17
import os
import re

OUT = "C:/Buldiy/buldiy-website"
VER = "v2.0.0"
DATE = "2026-12-17"
SITE = "https://abdulhadi089.github.io/buldiy-website/"
SITE_NAME = "Buldiy Marketing"
LIVE = "https://buldiymarketing.com/"
LIVE_CONTACT = LIVE + "contact"  # the live GHL form. Only the contact page links here.
LOGIN = "https://app.buldiymarketing.com/"
INSTA = "https://www.instagram.com/buldiy.ltd/"
GDPR = "https://storage.googleapis.com/msgsndr/XIeY6KZqAZV67JiIvlra/media/6921f99577eb5b75135c1f3e.png"
FONT_BAND = ("https://fonts.googleapis.com/css2?family=Inter:wght@400..800"
             "&amp;family=Playfair+Display:ital,wght@1,700&amp;display=swap")
FONT_INTER = "https://fonts.googleapis.com/css2?family=Inter:wght@400..800&amp;display=swap"

# Glow colours (spec 2.2)
BLUE, VIOLET, RED, ROSE, GREEN, VTONE = "0,34,204", "123,0,255", "230,0,0", "225,29,72", "22,163,74", "124,58,237"

# Photo slot sizes (spec 9). Every stock photo is 3:2: 800x533 and 1600x1067.
SZ_FULL = "100vw"
SZ_S1 = "(min-width: 1024px) 544px, calc(100vw - 2.5rem)"
SZ_CRM = "(min-width: 1024px) 620px, (min-width: 768px) calc(100vw - 5rem), calc(100vw - 2.5rem)"
SZ_CARD = "(min-width: 1024px) 440px, (min-width: 768px) 50vw, calc(100vw - 2.5rem)"
SZ_FAN = "(min-width: 1024px) 340px, (min-width: 768px) 30vw, 46vw"
SZ_QA = "(min-width: 1024px) 460px, calc(100vw - 2.5rem)"
SZ_CSCREEN = "(min-width: 1024px) 1024px, calc(100vw - 2.5rem)"
SZ_GAL = "(min-width: 1280px) 25vw, (min-width: 768px) 33vw, 50vw"

ICONS = {
    "arrow": '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2" ry="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/>',
    "social": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "camera": '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    "check": '<polyline points="20 6 9 17 4 12"/>',
    "burger": '<line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/>',
    "close": '<line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/>',
    "user": '<path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>',
    "users": '<path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "server": '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/>',
    "mail": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "map-pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
    "people": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "zap": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "layout": '<rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/>',
    "grid": '<rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>',
    "bag": '<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/>',
    "smartphone": '<rect x="5" y="2" width="14" height="20" rx="2"/><line x1="12" y1="18" x2="12.01" y2="18"/>',
    "columns": '<rect x="3" y="3" width="18" height="18" rx="2"/><line x1="9" y1="3" x2="9" y2="21"/><line x1="15" y1="3" x2="15" y2="21"/>',
    "inbox": '<polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/><path d="M5.45 5.11L2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
    "chart": '<line x1="12" y1="20" x2="12" y2="10"/><line x1="18" y1="20" x2="18" y2="4"/><line x1="6" y1="20" x2="6" y2="16"/>',
    "instagram": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.5" cy="6.5" r="1.1" fill="currentColor" stroke="none"/>',
    "pause": '<rect x="6" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/><rect x="14" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/>',
    "play": '<path d="M7 4.5v15l12-7.5z" fill="currentColor" stroke="none"/>',
}
FILLED = {"user", "users", "pause", "play"}


def svg(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    if name in FILLED:
        return (f'<svg{c} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" '
                f'focusable="false">{ICONS[name]}</svg>')
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def ico(name, tone=None, cls=""):
    classes = " ".join(x for x in ["ico", f"ico--{tone}" if tone else "", cls] if x)
    return f'<span class="{classes}" aria-hidden="true">{svg(name)}</span>'


def arrow(cls="arrow"):
    return f'<span class="{cls}" aria-hidden="true">{svg("arrow")}</span>'


def cur(active, key):
    return ' aria-current="page"' if active == key else ""


def glow(orbs, cls=""):
    # orbs: (rgb, alpha, x, y, size)
    items = "".join(
        f'<span class="glow__orb" style="--x:{x};--y:{y};--s:{s};--c:rgba({c},{a})"></span>'
        for c, a, x, y, s in orbs
    )
    extra = f" {cls}" if cls else ""
    return f'<div class="glow{extra}" aria-hidden="true">{items}</div>'


GRID = '<div class="gridlines" aria-hidden="true"></div>'


def photo(P, stem, sizes, eager=False, cls="", alt=""):
    # Stock photo: alt is empty (mood only). Real width/height of the 1600 file.
    loading = "" if eager else ' loading="lazy"'
    fp = ' fetchpriority="high"' if eager else ""
    c = f' class="{cls}"' if cls else ""
    base = f"{P}images/photos/{stem}"
    return (f'<img{c} src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w" '
            f'sizes="{sizes}" width="1600" height="1067" alt="{alt}" decoding="async"{loading}{fp}>')


def tags(items):
    return '<ul class="tags">' + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def btn(label, href, kind="glow", size="", arrow_on=True, extra=""):
    size_cls = f" btn--{size}" if size else ""
    inner = label + (f'<span class="btn__arrow" aria-hidden="true">{svg("arrow")}</span>' if arrow_on else "")
    return f'<a class="btn btn--{kind}{size_cls}" href="{href}"{extra}>{inner}</a>'


def link_arrow(label, href):
    return f'<a class="link-arrow" href="{href}">{label}<span class="link-arrow__ico" aria-hidden="true">{svg("arrow")}</span></a>'


# ---------- shared header and footer ----------

def header(c):
    P, act = c["P"], c["active"]
    svc_cur = act in ("web-design", "social-media", "photo-video", "marketing")
    trig = "hdr__link hdr__trigger" + (" is-current" if svc_cur else "")
    mega = (
        '<div class="mega" id="svc-panel">'
        '<div class="mega__rows">'
        f'<a class="mega__row" href="{P}web-design.html"{cur(act, "web-design")}>{ico("monitor", "web")}<span class="mega__name">Web Design &amp; Development</span></a>'
        f'<a class="mega__row" href="{P}social-media.html"{cur(act, "social-media")}>{ico("social", "social")}<span class="mega__name">Social Media Management</span></a>'
        f'<a class="mega__row" href="{P}photo-video.html"{cur(act, "photo-video")}>{ico("camera", "photo")}<span class="mega__name">Photo &amp; Video Production</span></a>'
        "</div>"
        f'<a class="mega__feature" href="{P}marketing.html"{cur(act, "marketing")}>'
        '<span class="mega__glow" aria-hidden="true"><span class="glow__orb" style="--x:30%;--y:20%;--s:140%;--c:rgba(123,0,255,.45)"></span>'
        '<span class="glow__orb" style="--x:90%;--y:100%;--s:120%;--c:rgba(230,0,0,.35)"></span></span>'
        '<span class="mega__feat-name">Marketing</span>'
        f'{arrow("mega__feat-arrow")}</a>'
        "</div>"
    )
    return f"""<header class="hdr" data-theme="dark">
  <div class="hdr__bar">
    <a class="hdr__logo" href="{P}index.html"><img src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="Buldiy Logo"></a>
    <nav class="hdr__nav" id="site-nav" aria-label="Main">
      <ul class="hdr__list">
        <li class="hdr__item hdr__item--mega">
          <button class="{trig}" id="svc-trigger" type="button" aria-expanded="false" aria-controls="svc-panel">Services{svg("chev", "hdr__chev")}</button>
          {mega}
        </li>
        <li class="hdr__item"><a class="hdr__link{' is-current' if act == 'crm' else ''}" href="{P}crm.html"{cur(act, "crm")}>CRM</a></li>
        <li class="hdr__item"><a class="hdr__link" href="{LIVE}buldiy-ai">Buldiy AI</a></li>
        <li class="hdr__item hdr__item--login"><a class="hdr__link hdr__login" href="{LOGIN}">Login</a></li>
      </ul>
    </nav>
    <a class="btn btn--glow btn--sm hdr__cta" href="{P}contact.html"{cur(act, "contact")}>Contact</a>
    <button class="hdr__toggle" id="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">{svg("burger", "i-open")}{svg("close", "i-close")}</button>
  </div>
  <div class="hdr__progress" aria-hidden="true"></div>
</header>"""


def footer(c):
    P = c["P"]
    return f"""<footer class="ftr" data-theme="dark">
  <div class="ftr__glow">{glow([(VIOLET, 0.30, "50%", "100%", "90%")])}</div>
  <div class="shell ftr__cols">
    <div class="ftr__brand">
      <a class="ftr__logo" href="{P}index.html"><img src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="Buldiy Logo" loading="lazy" decoding="async"></a>
      <div class="ftr__badges">
        <a class="ftr__insta" href="{INSTA}" target="_blank" rel="noopener noreferrer" aria-label="Instagram">{svg("instagram")}</a>
        <span class="ftr__gdpr"><img src="{GDPR}" width="123" height="36" alt="GDPR Friendly Tools" loading="lazy" decoding="async"></span>
      </div>
    </div>
    <nav class="ftr__col" aria-labelledby="f-company">
      <h2 id="f-company">Company</h2>
      <ul class="ftr__list">
        <li><a href="{P}index.html">Home</a></li>
        <li><a href="{LIVE}careers">Careers</a></li>
        <li><a href="{P}contact.html">Contact</a></li>
      </ul>
    </nav>
    <nav class="ftr__col ftr__col--services" aria-labelledby="f-services">
      <h2 id="f-services">Services</h2>
      <ul class="ftr__list">
        <li><a href="{P}web-design.html">Web Design &amp; Development</a></li>
        <li><a href="{P}social-media.html">Social Media Management</a></li>
        <li><a href="{P}photo-video.html">Photo &amp; Video Production</a></li>
        <li><a href="{P}crm.html">CRM</a></li>
        <li><a href="{LIVE}buldiy-ai">Buldiy AI</a></li>
        <li><a href="{P}marketing.html">Marketing</a></li>
      </ul>
    </nav>
    <nav class="ftr__col" aria-labelledby="f-partner">
      <h2 id="f-partner">Partner With Us</h2>
      <ul class="ftr__list">
        <li><a href="{LOGIN}">Login</a></li>
        <li><a href="{LIVE}become-an-affiliate">Become An Affiliate</a></li>
        <li><a href="{LIVE}affiliate-terms">Affiliate Legal Terms</a></li>
      </ul>
    </nav>
    <nav class="ftr__col ftr__col--contact" aria-labelledby="f-contact">
      <h2 id="f-contact">Contact Info</h2>
      <ul class="ftr__list">
        <li><a href="tel:+35722522303">+357 22 522303 (CY)</a></li>
        <li><a href="tel:+18622420873">+1 (862) 242-0873 (US)</a></li>
        <li><a href="mailto:admin@buldiymarketing.com">admin@buldiymarketing.com</a></li>
        <li><a href="mailto:info@buldiy.com">info@buldiy.com</a></li>
      </ul>
    </nav>
  </div>
  <div class="shell ftr__legal">
    <p>&copy; 2026 Buldiy Ltd. All rights reserved. Reg. Number: ΗΕ 461255 | Cyprus Registry of Companies</p>
    <nav aria-label="Legal">
      <a href="{LIVE}privacy-policy">Privacy Policy</a>
      <a href="{LIVE}terms-and-conditions">Terms &amp; Conditions</a>
    </nav>
  </div>
  <p class="ftr__mark" aria-hidden="true">Buldiy</p>
</footer>"""


# ---------- shared blocks ----------

def cta_band(P, current=None):
    chip_items = [
        ("web-design.html", "Web Design &amp; Development", "web-design"),
        ("social-media.html", "Social Media Management", "social-media"),
        ("photo-video.html", "Photo &amp; Video Production", "photo-video"),
        ("marketing.html", "Marketing", "marketing"),
    ]
    chips = ""
    if current is not None:
        lis = "".join(
            f'<li><a class="chip" href="{P}{href}"{cur(current, key)}>{label}</a></li>'
            for href, label, key in chip_items
        )
        chips = f'<nav class="chips-wrap" aria-label="Services"><ul class="chips">{lis}</ul></nav>'
    return f"""<section class="sec sec--light cta-sec" data-theme="light" aria-labelledby="cta-title">
  <div class="shell">
    <div class="cta__card" data-theme="dark">
      {glow([(BLUE, 0.55, "12%", "10%", "70%"), (RED, 0.45, "88%", "95%", "70%"), (VIOLET, 0.40, "50%", "55%", "60%")], "cta__glow")}
      {GRID}
      <div class="cta__content">
        <p class="cta__eyebrow">Smart strategy. Strong results.</p>
        <h2 class="cta__title" id="cta-title">Ready to Elevate <span class="grad">Your Marketing?</span></h2>
        <p class="cta__body">Start growing your brand with targeted strategy, polished content, and marketing that actually delivers.</p>
        <div class="cta__actions">{btn("Get in contact with us", P + "contact.html", "white", "lg", False)}</div>
        <p class="cta__sub">Tell us what you are working on.</p>
      </div>
    </div>
    {chips}
  </div>
</section>"""


def faq_items():
    return [
        ("What services does Buldiy Marketing offer?", "We provide a full range of digital marketing solutions, including social media management (SMMA), web design and development, SEO, paid advertising (Google &amp; social ads), content creation, branding, and more specific marketing services."),
        ("Do you work with businesses worldwide?", "Yes! Buldiy Marketing is a global software and marketing company. We work with clients from all over the world, delivering solutions and strategies that suit both local and international markets."),
        ("How can social media management services help my business?", "Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively."),
        ("Do you design and develop websites/funnels?", "Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads."),
        ("Can you handle both small businesses and large companies?", "Yes, we do work with businesses of any size! We work with startups, small/medium businesses, and large enterprises. Our strategies are scalable and designed to fit your specific needs and budget."),
        ("Do you offer ongoing support and maintenance?", "Yes, we always 24/7 provide ongoing support for our clients."),
        ("Why is Buldiy Marketing more affordable than other agencies?", "We focus on delivering digital marketing services at competitive prices by using efficient systems, automation tools, and a remote-first model. Plus, due to our large customer base, this allows us to reduce overhead costs and pass the savings directly to our clients, without losing on quality."),
    ]


def accordion(items):
    parts = []
    for q, a in items:
        parts.append(
            '<details class="acc__item">'
            f'<summary class="acc__q"><h3>{q}</h3><span class="acc__icon" aria-hidden="true"></span></summary>'
            f'<div class="acc__a"><p>{a}</p></div></details>'
        )
    return '<div class="acc">' + "".join(parts) + "</div>"


def marquee_html(items_big=None, items_tags=None, big_label=None):
    rows = ""
    if items_big:
        grp = "".join(
            f'<li class="marquee__item">{t}</li><li class="marquee__star" aria-hidden="true"></li>' for t in items_big
        )
        rows += (
            '<div class="marquee__row marquee__row--big" aria-hidden="true"><div class="marquee__track">'
            f'<ul class="marquee__group">{grp}</ul><ul class="marquee__group">{grp}</ul></div></div>'
        )
    if items_tags:
        grp = "".join(f"<li>{t}</li>" for t in items_tags)
        rows += (
            '<div class="marquee__row marquee__row--tags" aria-hidden="true"><div class="marquee__track">'
            f'<ul class="marquee__group tags">{grp}</ul><ul class="marquee__group tags">{grp}</ul></div></div>'
        )
    ctl = (
        '<div class="marquee__ctl"><button class="marquee__pause" type="button" aria-pressed="false" aria-label="Pause animation">'
        f'{svg("pause", "i-pause")}{svg("play", "i-play")}</button></div>'
    )
    return f'<div class="marquee" data-theme="dark" data-marquee>{rows}{ctl}</div>'


def head_center(pill, h2_html, lead_html=""):
    p = f'<p class="pill">{pill}</p>' if pill else ""
    ld = f'<p class="lead">{lead_html}</p>' if lead_html else ""
    return f'<div class="head head--center" data-reveal>{p}<h2>{h2_html}</h2>{ld}</div>'


PAGE_HERO_DARK = "sec sec--dark hero"


def page(c, title, desc, body, stem, canonical=None, noindex=False, band=True):
    P = c["P"]
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{title}</title>",
    ]
    if desc:
        head.append(f'<meta name="description" content="{desc}">')
    if noindex:
        head.append('<meta name="robots" content="noindex">')
    if canonical:
        head.append(f'<link rel="canonical" href="{canonical}">')
        head += [
            '<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{SITE_NAME}">',
            f'<meta property="og:title" content="{title}">',
            f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{canonical}">',
            f'<meta property="og:image" content="{SITE}images/photos/{stem}-1600.webp">',
            '<meta property="og:image:width" content="1600">',
            '<meta property="og:image:height" content="1067">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{title}">',
            f'<meta name="twitter:description" content="{desc}">',
            f'<meta name="twitter:image" content="{SITE}images/photos/{stem}-1600.webp">',
        ]
    head += [
        f'<link rel="icon" href="{P}images/brand/logo-buldiy.png" type="image/png">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link rel="stylesheet" href="{FONT_BAND if band else FONT_INTER}">',
        "<script>document.documentElement.classList.add('js')</script>",
        f'<link rel="stylesheet" href="{P}css/site.css">',
        f'<script src="{P}js/site.js" defer></script>',
    ]
    head_html = "\n  ".join(head)
    return (
        f"<!-- {c['file']} - {VER} - {DATE} -->\n"
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n  ' + head_html + "\n</head>\n<body>\n"
        '<a class="skip-link" href="#main">Skip to content</a>\n'
        + header(c)
        + '\n<main id="main">\n'
        + body
        + "\n</main>\n"
        + footer(c)
        + "\n</body>\n</html>\n"
    )


def ctx(file, active, absolute=False):
    P = "/buldiy-website/" if absolute else ""
    return {"file": file, "active": active, "P": P}


def canon(file):
    return SITE if file == "index.html" else SITE + file


# ---------- page bodies ----------

def body_home(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--home" data-theme="dark" aria-labelledby="hero-title">
  {GRID}{glow([(BLUE, 0.45, "15%", "25%", "55%"), (VIOLET, 0.40, "60%", "60%", "65%"), (RED, 0.35, "90%", "20%", "45%")])}
  <div class="shell hero__grid">
    <div class="hero__text">
      <h1 id="hero-title" class="hero__title">
        <span class="line"><span>Powerful Software.</span></span>
        <span class="line"><span>Proven Marketing.</span></span>
        <span class="line"><span class="grad">Real Growth.</span></span>
      </h1>
      <p class="hero__line"><span class="pulse" aria-hidden="true"></span>Operating and supporting clients across 25+ countries.</p>
      <div class="hero__actions">{btn("Get in contact with us", "contact.html", "glow", "lg")}</div>
    </div>
    <figure class="hero__logo">
      <div class="hero__orb">{glow([(VIOLET, 0.55, "50%", "50%", "120%")])}</div>
      <img src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="" decoding="async">
    </figure>
  </div>
</section>"""

    services_steps = [
        ("01", "web-design.html", "Web Design &amp; Development", "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.", "design-work-1", "Web Design"),
        ("02", "social-media.html", "Social Media Management", "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.", "phone-social-1", "Social"),
        ("03", "photo-video.html", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", "camera-studio-1", "Photo"),
    ]
    stage = "".join(
        f'<figure class="story__fig{" is-active" if i == 0 else ""}">{photo(P, stem, SZ_S1)}</figure>'
        for i, (_, _, _, _, stem, _) in enumerate(services_steps)
    )
    steps = "".join(
        f'<li class="story__step{" is-active" if i == 0 else ""}">'
        f'<figure class="story__figure">{photo(P, stem, SZ_S1, cls="")}</figure>'
        f'<p class="story__num" aria-hidden="true">{num}</p>'
        f'<h3 class="story__title"><a href="{P}{href}">{title}</a>{arrow("story__arrow")}</h3>'
        f'<p class="story__text">{text}</p></li>'
        for i, (num, href, title, text, stem, _) in enumerate(services_steps)
    )
    services = f"""<section class="sec sec--light" data-theme="light" aria-labelledby="services-title">
  <div class="shell">
    <div class="head" data-reveal><h2 id="services-title"><span class="grad">Services</span></h2></div>
    <div class="story" data-story>
      <div class="story__stage" aria-hidden="true">{stage}</div>
      <ol class="story__steps">{steps}</ol>
    </div>
    <div class="link-row">{link_arrow("Marketing", P + "marketing.html")}</div>
  </div>
</section>"""

    band = f"""<figure class="band-photo reveal">{photo(P, "agency-1", SZ_FULL, cls="band-photo__img")}</figure>"""
    marquee = marquee_html(
        items_big=["Web Design &amp; Development", "Social Media Management", "Photo &amp; Video Production", "CRM", "Buldiy AI"],
        items_tags=[
            "See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines",
            "Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees",
            "Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes",
            "Custom Calendars", "Communities", "Drag &amp; Drop emails",
            "Payments", "Inventory management", "Client billing", "Invoicing tools",
            "Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard",
        ],
    )

    stats = f"""<section class="sec sec--dark stats-sec" data-theme="dark">
  {glow([(VIOLET, 0.35, "50%", "50%", "80%")])}
  <div class="shell">
    <ul class="stats">
      <li class="stat">
        <p class="stat__num" aria-hidden="true"><span data-count="25">25</span>+</p>
        <p class="stat__label">Operating and supporting clients across 25+ countries.</p>
      </li>
    </ul>
  </div>
</section>"""

    crm_cells = [
        ("CRM System", "people", None, ["See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines"], "dashboard-1"),
        ("Automations", "zap", None, ["Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees"], None),
        ("Sites &amp; Forms", "layout", None, ["Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes"], None),
        ("Other Tools", "grid", None, ["Custom Calendars", "Communities", "Drag &amp; Drop emails"], None),
        ("Ecommerce", "bag", None, ["Payments", "Inventory management", "Client billing", "Invoicing tools"], None),
        ("Mobile App", "smartphone", None, ["Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard"], None),
    ]
    crm_li = []
    for i, (name, icon, _, tg, _) in enumerate(crm_cells):
        media = ""
        if i == 0:
            media = f'<figure class="cell__media">{photo(P, "crm", SZ_CRM, cls="")}</figure>'
        crm_li.append(
            f'<li class="bento__item" data-reveal><article class="cell cell--light">'
            f'{ico(icon)}<h3>{name}</h3>{tags(tg)}{media}</article></li>'
        )
    crm = f"""<section class="sec sec--fog" data-theme="light" aria-labelledby="crm-title">
  <div class="shell">
    <div class="head head--split" data-reveal>
      <div class="head__main"><p class="pill">CRM</p><h2 id="crm-title">Everything in <span class="grad">One Place</span></h2></div>
      <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
    </div>
    <ul class="bento bento--b6">{"".join(crm_li)}</ul>
    <div class="btn-row btn-row--center">
      {btn("CRM", "crm.html", "solid", "", False)}
      {link_arrow("View Pricing", "crm.html#pricing")}
    </div>
  </div>
</section>"""

    prompt = '"Generate a high-converting landing page for a modern marketing agency. Use a clean light theme, a bold headline, and a lead capture form in the hero section."'
    ai_cards = [
        ("Instant Generation", ["Turn ideas into live pages", "No technical skills needed", "Bypass development time"]),
        ("Smart Responsive Design", ["Flawless on every screen", "Automatic mobile scaling", "Perfect fluid grids"]),
        ("Conversion-Focused Copy", ["Persuasive sales text", "Tailored to your industry", "Drives immediate action"]),
        ("Chat-Driven Tweaks", ["Refine via simple chat", "Change styles instantly", "Real-time visual feedback"]),
        ("Built-In Automation", ["Direct CRM connection", "Capture leads instantly", "Launch workflows on day one"]),
    ]
    ai_li = [
        f'<li class="bento__item" data-reveal><article class="cell cell--dark cell--glow cell--prompt">'
        f'{glow([(BLUE, 0.40, "0%", "0%", "60%"), (VIOLET, 0.45, "100%", "100%", "70%")])}'
        f'<div class="cell__body"><div class="prompt"><p class="prompt__box">'
        f'<span class="typing" aria-hidden="true">{prompt}</span>'
        f'<span class="visually-hidden">{prompt}</span></p>'
        f'<p class="prompt__status"><img src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="" class="prompt__logo">'
        f'<span>Generating your website...</span></p></div></div>'
        f'<figure class="cell__media">{photo(P, "abstract-tech-1", SZ_CRM)}</figure></article></li>'
    ]
    for name, tg in ai_cards:
        ai_li.append(
            f'<li class="bento__item" data-reveal><article class="cell cell--dark">'
            f'<h3>{name}</h3>{tags(tg)}</article></li>'
        )
    ai = f"""<section class="sec sec--dark" data-theme="dark" aria-labelledby="ai-title">
  {GRID}{glow([(BLUE, 0.40, "0%", "0%", "60%"), (VIOLET, 0.45, "100%", "100%", "70%")])}
  <div class="shell">
    <div class="head head--split" data-reveal>
      <div class="head__main"><p class="pill">Buldiy AI</p><h2 id="ai-title">Stop Coding.<br> <span class="grad">Start Creating with Buldiy AI.</span></h2></div>
      <p class="lead">Meet your new intelligent assistant. Transform simple text prompts into fully responsive, conversion-ready websites in seconds.</p>
    </div>
    <ul class="bento bento--b6">{"".join(ai_li)}</ul>
    <div class="btn-row btn-row--center">{btn("Explore Features", LIVE + "buldiy-ai", "glow")}</div>
  </div>
</section>"""
    return hero + marquee + band + services + stats + crm + ai + cta_band(P)


def body_marketing(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--photo" data-theme="dark" aria-labelledby="hero-title">
  <div class="hero__bg">{photo(P, "agency-2", SZ_FULL, eager=True, cls="hero__img")}</div>
  <div class="hero__scrim" aria-hidden="true"></div>
  {glow([(RED, 0.30, "0%", "100%", "70%"), (VIOLET, 0.30, "100%", "0%", "70%")])}
  <div class="shell hero__content">
    <h1 id="hero-title" class="hero__h1">Build Your <span class="grad">Brand’s Future</span></h1>
    <p class="lead lead--white">Work with professional problem solvers who deliver fast results and support you around the clock.</p>
    <div class="hero__actions">{btn("Get in contact with us", "contact.html", "glow", "lg")}</div>
  </div>
</section>"""
    statement = f"""<section class="sec sec--dark" data-theme="dark" aria-labelledby="hub-title">
  {glow([(RED, 0.30, "100%", "50%", "60%")])}
  <div class="shell shell--narrow">
    <h2 id="hub-title" class="statement-title"><span class="grad">Reach More, Stress Less</span></h2>
    <p class="lit">Let Buldiy handle your social media and run your website so you can stay focused on running your business. We boost your visibility, strengthen your image, and help you reach your goals, without added stress.</p>
  </div>
</section>"""
    cards = [
        ("web-design.html", "web", "monitor", "c-web", "Web Design &amp; Development", "Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.", "design-work-2"),
        ("social-media.html", "social", "social", "c-social", "Social Media Management", "Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.", "phone-social-2"),
        ("photo-video.html", "photo", "camera", "c-photo", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", "camera-studio-2"),
    ]
    card_li = "".join(
        f'<li class="bento__item" data-reveal><a class="cell cell--light cell--link" href="{P}{href}" aria-labelledby="{cid}">'
        f'{ico(icon, tone)}<h3 id="{cid}">{name}</h3><p class="cell__text">{text}</p>'
        f'<figure class="cell__media">{photo(P, stem, SZ_CARD)}</figure>{arrow("cell__arrow")}</a></li>'
        for href, tone, icon, cid, name, text, stem in cards
    )
    services = f"""<section class="sec sec--fog" data-theme="light" aria-labelledby="services-title">
  <div class="shell">
    <div class="head" data-reveal><h2 id="services-title"><span class="grad">Services</span></h2></div>
    <ul class="bento bento--b3">{card_li}</ul>
  </div>
</section>"""
    marquee = marquee_html(items_big=["Web Design &amp; Development", "Social Media Management", "Photo &amp; Video Production"])
    band = f'<figure class="band-photo">{photo(P, "marketing", SZ_FULL, cls="band-photo__img")}</figure>'
    faq = f"""<section class="sec sec--light" data-theme="light" aria-labelledby="faq-title">
  <div class="shell faq">
    <div class="faq__head">
      <h2 id="faq-title">Marketing Services <span class="grad">101</span></h2>
      <div class="faq__cta">{btn("Get in contact with us", "contact.html", "solid", "", False)}</div>
    </div>
    {accordion(faq_items())}
  </div>
</section>"""
    return hero + statement + services + marquee + band + faq + cta_band(P)


def body_web(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--split" data-theme="dark" aria-labelledby="hero-title">
  {GRID}{glow([(BLUE, 0.55, "20%", "30%", "70%"), (VIOLET, 0.30, "80%", "10%", "50%"), (GREEN, 0.18, "70%", "90%", "45%")])}
  <div class="shell hero__grid">
    <div class="hero__text">
      <h1 id="hero-title" class="hero__h1">Web Design &amp; Development</h1>
      <p class="lead lead--white">We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.</p>
      <div class="hero__actions">{btn("Get in contact with us", "contact.html", "glow", "lg")}</div>
    </div>
    <figure class="select">
      {photo(P, "design-work-3", SZ_S1, eager=True)}
      <span class="select__h h--tl" aria-hidden="true"></span><span class="select__h h--tc" aria-hidden="true"></span><span class="select__h h--tr" aria-hidden="true"></span>
      <span class="select__h h--ml" aria-hidden="true"></span><span class="select__h h--mr" aria-hidden="true"></span>
      <span class="select__h h--bl" aria-hidden="true"></span><span class="select__h h--bc" aria-hidden="true"></span><span class="select__h h--br" aria-hidden="true"></span>
    </figure>
  </div>
</section>"""
    globe, server, mail = ico("globe", "web"), ico("server", "web"), ico("mail", "web")
    body = f"""<section class="sec sec--fog" data-theme="light" aria-labelledby="web-body-title">
  <div class="shell">
    <ul class="bento bento--b4">
      <li class="bento__item" data-reveal><article class="cell cell--light cell--lead">
        <p class="cell__lead">Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.</p>
        {btn("Get in contact with us", "contact.html", "solid", "", False)}
      </article></li>
      <li class="bento__item" data-reveal><article class="cell cell--light cell--photo">
        <figure class="cell__media cell__media--fill">{photo(P, "workspace-1", SZ_CARD)}</figure>
      </article></li>
      <li class="bento__item" data-reveal><article class="cell cell--dark cell--glow">
        {glow([(BLUE, 0.45, "15%", "20%", "70%"), (VIOLET, 0.30, "85%", "90%", "60%")])}
        <p class="cell__lead cell__lead--on-dark">We offer seamless domain registration, transfer, and management services, ensuring your digital real estate is always protected, active, and perfectly routed.</p>
      </article></li>
      <li class="bento__item" data-reveal><article class="cell cell--light">
        <div class="ico-row">{globe}{server}{mail}</div>
        <p class="cell__h3ish">Includes domain name management, hosting and email services.</p>
      </article></li>
    </ul>
    <article class="qa cell cell--light" data-reveal>
      <h2 class="qa__q">Do you design and develop websites/funnels?</h2>
      <p class="qa__a">Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads.</p>
    </article>
  </div>
</section>"""
    band = f'<figure class="band-photo">{photo(P, "abstract-tech-2", SZ_FULL, cls="band-photo__img")}</figure>'
    return hero + body + band + cta_band(P, "web-design")


def body_social(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--centre" data-theme="dark" aria-labelledby="hero-title">
  {GRID}{glow([(RED, 0.45, "80%", "20%", "60%"), (ROSE, 0.35, "20%", "80%", "60%"), (VIOLET, 0.30, "50%", "50%", "50%")])}
  <div class="shell hero__centre">
    <h1 id="hero-title" class="hero__h1">Social Media <span class="grad">Management</span></h1>
    <p class="lead lead--white">We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.</p>
    <div class="hero__actions">{btn("Get in contact with us", "contact.html", "glow", "lg")}</div>
    <div class="fan">
      <figure class="fan__card fan__card--l">{photo(P, "phone-social-3", SZ_FAN, cls="")}</figure>
      <figure class="fan__card fan__card--c">{photo(P, "phone-social-4", SZ_FAN, eager=True)}</figure>
      <figure class="fan__card fan__card--r">{photo(P, "creative-team-2", SZ_FAN)}</figure>
    </div>
  </div>
</section>"""
    marquee = marquee_html(items_big=["Facebook", "Instagram", "TikTok"])
    statement = f"""<section class="sec sec--dark" data-theme="dark" aria-labelledby="social-statement">
  {glow([(ROSE, 0.30, "0%", "50%", "60%")])}
  <div class="shell shell--narrow stmt-centre">
    <p id="social-statement" class="lit">Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.</p>
    <div class="stmt-cta">{btn("Get in contact with us", "contact.html", "white", "")}</div>
  </div>
</section>"""
    qa = f"""<section class="sec sec--fog" data-theme="light">
  <div class="shell qa-split">
    <figure class="qa-split__media">{photo(P, "agency-3", SZ_QA)}</figure>
    <article class="qa cell cell--light" data-reveal>
      <h2 class="qa__q">How can social media management services help my business?</h2>
      <p class="qa__a">Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively.</p>
    </article>
  </div>
</section>"""
    return hero + marquee + statement + qa + cta_band(P, "social-media")


# Buldiy's own photos, live order (gallery-01 = chicken sign, then marketing-01, -02, -03, -05 to -15).
# Tuple: file stem, alt text, 800 file width, 800 file height, 1600 file width, 1600 file height.
# To drop a photo, delete its entry and its two files; the other stems keep their names.
GALLERY_PHOTOS = [
    ("gallery-01", "A lit oval shop sign in red and yellow on a wooden shelf, beside a framed picture and a plant.", 800, 599, 1600, 1198),
    ("gallery-02", "Three cocktails in pink, pale green and amber, with orange slices, on a dark surface.", 800, 1201, 1066, 1600),
    ("gallery-03", "A hand pours a red drink through a strainer into a glass with a red-sugared rim, on a dark bar counter.", 800, 1000, 1122, 1402),
    ("gallery-04", "Two hands hold black pans of roast poultry pieces with herbs, beside an orange bowl on a dark background.", 800, 1201, 1066, 1600),
    ("gallery-05", "A warm restaurant interior with wooden chairs, a set table, string lights, a plant and a black patio heater in the foreground.", 800, 1068, 1198, 1600),
    ("gallery-06", "A white cup of latte with leaf-pattern foam beside a dessert, on a wooden table.", 800, 1201, 1066, 1600),
    ("gallery-07", "A hand sets a plate of roast poultry pieces with brown sauce, red pepper strips and herbs on a dark background.", 800, 1201, 1066, 1600),
    ("gallery-08", "A dark mannequin in a white lace dress beside a cluster of white flowers in daylight.", 800, 1201, 1066, 1600),
    ("gallery-09", "A slice of layered cake with red crumb and an orange garnish, beside a latte with leaf-pattern foam.", 800, 1067, 1200, 1600),
    ("gallery-10", "A long outdoor restaurant table set with plates, glasses and cutlery, with a table card showing the number 56.", 800, 1201, 1066, 1600),
    ("gallery-11", "A bar with backlit shelves of bottles, a lit pendant lamp and a beer tap tower in the foreground.", 800, 1201, 1066, 1600),
    ("gallery-12", "A plate of seared meat under brown sauce, with mashed potato and sauteed vegetable strips.", 800, 1000, 1122, 1402),
    ("gallery-13", "A hand resting on a laptop beside a clear dome-lidded cup with a straw and a milky drink.", 800, 1425, 898, 1600),
    ("gallery-14", "A wrapped street-food roll in white paper on a printed sheet, with blurred meat cones behind.", 800, 1201, 1066, 1600),
    ("gallery-15", "A hand holding a phone over a white cup of latte on a dark counter, with a blurred carton behind.", 800, 1201, 1066, 1600),
]


def gallery_section(c):
    P = c["P"]
    items = []
    for i, (stem, alt, w8, h8, w16, h16) in enumerate(GALLERY_PHOTOS):
        base = f"{P}images/gallery/{stem}"
        items.append(
            f'<li data-reveal style="--i: {i % 4}"><a class="gallery__link" href="{base}-1600.webp">'
            f'<img src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp {w16}w" '
            f'sizes="{SZ_GAL}" width="{w8}" height="{h8}" '
            f'loading="lazy" decoding="async" alt="{alt}"></a></li>'
        )
    return (
        '<section class="sec sec--dark gallery-sec" data-theme="dark" aria-labelledby="gallery-title">\n'
        f'  {glow([(VIOLET, 0.30, "50%", "0%", "80%")])}\n'
        '  <div class="shell">\n'
        '    <div class="head head--center" data-reveal>\n'
        '      <h2 id="gallery-title">Professional Photos, <span class="grad">Lasting Impressions</span></h2>\n'
        '      <p class="lead lead--mist">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>\n'
        '    </div>\n'
        '    <ul class="gallery" data-gallery>' + "".join(items) + "</ul>\n"
        '  </div>\n'
        '</section>\n'
    )


def body_photo(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--photo hero--viewfinder" data-theme="dark" aria-labelledby="hero-title">
  <div class="hero__bg">{photo(P, "camera-studio-3", SZ_FULL, eager=True, cls="hero__img")}</div>
  <div class="hero__scrim hero__scrim--c" aria-hidden="true"></div>
  {glow([(VIOLET, 0.30, "50%", "0%", "80%"), (VTONE, 0.30, "10%", "90%", "50%"), (BLUE, 0.25, "90%", "80%", "50%")])}
  <div class="vf" aria-hidden="true"><span class="vf__c vf__tl"></span><span class="vf__c vf__tr"></span><span class="vf__c vf__bl"></span><span class="vf__c vf__br"></span><span class="vf__rec"></span></div>
  <div class="shell hero__centre hero__content">
    <h1 id="hero-title" class="hero__h1">Photo &amp; Video <span class="grad">Production</span></h1>
    <p class="lead lead--white">We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.</p>
    <div class="hero__actions">{btn("Get in contact with us", "contact.html", "glow", "lg")}</div>
  </div>
</section>"""
    return hero + gallery_section(c) + cta_band(P, "photo-video")


def body_crm(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--centre" data-theme="dark" aria-labelledby="hero-title">
  {GRID}{glow([(BLUE, 0.45, "30%", "0%", "70%"), (VIOLET, 0.35, "90%", "60%", "60%")])}
  <div class="shell hero__centre">
    <h1 id="hero-title" class="hero__h1">Everything in <span class="grad">One Place</span></h1>
    <p class="lead lead--white">Access your full suite of tools to build, launch, and scale your marketing.</p>
    <div class="hero__actions">{btn("View Pricing", "#pricing", "glow", "lg")}</div>
    <figure class="screen" data-screen>{photo(P, "crm", SZ_CSCREEN, eager=True)}</figure>
  </div>
</section>"""
    tags_row = marquee_html(items_tags=[
        "See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines",
        "Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees",
        "Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes",
        "Custom Calendars", "Communities", "Drag &amp; Drop emails",
        "Payments", "Inventory management", "Client billing", "Invoicing tools",
        "Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard",
    ]).replace('class="marquee"', 'class="marquee marquee--tags-only"')
    steps = [
        ("1", "CRM System", "Organize. Track. Connect.", "Track New Leads, In Progress setups, and Closed accounts. Keep your entire sales pipeline visible at a glance with interactive drag-and-drop boards.", "agency-4"),
        ("2", "Automations", "Automate. Simplify. Scale.", "Visually map out complex workflows with AI Automator. Trigger marketing actions, send welcome series, and automatically move contacts to hot leads without lifting a finger.", "abstract-tech-3"),
        ("3", "Ecommerce", "Sell. Manage. Grow.", "Handle product variations, specifications, and dynamic pricing with ease. Show detailed specifications, automatically calculate VAT, and seamlessly guide customers to checkout.", "creative-team-4"),
        ("4", "Scheduling", "Book. Sync. Meet.", "Organize your team's schedule, block deep work sessions, and manage client meetings in an intuitive calendar view. Let the autonomous scheduler handle the heavy lifting.", "design-work-4"),
        ("5", "Financials", "Bill. Collect. Expand.", "Keep a steady pulse on your business financials. Track total revenue in real-time, view live sales notifications, and watch your balance climb with every new closure.", "cyprus-3"),
    ]
    stage = "".join(
        f'<figure class="story__fig{" is-active" if i == 0 else ""}">{photo(P, stem, SZ_S1)}</figure>'
        for i, (_, _, _, _, stem) in enumerate(steps)
    )
    step_li = "".join(
        f'<li class="story__step{" is-active" if i == 0 else ""}">'
        f'<figure class="story__figure">{photo(P, stem, SZ_S1)}</figure>'
        f'<p class="story__num" aria-hidden="true">{num}</p>'
        f'<p class="pill pill--light">{label}</p>'
        f'<h3 class="story__title">{title}</h3>'
        f'<p class="story__text">{text}</p></li>'
        for i, (num, label, title, text, stem) in enumerate(steps)
    )
    manage = f"""<section class="sec sec--light" data-theme="light" aria-labelledby="manage-title">
  <div class="shell">
    <div class="head head--split" data-reveal>
      <div class="head__main"><h2 id="manage-title">Manage Clients, Bookings, <span class="grad">And Sales Effortlessly</span></h2></div>
      <p class="lead">Run your business from one powerful platform designed to keep everything organized and accessible. Our software helps you manage clients, track bookings, monitor sales, and stay in control of your daily operations with ease.</p>
    </div>
    <div class="story" data-story>
      <div class="story__stage" aria-hidden="true">{stage}</div>
      <ol class="story__steps">{step_li}</ol>
    </div>
    <div class="btn-row btn-row--center">{btn("View Pricing", "#pricing", "solid", "", False)}</div>
  </div>
</section>"""

    inc = [
        ("Lead &amp; Contact Management", "people", "Organize all your leads and customers in one unified database with rich profiles, activity history, and custom tags."),
        ("Pipeline Tracking", "columns", "Visualize your sales process with customizable drag-and-drop kanban boards to close deals faster."),
        ("Automated Workflows", "zap", "Put your follow-ups on autopilot. Create triggers that send emails, texts, and internal notifications automatically."),
        ("Unified Inbox", "inbox", "Manage SMS, emails, social media DMs, and webchat conversations from a single, centralized dashboard."),
        ("Advanced Reporting", "chart", "Gain insights into your team's performance, conversion rates, and revenue projections with real-time analytics."),
    ]
    inc_li = "".join(
        f'<li class="bento__item" data-reveal><article class="cell cell--light">{ico(icon)}<h3>{t}</h3><p class="cell__text">{x}</p></article></li>'
        for t, icon, x in inc
    )
    inc_li += (
        '<li class="bento__item" data-reveal><article class="cell cell--dark cell--glow cell--support">'
        + glow([(BLUE, 0.40, "0%", "100%", "70%"), (VIOLET, 0.35, "100%", "0%", "60%")])
        + '<div class="cell__support"><p class="cell__num" aria-hidden="true">24/7</p>'
        '<div><h3>24/7 Priority Support</h3><p class="cell__text">Our dedicated support team is available around the clock to help you troubleshoot issues and optimize your setup.</p></div></div>'
        "</article></li>"
    )
    included = f"""<section class="sec sec--fog" data-theme="light" aria-labelledby="inc-title">
  <div class="shell">
    <div class="head head--center" data-reveal>
      <p class="pill pill--light">Our Solutions</p>
      <h2 id="inc-title">Everything Included <span class="grad">With Your CRM</span></h2>
      <p class="lead">We prioritize your growth by delivering robust CRM solutions tailored to your business needs. Close deals faster, automate tedious tasks, and keep track of your pipelines with ease.</p>
    </div>
    <ul class="bento bento--b6x">{inc_li}</ul>
  </div>
</section>"""

    def plan(pid, name, desc, eur_m, usd_m, eur_y, usd_y, shown, url, feats, featured=False):
        cls = "plan plan--featured" if featured else "plan"
        feat_lis = "".join(f'<li>{svg("check", "plan__check")}<span>{f}</span></li>' for f in feats)
        btn_cls = "btn btn--glow plan__btn" if featured else "btn btn--ghost plan__btn"
        return (
            f'<li class="plan-li" data-reveal><article class="{cls}" aria-labelledby="{pid}">'
            f'<h3 class="plan__name" id="{pid}">{name}</h3>'
            f'<p class="plan__desc">{desc}</p>'
            '<p class="plan__trial"><span class="plan__dot" aria-hidden="true"></span>7-Days Free Trial</p>'
            '<div class="plan__rule" aria-hidden="true"></div>'
            '<p class="plan__price"><span class="plan__cur" data-symbol>€</span>'
            f'<span class="plan__amt" data-price data-eur-m="{eur_m}" data-usd-m="{usd_m}" '
            f'data-eur-y="{eur_y}" data-usd-y="{usd_y}">{shown}</span>'
            '<span class="plan__period" data-period>/month</span></p>'
            f'<a class="{btn_cls}" href="{url}">START FREE TRIAL</a>'
            '<ul class="plan__users">'
            f'<li>{svg("user")}<span>Users: Unlimited</span></li>'
            f'<li>{svg("users")}<span>Contacts: Unlimited</span></li>'
            "</ul>"
            f'<ul class="plan__list">{feat_lis}</ul>'
            "</article></li>"
        )

    toggles = """<div class="toggles">
  <div class="toggle-group" role="group" aria-label="Currency">
    <button class="toggle-btn" type="button" data-currency="eur" aria-pressed="true">€ EUR</button>
    <button class="toggle-btn" type="button" data-currency="usd" aria-pressed="false">$ USD</button>
  </div>
  <div class="toggle-group" role="group" aria-label="Billing period">
    <button class="toggle-btn" type="button" data-billing="m" aria-pressed="true">Monthly</button>
    <button class="toggle-btn" type="button" data-billing="y" aria-pressed="false">Yearly <span class="toggle-tag">2 MONTHS FREE</span></button>
  </div>
</div>"""
    plans = (
        '<ul class="plans">'
        + plan("plan-starter", "Starter", "Best for Small Teams &amp; Solo Entrepreneurs", "59.50", "65.50", "595", "655", "59.50",
               "https://buldiymarketing.com/starter-plan-checkout",
               ["Unlimited Pipelines &amp; Smart Lists", "Calendar &amp; Scheduling", "Email Marketing Campaigns", "Includes €10 credit per month"])
        + plan("plan-pro", "Pro", "For Growing Businesses &amp; Scaling Teams", "119", "131", "1190", "1310", "119",
               "https://buldiymarketing.com/pro-plan-checkout",
               ["Everything in Starter", "Automations &amp; Reporting", "Reputation Management", "Includes €20 credit per month"], featured=True)
        + plan("plan-scale", "Scale", "Ultimate Plan for Large Teams &amp; Agencies", "297.50", "327.50", "2975", "3275", "297.50",
               "https://buldiymarketing.com/scale-plan-checkout",
               ["Everything in Pro", "Unified Conversations", "Social Integrations", "Includes €30 credit per month"])
        + "</ul>"
    )
    pricing = f"""<section class="sec sec--dark pricing" id="pricing" data-theme="dark" aria-labelledby="pricing-title">
  {glow([(BLUE, 0.45, "30%", "0%", "70%"), (VIOLET, 0.35, "90%", "60%", "60%")])}
  <div class="shell">
    <div class="head head--center" data-reveal>
      <p class="pill">Pricing</p>
      <h2 id="pricing-title">Simple Pricing, <span class="grad">For All</span></h2>
    </div>
    {toggles}
    <p class="pricing-note">All monthly users can get 2 months off by paying yearly, contact your account manager. (Only for existing users*). If you are just starting out, please proceed with a monthly plan and then you can switch to yearly if you want and get 2 months discount.</p>
    <p class="visually-hidden" id="pricing-status" aria-live="polite"></p>
    {plans}
  </div>
</section>"""

    app = f"""<section class="sec sec--light" data-theme="light" aria-labelledby="app-title">
  <div class="shell shell--narrow">
    <div class="head head--center" data-reveal>
      <p class="pill pill--light">Mobile Productivity</p>
      <h2 id="app-title">Your All-In-One <span class="grad">Mobile Lead Management App</span></h2>
      <p class="lead">Buldiy Marketing gives you a powerful mobile Lead Connector that keeps everything you need on the go. Make calls, send messages, manage conversations, and stay connected with clients from one simple interface. View bookings, track form submissions, and keep your workflow running smoothly wherever you are.</p>
      <p class="lead">Stay on top of your pipeline with built-in email and SMS tools for fast, professional outreach. Every lead is organized in a clean dashboard so you can instantly see who needs attention. Buldiy Marketing’s mobile app makes managing your business easier and more effective anytime, anywhere.</p>
      <div class="btn-row btn-row--center">
        {btn("Download on the App Store", "https://apps.apple.com/us/app/lead-connector/id1564302502", "solid", "", False)}
        {btn("GET IT ON Google Play", "https://play.google.com/store/apps/details?id=com.LeadConnector", "ghost", "", False)}
      </div>
    </div>
  </div>
</section>"""
    return hero + tags_row + manage + included + pricing + app


def body_contact(c):
    P = c["P"]
    hero = f"""<section class="sec sec--dark hero hero--photo hero--contact" data-theme="dark" aria-labelledby="hero-title">
  <div class="hero__bg">{photo(P, "cyprus-1", SZ_FULL, eager=True, cls="hero__img")}</div>
  <div class="hero__scrim" aria-hidden="true"></div>
  {glow([(VIOLET, 0.30, "50%", "120%", "90%"), (BLUE, 0.30, "0%", "0%", "60%")])}
  <div class="shell hero__content">
    <h1 id="hero-title" class="hero__h1">We’re Ready <span class="grad">To Help You</span></h1>
    <p class="lead lead--white">Have a question or idea? Reach out, our team’s ready to listen.</p>
  </div>
</section>"""
    rows = [
        ("tel:+35722522303", "phone", "+357 22 522303 (CY)"),
        ("tel:+18622420873", "phone", "+1 (862) 242-0873 (US)"),
        ("mailto:admin@buldiymarketing.com", "mail", "admin@buldiymarketing.com"),
        ("mailto:info@buldiy.com", "mail", "info@buldiy.com"),
    ]
    rows_html = "".join(
        f'<li><a class="row" href="{href}"><span class="row__ico" aria-hidden="true">{svg(icon)}</span>'
        f'<span class="row__text">{label}</span>{arrow("row__arrow")}</a></li>'
        for href, icon, label in rows
    )
    info = f"""<section class="sec sec--light" data-theme="light" aria-labelledby="here-title">
  <div class="shell contact-grid">
    <div class="contact-grid__intro" data-reveal>
      <h2 id="here-title">We’re Here to Help</h2>
      <h3 class="contact-grid__h3">Get in Touch with Us Today</h3>
      <p class="lead">Quick, friendly support - always ready to help!</p>
      <p class="lead">For marketing clients, please call any of your group (Viber or WhatsApp) members, or simply call us at <a href="tel:+35722522303">+357 22 522303</a>. For software support, you can always call our CY or US phone number to reach out to us.</p>
      <div class="btn-row">{btn("Get in contact with us", LIVE_CONTACT, "glow", "lg")}</div>
    </div>
    <div class="contact-grid__info" data-reveal>
      <h3 class="contact-info-title">Contact Info</h3>
      <ul class="rows">{rows_html}</ul>
    </div>
    <div class="cell cell--dark cell--glow contact-note" data-reveal>
      {glow([(VIOLET, 0.40, "50%", "120%", "90%"), (BLUE, 0.35, "0%", "0%", "60%")])}
      <div class="contact-note__body">
        <span class="ico ico--dark" aria-hidden="true">{svg("map-pin")}</span>
        <p class="statement">Our main office is located in Nicosia, where our core team collaborates and manages daily operations.</p>
      </div>
    </div>
  </div>
</section>"""
    return hero + info


def body_404(c):
    P = c["P"]
    items = [
        (P, "Home"),
        (P + "marketing.html", "Marketing"),
        (P + "web-design.html", "Web Design &amp; Development"),
        (P + "social-media.html", "Social Media Management"),
        (P + "photo-video.html", "Photo &amp; Video Production"),
        (P + "crm.html", "CRM"),
        (P + "contact.html", "Contact"),
    ]
    lis = "".join(f'<li><a class="chip chip--dark" href="{href}">{label}</a></li>' for href, label in items)
    return f"""<section class="sec sec--dark notfound" data-theme="dark" aria-labelledby="nf-title">
  {GRID}{glow([(BLUE, 0.45, "15%", "25%", "55%"), (VIOLET, 0.40, "60%", "60%", "65%"), (RED, 0.35, "90%", "20%", "45%")])}
  <div class="shell notfound__inner">
    <p class="notfound__code" aria-hidden="true">404</p>
    <h1 id="nf-title" class="notfound__title">Page not found</h1>
    <nav aria-label="Pages"><ul class="chips">{lis}</ul></nav>
  </div>
</section>"""


# (file, active, title, description, body function, og image stem)
PAGES = [
    ("index.html", "home", "Buldiy Marketing | Powerful Software. Proven Marketing. Real Growth.",
     "Powerful Software. Proven Marketing. Real Growth. Operating and supporting clients across 25+ countries.",
     body_home, "agency-1"),
    ("marketing.html", "marketing", "Marketing | Buldiy Marketing",
     "Work with professional problem solvers who deliver fast results and support you around the clock.",
     body_marketing, "agency-2"),
    ("crm.html", "crm", "CRM | Buldiy Marketing",
     "Access your full suite of tools to build, launch, and scale your marketing.",
     body_crm, "crm"),
    ("web-design.html", "web-design", "Web Design &amp; Development | Buldiy Marketing",
     "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.",
     body_web, "design-work-3"),
    ("social-media.html", "social-media", "Social Media Management | Buldiy Marketing",
     "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.",
     body_social, "phone-social-4"),
    ("photo-video.html", "photo-video", "Photo &amp; Video Production | Buldiy Marketing",
     "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.",
     body_photo, "camera-studio-3"),
    ("contact.html", "contact", "Contact | Buldiy Marketing",
     "Have a question or idea? Reach out, our team’s ready to listen.",
     body_contact, "cyprus-1"),
]


# ---------- stylesheet: readable source in tools/site.src.css, minified into css/site.css ----------

CSS_SRC = os.path.join(OUT, "tools", "site.src.css")
CSS_OUT = os.path.join(OUT, "css", "site.css")
JS_OUT = os.path.join(OUT, "js", "site.js")


def minify_css(src, corpus):
    """Strip comments and spaces; drop selectors whose class names appear nowhere in the HTML or JS."""
    css = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,:])\s*", r"\1", css)
    css = re.sub(r"-webkit-background-clip:text;", "", css)
    css = css.replace(";}", "}")

    def live(sel):
        return all(c in corpus for c in re.findall(r"\.([A-Za-z_][\w-]*)", sel))

    rule = re.compile(r"([^{}]+)\{([^{}]*)\}")

    def fix(m):
        sels = [x.strip() for x in m.group(1).split(",")]
        keep = [x for x in sels if live(x)]
        if not keep:
            return ""
        return ",".join(keep) + "{" + m.group(2) + "}"

    prev = None
    while prev != css:
        prev = css
        css = rule.sub(fix, css)
        css = re.sub(r"@(?:media|supports)[^{}]*\{\}", "", css)
    return css


def build_assets(html_blobs):
    with open(JS_OUT, encoding="utf-8") as f:
        js = f.read()
    corpus = set(re.findall(r"[A-Za-z_][\w-]*", js + "".join(html_blobs)))
    with open(CSS_SRC, encoding="utf-8") as f:
        src = f.read()
    header = "/* site.css - " + VER + " - " + DATE + " */\n"
    write(CSS_OUT, header + minify_css(src, corpus).rstrip() + "\n")
    print("wrote css/site.css")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    blobs = []
    for file, active, title, desc, body_fn, stem in PAGES:
        c = ctx(file, active)
        html = page(c, title, desc, body_fn(c), stem, canonical=canon(file), band=(file != "crm.html" and file != "contact.html"))
        blobs.append(html)
        write(os.path.join(OUT, file), html)
        print("wrote", file)

    c404 = ctx("404.html", None, absolute=True)
    html404 = page(c404, "Page not found | Buldiy Marketing", "", body_404(c404), "agency-4", canonical=None, noindex=True, band=False)
    blobs.append(html404)
    write(os.path.join(OUT, "404.html"), html404)
    print("wrote 404.html")
    build_assets(blobs)

    urls = [SITE] + [SITE + p[0] for p in PAGES[1:]]
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f"<!-- sitemap.xml - {VER} - {DATE} -->\n"
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)
        + "</urlset>\n"
    )
    write(os.path.join(OUT, "sitemap.xml"), sitemap)
    write(
        os.path.join(OUT, "robots.txt"),
        f"# robots.txt - {VER} - {DATE}\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n",
    )
    write(os.path.join(OUT, ".nojekyll"), "")
    print("wrote sitemap.xml, robots.txt, .nojekyll")


if __name__ == "__main__":
    main()
