# build.py - v3.1.0 - 2026-12-17
import os
import re

OUT = "C:/Buldiy/buldiy-website"
VER = "v3.1.0"
DATE = "2026-12-17"
SITE = "https://abdulhadi089.github.io/buldiy-website/"
SITE_NAME = "Buldiy Marketing"
LIVE = "https://buldiymarketing.com/"
LIVE_CONTACT = LIVE + "contact"  # the live GHL form. Only contact.html links here.
LOGIN = "https://app.buldiymarketing.com/"
INSTA = "https://www.instagram.com/buldiy.ltd/"
FONT_URL = ("https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,600..800"
            "&amp;family=Inter:wght@400..700&amp;display=swap")
LOGO_ALT = "Buldiy Logo"

ICONS = {
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "chev-right": '<path d="M9 6l6 6-6 6"/>',
    "check": '<polyline points="20 6 9 17 4 12"/>',
    "burger": '<line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/>',
    "close": '<line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/>',
    "chev-left": '<path d="M15 6l-6 6 6 6"/>',
    "user": '<path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>',
    "users": '<path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mail": '<path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "server": '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/>',
    "zap": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
    "branch": '<circle cx="6" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="8" r="2"/><path d="M6 8v8"/><path d="M18 10c0 4-6 3-12 6"/>',
    "refresh": '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/>',
    "coin": '<circle cx="12" cy="12" r="9"/><path d="M15 9.5a3.5 3.5 0 1 0 0 5"/><path d="M8 11h5M8 13h5"/>',
    "instagram": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.5" cy="6.5" r="1.1" fill="currentColor" stroke="none"/>',
}
FILLED = {"user", "users"}

# Buldiy's own photos, live order (gallery-01 = chicken sign, then marketing-01, -02, -03, -05 to -15).
# Tuple: file stem, alt text, 800 file width, 800 file height, 1600 file width, 1600 file height.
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
GAL = {g[0]: g for g in GALLERY_PHOTOS}

SZ_HERO_PHOTO = "(min-width: 1024px) 560px, calc(100vw - 2.5rem)"
SZ_STMT_PHOTO = "(min-width: 1024px) 460px, calc(100vw - 2.5rem)"
SZ_SHEET = "(min-width: 1280px) 25vw, (min-width: 768px) 34vw, 50vw"
SZ_MKT_SHEET = "(min-width: 1024px) 200px, 33vw"

SERVICES = [
    ("web-design.html", "Web Design &amp; Development", "web-design"),
    ("social-media.html", "Social Media Management", "social-media"),
    ("photo-video.html", "Photo &amp; Video Production", "photo-video"),
    ("marketing.html", "Marketing", "marketing"),
]


def svg(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    attrs = 'viewBox="0 0 24 24" aria-hidden="true" focusable="false"'
    if name in FILLED:
        return f'<svg{c} {attrs} fill="currentColor">{ICONS[name]}</svg>'
    return (f'<svg{c} {attrs} fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def tile(name, cls=""):
    c = f" {cls}" if cls else ""
    return f'<span class="tile{c}" aria-hidden="true">{svg(name)}</span>'


def cur(active, key):
    return ' aria-current="page"' if active == key else ""


def btn(label, href, kind="primary", size="", extra=""):
    s = f" btn--{size}" if size else ""
    return f'<a class="btn btn--{kind}{s}" href="{href}"{extra}>{label}</a>'


def link(label, href):
    return f'<a class="link" href="{href}">{label}</a>'


def logo_img(P, alt, cls="window__logo", size=400, lazy=False):
    c = f' class="{cls}"' if cls else ""
    ld = ' loading="lazy"' if lazy else ""
    # 120 px derivative of the 400 px master; every use is displayed at 48 px or less.
    return (f'<img{c} src="{P}images/brand/logo-buldiy-120.webp" width="120" height="120" '
            f'alt="{alt}" decoding="async"{ld}>')


def stock(P, stem, sizes, eager=False, cls=""):
    # Stock mood photo: alt="" (decorative). Whole 3:2 frame, no crop.
    base = f"{P}images/photos/{stem}"
    c = f' class="{cls}"' if cls else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img{c} src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w" '
            f'sizes="{sizes}" width="1600" height="1067" alt="" decoding="async" {load}>')


# ---------- shared header and footer ----------

def header(c):
    P, act = c["P"], c["active"]
    svc_on = act in ("web-design", "social-media", "photo-video", "marketing")
    rows = "".join(
        f'<a class="svc-menu__row" href="{P}{href}"{cur(act, key)}>{label}</a>'
        for href, label, key in SERVICES[:3]
    )
    rows += '<div class="svc-menu__rule" aria-hidden="true"></div>'
    rows += f'<a class="svc-menu__row" href="{P}{SERVICES[3][0]}"{cur(act, "marketing")}>Marketing</a>'
    menu = f'<div class="svc-menu" id="svc-menu">{rows}</div>'
    trig_cls = "hdr__link hdr__trigger" + (" is-current" if svc_on else "")
    crm_cls = "hdr__link" + (" is-current" if act == "crm" else "")
    return f"""<header class="hdr">
  <div class="shell hdr__bar">
    <a class="hdr__logo" href="{P}index.html">{logo_img(P, LOGO_ALT, cls="", size=400)}</a>
    <nav class="hdr__nav" id="site-nav" aria-label="Main">
      <ul class="hdr__list">
        <li class="hdr__item hdr__item--svc">
          <button class="{trig_cls}" id="svc-trigger" type="button" aria-expanded="false" aria-controls="svc-menu">Services{svg("chev", "hdr__chev")}</button>
          {menu}
        </li>
        <li class="hdr__item"><a class="{crm_cls}" href="{P}crm.html"{cur(act, "crm")}>CRM</a></li>
        <li class="hdr__item"><a class="hdr__link" href="{LIVE}buldiy-ai">Buldiy AI</a></li>
        <li class="hdr__item"><a class="hdr__link" href="{LIVE}careers">Careers</a></li>
        <li class="hdr__item hdr__item--login"><a class="hdr__link hdr__login" href="{LOGIN}">Login</a></li>
      </ul>
    </nav>
    <a class="btn btn--primary btn--sm hdr__cta" href="{P}contact.html">Contact</a>
    <button class="hdr__toggle" id="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">{svg("burger", "i-open")}{svg("close", "i-close")}</button>
  </div>
</header>"""


def footer(c):
    P = c["P"]
    return f"""<footer class="ftr">
  <div class="shell ftr__top">
    <div class="ftr__brand">
      <a class="ftr__logo" href="{P}index.html">{logo_img(P, LOGO_ALT, cls="", size=400, lazy=True)}</a>
      <div class="ftr__badges">
        <a class="ftr__insta" href="{INSTA}" target="_blank" rel="noopener noreferrer" aria-label="Instagram">{svg("instagram")}</a>
        <span class="ftr__gdpr"><img src="{P}images/brand/gdpr-badge.webp" width="123" height="36" alt="GDPR Friendly Tools" loading="lazy" decoding="async"></span>
      </div>
    </div>
    <nav class="ftr__col ftr__col--company" aria-labelledby="f-company">
      <h2 id="f-company">Company</h2>
      <ul class="ftr__list">
        <li><a href="{P}index.html">Home</a></li>
        <li><a href="{LIVE}careers">Careers</a></li>
        <li><a href="{P}contact.html">Contact</a></li>
      </ul>
    </nav>
    <nav class="ftr__col ftr__col--partner" aria-labelledby="f-partner">
      <h2 id="f-partner">Partner With Us</h2>
      <ul class="ftr__list">
        <li><a href="{LOGIN}">Login</a></li>
        <li><a href="{LIVE}become-an-affiliate">Become An Affiliate</a></li>
        <li><a href="{LIVE}affiliate-terms">Affiliate Legal Terms</a></li>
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
    <nav class="ftr__col ftr__col--contact" aria-labelledby="f-contact">
      <h2 id="f-contact">Contact Info</h2>
      <ul class="ftr__list">
        <li><a href="tel:+35722522303">+357 22 522303 (CY)</a></li>
        <li><a href="tel:+18622420873">+1 (862) 242-0873 (US)</a></li>
        <li><a href="mailto:admin@buldiymarketing.com">admin@<wbr>buldiymarketing<wbr>.com</a></li>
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
</footer>"""


# ---------- shared blocks ----------

def cta_block(P, current=None):
    nav = ""
    if current is not None:
        lis = "".join(
            f'<li><a class="svc-nav__link" href="{P}{href}"{cur(current, key)}>{label}</a></li>'
            for href, label, key in SERVICES
        )
        nav = f'<nav class="svc-nav" aria-label="Services"><ul class="svc-nav__list">{lis}</ul></nav>'
    return f"""<section class="sec cta" aria-labelledby="cta-title">
  <div class="shell">
    <div class="cta__block">
      <div class="cta__grid">
        <div class="cta__main">
          <p class="cta__line">Smart strategy. Strong results.</p>
          <h2 class="cta__title" id="cta-title">Ready to Elevate Your Marketing?</h2>
          <p class="cta__body">Start growing your brand with targeted strategy, polished content, and marketing that actually delivers.</p>
        </div>
        <div class="cta__aside">
          {btn("Get in contact with us", P + "contact.html", "white", "lg")}
          <p class="cta__sub">Tell us what you are working on.</p>
        </div>
      </div>
    </div>
    {nav}
  </div>
</section>"""


def board(P, demo=False, lazy=False):
    def deal(i, name, sub):
        return (f'<li><div class="deal" id="deal-{i}"><span class="deal__name">{name}</span>'
                f'<span class="deal__sub">{sub}</span></div></li>')
    cols = [
        ("new", "New Leads", deal(1, "Skyline Real Estate", "Facebook Lead Gen")),
        ("progress", "In Progress", deal(2, "Smile Dental Clinic", "CRM Automation Setup")),
        ("closed", "Closed", deal(3, "Peak Performance Gym", "SMM &amp; Web Design")),
    ]
    col_html = "".join(
        f'<div class="board__col" data-stage="{key}" role="group" aria-labelledby="st-{key}">'
        f'<p class="board__head" id="st-{key}"><span class="board__dot" aria-hidden="true"></span>{label}</p>'
        f'<ul class="board__list">{items}</ul></div>'
        for key, label, items in cols
    )
    return (
        f'<div class="window board" data-board{" data-board-demo" if demo else ""}>'
        f'<div class="window__bar">{logo_img(P, "Buldiy Logo", lazy=lazy)}<p class="chip-stage">AI Autopilot</p></div>'
        f'<div class="window__body board__cols">{col_html}</div>'
        '<p class="visually-hidden" aria-live="polite" data-board-status></p>'
        "</div>"
    )


def win(bar, body, cls="", mock=False, foot=""):
    ah = ' aria-hidden="true"' if mock else ""
    return (f'<div class="window{cls}"{ah}><div class="window__bar">{bar}</div>'
            f'<div class="window__body">{body}</div>{foot}</div>')


def ledger(P, rows, key):
    out = []
    for i, (href, name, text) in enumerate(rows):
        n = f"{key}-{i}"
        out.append(
            f'<li><a class="ledger__row" href="{P}{href}" aria-labelledby="{n}-t" aria-describedby="{n}-d">'
            f'<h3 class="ledger__name" id="{n}-t">{name}</h3>'
            f'<p class="ledger__text" id="{n}-d">{text}</p></a></li>'
        )
    return '<ul class="ledger">' + "".join(out) + "</ul>"


def spec(items, cls=""):
    parts = []
    for title, body in items:
        if isinstance(body, list):
            inner = '<ul class="spec__list">' + "".join(f"<li>{x}</li>" for x in body) + "</ul>"
        else:
            inner = f'<p class="spec__text">{body}</p>'
        parts.append(f'<div class="spec__item"><h3>{title}</h3>{inner}</div>')
    return f'<div class="spec{" " + cls if cls else ""}">' + "".join(parts) + "</div>"


def qa(q, a, hid):
    return f'<article class="qa"><h2 id="{hid}" class="qa__q">{q}</h2><p class="qa__a">{a}</p></article>'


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


def sheet(P, photos, link_items=True, cls="sheet", eager_count=0, sizes=SZ_SHEET):
    lis = []
    for i, (stem, alt, w8, h8, w16, h16) in enumerate(photos):
        base = f"{P}images/gallery/{stem}"
        load = "eager" if i < eager_count else "lazy"
        img = (f'<img src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp {w16}w" '
               f'sizes="{sizes}" width="{w8}" height="{h8}" loading="{load}" decoding="async" alt="{alt}">')
        inner = f'<a class="sheet__link" href="{base}-1600.webp">{img}</a>' if link_items else img
        lis.append(f'<li style="--w: {w8}; --h: {h8}">{inner}</li>')
    data = ' data-gallery' if link_items else ""
    return f'<ul class="{cls}"{data}>' + "".join(lis) + "</ul>"


def plan(pid, name, desc, eur_m, usd_m, eur_y, usd_y, shown, url, feats, featured=False):
    cls = "plan plan--featured" if featured else "plan"
    btn_cls = "btn btn--primary plan__btn" if featured else "btn btn--line plan__btn"
    feat_lis = "".join(f'<li>{svg("check", "plan__check")}<span>{f}</span></li>' for f in feats)
    return (
        f'<li class="plan-li"><article class="{cls}" aria-labelledby="{pid}">'
        f'<h3 id="{pid}" class="plan__name">{name}</h3>'
        f'<p class="plan__desc">{desc}</p>'
        '<p class="plan__trial">7-Days Free Trial</p>'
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


def modules_block(P):
    tabs = [("crm", "CRM System"), ("auto", "Automations"), ("shop", "Ecommerce"),
            ("cal", "Scheduling"), ("fin", "Financials")]
    tab_html = "".join(
        f'<button class="modules__tab" type="button" data-key="{k}">{label}</button>' for k, label in tabs
    )

    workflow = (
        '<ol class="flow">'
        '<li class="flow__item"><div class="flow__node">' + tile("zap") + '<span>New Lead Captured</span></div></li>'
        '<li class="flow__item"><div class="flow__node">' + tile("mail") + '<span>Send Welcome Series</span></div></li>'
        '<li class="flow__item"><div class="flow__node">' + tile("branch") + '<span>Email Engagement?</span></div></li>'
        '<li class="flow__item"><div class="flow__pair">'
        '<div class="flow__node">' + tile("check") + '<span>Move to Hot Leads</span></div>'
        '<div class="flow__node">' + tile("refresh") + '<span>Re-target via Social</span></div>'
        '</div></li>'
        '</ol>'
    )
    foot = (
        '<div class="window__foot">'
        f'<span class="window__seg is-on">{svg("mail")}Marketing</span>'
        f'<span class="window__seg">{svg("zap")}CRM Sync</span>'
        f'<span class="window__seg">{svg("coin")}Sales Closure</span>'
        "</div>"
    )
    workflow_win = win(
        logo_img(P, "", size=400, lazy=True) + '<p class="window__title">Marketing Workflow</p>',
        workflow, cls=" mock mock--flow", mock=True, foot=foot,
    )

    product_body = (
        '<div class="prod">'
        '<p class="prod__name">Asus Rog Strix G16</p>'
        '<p class="prod__spec">16" WUXGA IPS (Intel Core Ultra 9-275HX/32GB/1TB/RTX 5080).</p>'
        '<dl class="price-rows">'
        '<div><dt>Price</dt><dd>3.599,00 €</dd></div>'
        '<div><dt>VAT (19%)</dt><dd>683,81 €</dd></div>'
        '<div><dt>Customs</dt><dd>341,91 €</dd></div>'
        '<div class="price-rows__total"><dt>Final Price</dt><dd>4.282,81 €</dd></div>'
        '</dl>'
        '<p class="prod__h">Hardware Specifications</p>'
        '<dl class="spec-cells">'
        '<div><dt>Refresh Rate</dt><dd>240Hz</dd></div>'
        '<div><dt>Memory</dt><dd>32GB</dd></div>'
        '<div><dt>Storage</dt><dd>1TB</dd></div>'
        '<div><dt>Weight</dt><dd>2.4kg</dd></div>'
        '</dl>'
        '</div>'
    )
    product_win = win(
        logo_img(P, "", size=400, lazy=True) + '<p class="window__sku">SKU: 2077359</p>',
        product_body, cls=" mock mock--product", mock=True,
    )

    times = ["09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00"]
    cal = ['<div class="cal__corner"></div>', '<div class="cal__day">MONDAY</div>', '<div class="cal__day">TUESDAY</div>']
    for t in times:
        cal.append(f'<div class="cal__time">{t}</div>')
        if t == "16:00":
            cal.append('<div class="cal__slot"><div class="cal__event"><p class="cal__title">Funnel Optimization</p>'
                       '<p class="cal__when">16:00</p></div></div>')
        else:
            cal.append('<div class="cal__slot"></div>')
        cal.append('<div class="cal__slot"></div>')
    sched_win = win(
        logo_img(P, "", size=400, lazy=True) + '<p class="window__title">Autonomous Scheduler</p>',
        '<div class="cal">' + "".join(cal) + "</div>", cls=" mock mock--cal", mock=True,
    )

    sales_rows = [
        ("MO", "Marc Oliver", "Vintage Denim Jacket", "+€45,00"),
        ("AM", "Ava Martinez", "Cashmere Winter Scarf", "+€95,00"),
        ("AM", "Andrew Miller", "Web Design Package", "+€1.200,00"),
    ]
    sales_body = '<ul class="sales">' + "".join(
        f'<li class="sales__row"><span class="sales__avatar">{ini}</span>'
        f'<span class="sales__who"><span class="sales__name">{name}</span>'
        f'<span class="sales__item">{item}</span></span>'
        f'<span class="sales__amt">{amt}</span></li>'
        for ini, name, item, amt in sales_rows
    ) + "</ul>"
    sales_win = win(
        logo_img(P, "", size=400, lazy=True) + '<p class="chip-count"><span>3</span> <span>Sales</span></p>',
        sales_body, cls=" mock mock--sales", mock=True,
    )

    panels = [
        ("crm", "Organize. Track. Connect.",
         "Track New Leads, In Progress setups, and Closed accounts. Keep your entire sales pipeline visible at a glance with interactive drag-and-drop boards.",
         board(P, lazy=True)),
        ("auto", "Automate. Simplify. Scale.",
         "Visually map out complex workflows with AI Automator. Trigger marketing actions, send welcome series, and automatically move contacts to hot leads without lifting a finger.",
         workflow_win),
        ("shop", "Sell. Manage. Grow.",
         "Handle product variations, specifications, and dynamic pricing with ease. Show detailed specifications, automatically calculate VAT, and seamlessly guide customers to checkout.",
         product_win),
        ("cal", "Book. Sync. Meet.",
         "Organize your team's schedule, block deep work sessions, and manage client meetings in an intuitive calendar view. Let the autonomous scheduler handle the heavy lifting.",
         sched_win),
        ("fin", "Bill. Collect. Expand.",
         "Keep a steady pulse on your business financials. Track total revenue in real-time, view live sales notifications, and watch your balance climb with every new closure.",
         sales_win),
    ]
    panel_html = "".join(
        f'<div class="modules__panel" id="panel-{k}"><div class="modules__text"><h3>{h}</h3>'
        f'<p>{p}</p></div><div class="modules__mock">{mock}</div></div>'
        for k, h, p, mock in panels
    )
    return (
        '<div class="modules" data-tabs>'
        f'<div class="modules__tabs">{tab_html}</div>'
        f'{panel_html}'
        '</div>'
    )


# ---------- page bodies ----------

def body_home(c):
    P = c["P"]
    hero = f"""<section class="hero hero--home" aria-labelledby="hero-title">
  <div class="shell">
    <div class="hero__text">
      <h1 id="hero-title" class="hero__title">
        <span class="line"><span>Powerful Software.</span></span>
        <span class="line"><span>Proven Marketing.</span></span>
        <span class="line"><span>Real Growth.</span></span>
      </h1>
      <div class="hero__aside">
        <p class="hero__line">Operating and supporting clients across 25+ countries.</p>
        {btn("Get in contact with us", "contact.html", "primary", "lg")}
      </div>
    </div>
    <div class="hero__board">{board(P, demo=True)}</div>
  </div>
</section>"""

    services = f"""<section class="sec" aria-labelledby="services-title">
  <div class="shell">
    <div class="head head--split"><h2 id="services-title">Services</h2><div class="head__side">{link("Marketing", P + "marketing.html")}</div></div>
    {ledger(P, [
        ("web-design.html", "Web Design &amp; Development", "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand."),
        ("social-media.html", "Social Media Management", "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure."),
        ("photo-video.html", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence."),
    ], "home-svc")}
  </div>
</section>"""

    crm = f"""<section class="sec" aria-labelledby="crm-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="crm-title">Everything in One Place</h2>
      <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
    </div>
    {spec([
        ("CRM System", ["See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines"]),
        ("Automations", ["Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees"]),
        ("Sites &amp; Forms", ["Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes"]),
        ("Other Tools", ["Custom Calendars", "Communities", "Drag &amp; Drop emails"]),
        ("Ecommerce", ["Payments", "Inventory management", "Client billing", "Invoicing tools"]),
        ("Mobile App", ["Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard"]),
    ])}
    <div class="btn-row btn-row--start">
      {btn("CRM", "crm.html", "ink")}
      {link("View Pricing", "crm.html#pricing")}
    </div>
  </div>
</section>"""

    prompt = ('"Generate a high-converting landing page for a modern marketing agency. Use a clean light theme, '
              'a bold headline, and a lead capture form in the hero section."')
    ai_win = win(
        logo_img(P, "", size=400, lazy=True),
        f'<p class="prompt">{prompt}</p>'
        f'<p class="prompt__status"><img class="prompt__logo" src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="" decoding="async" loading="lazy">'
        '<span>Generating your website...</span></p>',
        cls=" mock mock--prompt",
    )
    ai = f"""<section class="sec sec--mist" aria-labelledby="ai-title">
  <div class="shell">
    <div class="grid-ai">
      <div class="grid-ai__text">
        <h2 id="ai-title">Stop Coding.<br class="br-md"> Start Creating with Buldiy&nbsp;AI.</h2>
        <p class="lead">Meet your new intelligent assistant. Transform simple text prompts into fully responsive, conversion-ready websites in seconds.</p>
        <div class="btn-row">{btn("Explore Features", LIVE + "buldiy-ai", "primary")}</div>
      </div>
      <div class="grid-ai__window">{ai_win}</div>
    </div>
    <div class="ai-spec">{spec([
        ("Instant Generation", ["Turn ideas into live pages", "No technical skills needed", "Bypass development time"]),
        ("Smart Responsive Design", ["Flawless on every screen", "Automatic mobile scaling", "Perfect fluid grids"]),
        ("Conversion-Focused Copy", ["Persuasive sales text", "Tailored to your industry", "Drives immediate action"]),
        ("Chat-Driven Tweaks", ["Refine via simple chat", "Change styles instantly", "Real-time visual feedback"]),
        ("Built-In Automation", ["Direct CRM connection", "Capture leads instantly", "Launch workflows on day one"]),
    ], cls="spec--five")}</div>
  </div>
</section>"""
    return hero + services + crm + ai + cta_block(P)


def body_marketing(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split" aria-labelledby="hero-title">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <h1 id="hero-title" class="page-title">Build Your Brand’s Future</h1>
      <p class="lead">Work with professional problem solvers who deliver fast results and support you around the clock.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg")}</div>
    </div>
    <div class="grid-split__media">
      <ul class="sheet sheet--three">
        {''.join(
            f'<li style="--w: {GAL[s][2]}; --h: {GAL[s][3]}"><img src="{P}images/gallery/{s}-800.webp" '
            f'srcset="{P}images/gallery/{s}-800.webp 800w, {P}images/gallery/{s}-1600.webp {GAL[s][4]}w" '
            f'sizes="{SZ_MKT_SHEET}" width="{GAL[s][2]}" height="{GAL[s][3]}" '
            f'loading="{ld}" {fp}decoding="async" alt="{GAL[s][1]}"></li>'
            for s, ld, fp in [("gallery-02", "eager", 'fetchpriority="high" '), ("gallery-05", "lazy", ""), ("gallery-04", "lazy", "")]
        )}
      </ul>
      <div class="sheet-more">{link("Photo &amp; Video Production", P + "photo-video.html")}</div>
    </div>
  </div>
</section>"""

    statement = f"""<section class="sec" aria-labelledby="reach-title">
  <div class="shell grid-split grid-split--wide">
    <h2 id="reach-title" class="split-title">Reach More, Stress Less</h2>
    <p class="stmt">Let Buldiy handle your social media and run your website so you can stay focused on running your business. We boost your visibility, strengthen your image, and help you reach your goals, without added stress.</p>
  </div>
</section>"""

    services = f"""<section class="sec" aria-labelledby="services-title">
  <div class="shell">
    <div class="head"><h2 id="services-title">Services</h2></div>
    {ledger(P, [
        ("web-design.html", "Web Design &amp; Development", "Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity."),
        ("social-media.html", "Social Media Management", "Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint."),
        ("photo-video.html", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence."),
    ], "mkt-svc")}
  </div>
</section>"""

    faq = f"""<section class="sec sec--mist" aria-labelledby="faq-title">
  <div class="shell grid-faq">
    <div class="grid-faq__head">
      <h2 id="faq-title">Marketing Services 101</h2>
      <div class="btn-row"><a class="btn btn--ink" href="{P}contact.html">Get in contact with us</a></div>
    </div>
    <div class="grid-faq__list">{accordion(faq_items())}</div>
  </div>
</section>"""
    return hero + statement + services + faq + cta_block(P)


def body_web(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split" aria-labelledby="hero-title">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <h1 id="hero-title" class="page-title">Web Design &amp; Development</h1>
      <p class="lead">We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg")}</div>
    </div>
    <figure class="grid-split__media photo-frame">{stock(P, "design-work-1", SZ_HERO_PHOTO, eager=True)}</figure>
  </div>
</section>"""

    what = f"""<section class="sec">
  <div class="shell">
    <p class="stmt stmt--wide">Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.</p>
  </div>
</section>"""

    includes = f"""<section class="sec sec--mist">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <div class="tiles">{tile("globe", "tile--big tile--blue")}{tile("server", "tile--big tile--blue")}{tile("mail", "tile--big tile--blue")}</div>
      <p class="includes-line">Includes domain name management, hosting and email services.</p>
    </div>
    <div class="grid-split__media">
      <p class="lead">Secure your unique online identity effortlessly. We offer seamless domain registration, transfer, and management services, ensuring your digital real estate is always protected, active, and perfectly routed.</p>
    </div>
  </div>
</section>"""

    qa_sec = f"""<section class="sec" aria-labelledby="qa-title">
  <div class="shell">
    {qa("Do you design and develop websites/funnels?", "Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads.", "qa-title")}
  </div>
</section>"""
    return hero + what + includes + qa_sec + cta_block(P, "web-design")


def body_social(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split-head" aria-labelledby="hero-title">
  <div class="shell hero__head">
    <h1 id="hero-title" class="page-title">Social Media Management</h1>
    <div class="hero__side">
      <p class="lead">We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg")}</div>
    </div>
  </div>
</section>"""

    statement = f"""<section class="sec">
  <div class="shell grid-split grid-split--photo-first">
    <figure class="grid-split__media photo-frame">{stock(P, "phone-social-4", SZ_STMT_PHOTO, eager=True)}</figure>
    <div class="grid-split__text">
      <p class="stmt">Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.</p>
    </div>
  </div>
</section>"""

    qa_sec = f"""<section class="sec sec--mist" aria-labelledby="qa-title">
  <div class="shell">
    {qa("How can social media management services help my business?", "Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively.", "qa-title")}
  </div>
</section>"""
    return hero + statement + qa_sec + cta_block(P, "social-media")


def lightbox_html(P):
    # Native dialog, once per page. Hidden without JS (no [open]); js/site.js opens it on a photo click.
    return ('<dialog class="lightbox" aria-label="Photo viewer">'
            '<div class="lightbox__bar"><p class="lightbox__count" aria-live="polite"></p>'
            f'<button type="button" class="lightbox__btn lightbox__close" aria-label="Close photo viewer">{svg("close")}</button></div>'
            '<div class="lightbox__stage">'
            f'<button type="button" class="lightbox__btn lightbox__prev" aria-label="Previous photo">{svg("chev-left")}</button>'
            '<figure class="lightbox__figure"><img class="lightbox__img" alt=""></figure>'
            f'<button type="button" class="lightbox__btn lightbox__next" aria-label="Next photo">{svg("chev-right")}</button>'
            '</div></dialog>')


def body_photo(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split-head" aria-labelledby="hero-title">
  <div class="shell hero__head">
    <h1 id="hero-title" class="page-title">Photo &amp; Video Production</h1>
    <div class="hero__side">
      <p class="lead">We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg")}</div>
    </div>
  </div>
</section>"""

    gallery = f"""<section class="sec sec--mist" aria-labelledby="gallery-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="gallery-title">Professional Photos, Lasting Impressions</h2>
      <p class="lead">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>
    </div>
    {sheet(P, GALLERY_PHOTOS, link_items=True, eager_count=2)}
  </div>
</section>"""
    return hero + gallery + lightbox_html(P) + cta_block(P, "photo-video")


def body_crm(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split-head hero--flush" aria-labelledby="hero-title">
  <div class="shell hero__head">
    <h1 id="hero-title" class="page-title">Everything in One Place</h1>
    <div class="hero__side">
      <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
      <div class="btn-row">{btn("View Pricing", "#pricing", "primary", "lg")}</div>
    </div>
  </div>
</section>"""

    modules = f"""<section class="sec" aria-labelledby="modules-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="modules-title">Manage Clients, Bookings, And Sales Effortlessly</h2>
      <p class="lead">Run your business from one powerful platform designed to keep everything organized and accessible. Our software helps you manage clients, track bookings, monitor sales, and stay in control of your daily operations with ease.</p>
    </div>
    {modules_block(P)}
  </div>
</section>"""

    included = f"""<section class="sec sec--mist" aria-labelledby="inc-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="inc-title">Everything Included With Your CRM</h2>
      <p class="lead">We prioritize your growth by delivering robust CRM solutions tailored to your business needs. Close deals faster, automate tedious tasks, and keep track of your pipelines with ease.</p>
    </div>
    {spec([
        ("Lead &amp; Contact Management", "Organize all your leads and customers in one unified database with rich profiles, activity history, and custom tags."),
        ("Pipeline Tracking", "Visualize your sales process with customizable drag-and-drop kanban boards to close deals faster."),
        ("Automated Workflows", "Put your follow-ups on autopilot. Create triggers that send emails, texts, and internal notifications automatically."),
        ("Unified Inbox", "Manage SMS, emails, social media DMs, and webchat conversations from a single, centralized dashboard."),
        ("Advanced Reporting", "Gain insights into your team's performance, conversion rates, and revenue projections with real-time analytics."),
        ("24/7 Priority Support", "Our dedicated support team is available around the clock to help you troubleshoot issues and optimize your setup."),
    ])}
  </div>
</section>"""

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
    toggles = """<div class="toggles">
  <div class="seg" role="group" aria-label="Currency">
    <button class="seg__btn" type="button" data-currency="eur" aria-pressed="true">€ EUR</button>
    <button class="seg__btn" type="button" data-currency="usd" aria-pressed="false">$ USD</button>
  </div>
  <div class="seg" role="group" aria-label="Billing period">
    <button class="seg__btn" type="button" data-billing="m" aria-pressed="true">Monthly</button>
    <button class="seg__btn" type="button" data-billing="y" aria-pressed="false">Yearly<span class="chip-stage chip-stage--inline">2 MONTHS FREE</span></button>
  </div>
</div>"""
    pricing = f"""<section class="sec" id="pricing" aria-labelledby="pricing-title">
  <div class="shell">
    <div class="head">
      <h2 id="pricing-title">Simple Pricing, For All</h2>
      <p class="pricing-note">All monthly users can get 2 months off by paying yearly, contact your account manager. (Only for existing users*). If you are just starting out, please proceed with a monthly plan and then you can switch to yearly if you want and get 2 months discount.</p>
    </div>
    {toggles}
    <p class="visually-hidden" id="pricing-status" aria-live="polite"></p>
    {plans}
  </div>
</section>"""

    app = f"""<section class="sec sec--mist" aria-labelledby="app-title">
  <div class="shell grid-app">
    <div class="grid-app__text">
      <h2 id="app-title">Your All-In-One Mobile Lead Management App</h2>
    </div>
    <div class="grid-app__body">
      <p class="lead">Buldiy Marketing gives you a powerful mobile Lead Connector that keeps everything you need on the go. Make calls, send messages, manage conversations, and stay connected with clients from one simple interface. View bookings, track form submissions, and keep your workflow running smoothly wherever you are.</p>
      <p class="lead">Stay on top of your pipeline with built-in email and SMS tools for fast, professional outreach. Every lead is organized in a clean dashboard so you can instantly see who needs attention. Buldiy Marketing’s mobile app makes managing your business easier and more effective anytime, anywhere.</p>
      <div class="btn-row">
        {btn("Download on the App Store", "https://apps.apple.com/us/app/lead-connector/id1564302502", "ink")}
        {btn("GET IT ON Google Play", "https://play.google.com/store/apps/details?id=com.LeadConnector", "line")}
      </div>
    </div>
  </div>
</section>"""
    return hero + modules + included + pricing + app


def body_contact(c):
    P = c["P"]
    hero = f"""<section class="hero hero--split-head" aria-labelledby="hero-title">
  <div class="shell hero__head">
    <h1 id="hero-title" class="page-title">We’re Ready To Help You</h1>
    <div class="hero__side">
      <p class="lead">Have a question or idea? Reach out, our team’s ready to listen.</p>
    </div>
  </div>
</section>"""

    rows = [
        ("tel:+35722522303", "phone", "+357 22 522303 (CY)"),
        ("tel:+18622420873", "phone", "+1 (862) 242-0873 (US)"),
        ("mailto:admin@buldiymarketing.com", "mail", "admin@<wbr>buldiymarketing<wbr>.com"),
        ("mailto:info@buldiy.com", "mail", "info@buldiy.com"),
    ]
    rows_html = "".join(
        f'<li><a class="dir__row{" dir__row--mail" if icon == "mail" else ""}" href="{href}"><span class="dir__text">{label}</span>'
        f'<span class="dir__icon">{svg(icon)}</span></a></li>'
        for href, icon, label in rows
    )
    info = f"""<section class="sec" aria-labelledby="here-title">
  <div class="shell grid-contact">
    <div class="grid-contact__help">
      <h2 id="here-title">We’re Here to Help</h2>
      <h3 class="h3-sub">Get in Touch with Us Today</h3>
      <p class="lead">Quick, friendly support - always ready to help!</p>
      <p class="lead">For marketing clients, please call any of your group (Viber or WhatsApp) members, or simply call us at <a href="tel:+35722522303">+357 22 522303</a>. For software support, you can always call our CY or US phone number to reach out to us.</p>
      <div class="btn-row">{btn("Get in contact with us", LIVE_CONTACT, "primary", "lg")}</div>
    </div>
    <div class="grid-contact__dir">
      <h3 class="h3-sub">Contact Info</h3>
      <ul class="dir">{rows_html}</ul>
      <p class="office">Our main office is located in Nicosia, where our core team collaborates and manages daily operations.</p>
    </div>
    {stock(P, "cyprus-1", "(min-width: 1024px) 460px, calc(100vw - 2.5rem)", cls="contact-photo")}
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
    lis = "".join(f'<li><a class="svc-nav__link" href="{href}">{label}</a></li>' for href, label in items)
    return f"""<section class="sec nf" aria-labelledby="nf-title">
  <div class="shell nf__inner">
    <p class="nf__code" aria-hidden="true">404</p>
    <h1 id="nf-title" class="nf__title">Page not found</h1>
    <nav aria-label="Pages"><ul class="svc-nav__list">{lis}</ul></nav>
  </div>
</section>"""


# (file, active, title, description, body function, og image path, og width, og height)
PAGES = [
    ("index.html", "home", "Buldiy Marketing | Powerful Software. Proven Marketing. Real Growth.",
     "Powerful Software. Proven Marketing. Real Growth. Operating and supporting clients across 25+ countries.",
     body_home, "images/photos/agency-1-1600.webp", 1600, 1067),
    ("marketing.html", "marketing", "Marketing | Buldiy Marketing",
     "Work with professional problem solvers who deliver fast results and support you around the clock.",
     body_marketing, "images/gallery/gallery-05-1600.webp", 1198, 1600),
    ("crm.html", "crm", "CRM | Buldiy Marketing",
     "Access your full suite of tools to build, launch, and scale your marketing.",
     body_crm, "images/photos/crm-1600.webp", 1600, 1067),
    ("web-design.html", "web-design", "Web Design &amp; Development | Buldiy Marketing",
     "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.",
     body_web, "images/photos/design-work-1-1600.webp", 1600, 1067),
    ("social-media.html", "social-media", "Social Media Management | Buldiy Marketing",
     "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.",
     body_social, "images/photos/phone-social-4-1600.webp", 1600, 1067),
    ("photo-video.html", "photo-video", "Photo &amp; Video Production | Buldiy Marketing",
     "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.",
     body_photo, "images/gallery/gallery-02-1600.webp", 1066, 1600),
    ("contact.html", "contact", "Contact | Buldiy Marketing",
     "Have a question or idea? Reach out, our team’s ready to listen.",
     body_contact, "images/photos/cyprus-1-1600.webp", 1600, 1067),
]


def ctx(file, active, absolute=False):
    P = "/buldiy-website/" if absolute else ""
    return {"file": file, "active": active, "P": P}


def canon(file):
    return SITE if file == "index.html" else SITE + file


def page(c, title, desc, body, canonical=None, og=None, noindex=False):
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
        img_path, w, h = og
        head += [
            '<meta property="og:type" content="website">',
            f'<meta property="og:site_name" content="{SITE_NAME}">',
            f'<meta property="og:title" content="{title}">',
            f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{canonical}">',
            f'<meta property="og:image" content="{SITE}{img_path}">',
            f'<meta property="og:image:width" content="{w}">',
            f'<meta property="og:image:height" content="{h}">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{title}">',
            f'<meta name="twitter:description" content="{desc}">',
            f'<meta name="twitter:image" content="{SITE}{img_path}">',
        ]
    head += [
        f'<link rel="icon" href="{P}images/brand/logo-buldiy.png" type="image/png">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link rel="stylesheet" href="{FONT_URL}">',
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


# ---------- stylesheet: readable source in tools/site.src.css, minified into css/site.css ----------

CSS_SRC = os.path.join(OUT, "tools", "site.src.css")
CSS_OUT = os.path.join(OUT, "css", "site.css")
JS_OUT = os.path.join(OUT, "js", "site.js")


def minify_css(src, corpus):
    """Strip comments and spaces; drop selectors whose class names appear nowhere in the HTML or JS."""
    css = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,:])\s*", r"\1", css)
    css = css.replace(";}", "}")
    css = re.sub(r"(?<![\w.])0\.(?=\d)", ".", css)
    css = re.sub(r"(?<![\w.#])0(px|em|rem)\b", "0", css)
    css = css.replace("#ffffff", "#fff")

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
    header_line = "/* site.css - " + VER + " - " + DATE + " */\n"
    write(CSS_OUT, header_line + minify_css(src, corpus).rstrip() + "\n")
    print("wrote css/site.css")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    blobs = []
    for file, active, title, desc, body_fn, og_path, og_w, og_h in PAGES:
        c = ctx(file, active)
        html = page(c, title, desc, body_fn(c), canonical=canon(file), og=(og_path, og_w, og_h))
        blobs.append(html)
        write(os.path.join(OUT, file), html)
        print("wrote", file)

    c404 = ctx("404.html", None, absolute=True)
    html404 = page(c404, "Page not found | Buldiy Marketing", "", body_404(c404), noindex=True)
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
