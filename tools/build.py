# build.py - v4.4.0 - 2026-12-18
import os
import re

OUT = "C:/Buldiy/buldiy-website"
VER = "v4.4.0"
DATE = "2026-12-18"
SITE = "https://abdulhadi089.github.io/buldiy-website/"
SITE_NAME = "Buldiy Marketing"
LIVE = "https://buldiymarketing.com/"
LIVE_CONTACT = LIVE + "contact"  # the live GHL form. Only contact.html links here.
LOGIN = "https://app.buldiymarketing.com/"
INSTA = "https://www.instagram.com/buldiy.ltd/"
FONT_URL = ("https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,500..900"
            "&amp;family=Manrope:wght@400..700&amp;display=swap")
LOGO_ALT = "Buldiy Logo"

# Ribbon "B" traced from the 3000 px logo (spec v4 section 7.2). Normalised to [-1, 1], y up.
B_STROKES_TRACED = {
    "ribbon": [
        [-0.115, -0.346, 0.10], [-0.275, -0.206, 0.12], [-0.534, -0.123, 0.10], [-0.658, 0.006, 0.04],
        [-0.720, 0.172, -0.02], [-0.627, 0.317, -0.06], [-0.462, 0.482, -0.10], [-0.255, 0.648, -0.12],
        [-0.017, 0.767, -0.12], [0.242, 0.834, -0.10], [0.470, 0.803, -0.06], [0.599, 0.700, 0.00],
        [0.594, 0.545, 0.04], [0.470, 0.379, 0.06], [0.294, 0.244, 0.04], [0.139, 0.141, 0.00],
        [0.346, 0.130, 0.04], [0.532, 0.068, 0.08], [0.636, -0.056, 0.12], [0.636, -0.211, 0.14],
        [0.532, -0.366, 0.12], [0.346, -0.480, 0.08], [0.118, -0.553, 0.04], [-0.089, -0.553, 0.02],
        [-0.213, -0.470, 0.04], [-0.229, -0.423, 0.06],
    ],
    "stem": [
        [0.139, 0.586, 0.20], [0.077, 0.420, 0.20], [0.025, 0.213, 0.19],
        [-0.011, 0.006, 0.18], [-0.027, -0.201, 0.17], [-0.032, -0.439, 0.16],
    ],
}
# Calibration against the logo mask (tools/trace-b.html + mask fit, 94.3% -> 97.0% of samples on the logo):
# x * 1.05, y * 0.935 - 0.04. The traced points above are kept as they came off the logo.
B_FIT = (1.05, 0.935, 0.0, -0.04)
B_STROKES = {k: [[round(x * B_FIT[0] + B_FIT[2], 3), round(y * B_FIT[1] + B_FIT[3], 3), z] for x, y, z in v]
             for k, v in B_STROKES_TRACED.items()}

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

# Buldiy's own photos, live order. Tuple: stem, alt, 800 w, 800 h, 1600 w, 1600 h.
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
HOME_REEL = ["gallery-02", "gallery-03", "gallery-04", "gallery-05", "gallery-07", "gallery-08", "gallery-10", "gallery-12"]

SZ_SHEET = "(min-width: 1280px) 25vw, (min-width: 768px) 34vw, 50vw"
SZ_REEL = "(min-width: 1024px) 480px, 72vw"
SZ_PANEL = "(min-width: 1024px) 400px, (min-width: 640px) 46vw, 100vw"
SZ_SVC_TILE = "(min-width: 1024px) 20vw, (min-width: 768px) 34vw, (min-width: 640px) 50vw, 100vw"   # v4.4 services: five across at 1024 px, three at 768, two at 640
# Home services photos (v4.4.0). ONE dict: to switch a card to new photos, change its "tall" slug, and set "wide": True once
# {slug}-wide-800.webp and {slug}-wide-1600.webp exist. Tall files: {slug}-800/-1600/-2400.webp (4:5). Until the wide files
# exist, the 4:5 photo is cropped to 16:10 on phones. Add a HD_DIMS entry for a new slug (its 800 px size) before the build.
# v4.4.0 (part 2): the five -pro photos. marketing-pro is wide False: its 16:10 file shows an "INSURANCE" sheet at the top right,
# which no object-position can hide (the 16:10 file has no slack), so on phones the 4:5 file is shown in the 16:10 box at pos 50% 45%
# (the 4:5 file has no sheet). The other four use their 16:10 files on phones; their pos has no effect at the exact ratio.
SVC_PHOTOS = {
    "marketing.html":    {"tall": "marketing-pro",   "wide": False, "pos": "50% 45%"},
    "crm.html":          {"tall": "crm-pro",         "wide": True,  "pos": "50% 30%"},
    "web-design.html":   {"tall": "webdesign-pro",   "wide": True,  "pos": "50% 40%"},
    "social-media.html": {"tall": "social-pro",      "wide": True,  "pos": "50% 40%"},
    "photo-video.html":  {"tall": "photovideo-pro",  "wide": True,  "pos": "50% 40%"},
}
# Services card names and links (the labels in the cards are the live service names)
SVC_ORDER = ["marketing.html", "crm.html", "web-design.html", "social-media.html", "photo-video.html"]
SZ_FULL = "100vw"
SZ_CARD = "(min-width: 1024px) 640px, 100vw"

SERVICES = [
    ("web-design.html", "Web Design &amp; Development", "web-design"),
    ("social-media.html", "Social Media Management", "social-media"),
    ("photo-video.html", "Photo &amp; Video Production", "photo-video"),
    ("marketing.html", "Marketing", "marketing"),
]

_IDX = [0]  # running character index for kinetic headings (reset per page)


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
    return f'<a class="btn btn--{kind}{s}" href="{href}"{extra}><span class="btn__label">{label}</span></a>'


def link(label, href):
    return f'<a class="link" href="{href}">{label}</a>'


def sticker(label, rot="-6deg", cls=""):
    c = f" {cls}" if cls else ""
    return f'<p class="sticker{c}" style="--rot:{rot}">{label}</p>'


def logo_img(P, alt, cls="window__logo", size=400, lazy=False):
    c = f' class="{cls}"' if cls else ""
    ld = ' loading="lazy"' if lazy else ""
    return (f'<img{c} src="{P}images/brand/logo-buldiy-120.webp" width="120" height="120" '
            f'alt="{alt}" decoding="async"{ld}>')


def pic(P, stem, sizes, eager=False, pos="50% 50%", cls="", own=None, alt_override=None):
    """Responsive photo. Own photos (gallery-NN) use their live alt text and measured sizes; stock photos alt=""."""
    if own is None:
        own = stem in GAL
    if own:
        _, alt, w8, h8, w16, h16 = GAL[stem]
        base = f"{P}images/gallery/{stem}"
    else:
        alt, w8, h8, w16, h16 = "", 800, 533, 1600, 1067
        base = f"{P}images/photos/{stem}"
    if alt_override is not None:
        alt = alt_override
    c = f' class="{cls}"' if cls else ""
    st = f' style="object-position: {pos}"' if pos != "50% 50%" else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img{c} src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp {w16}w" '
            f'sizes="{sizes}" width="{w8}" height="{h8}" alt="{alt}" decoding="async" {load}{st}>')


def stock(P, stem, sizes, eager=False, cls="", pos="50% 50%"):
    return pic(P, stem, sizes, eager=eager, pos=pos, cls=cls, own=False)

# ---------- HD stock photos (v4.3): images/stock-hd/{slug}-800|1600|2400.webp ----------
# Width and height attributes give the real aspect of each slug (the 800 px file's size, as pic() does).
HD_DIMS = {
    "marketing-panel": (800, 1000), "photovideo-panel": (800, 1000), "crm-panel-2": (800, 1000),
    "webdesign-panel-2": (800, 1000), "social-panel": (800, 1000),
    "webdesign-scene": (800, 450), "social-scene": (800, 450),
    "marketing-card-webdesign": (800, 533), "marketing-card-social": (800, 533), "social-hero": (800, 533),
    "social-qa": (800, 533), "webdesign-hero": (800, 533), "contact-postcard": (800, 533),
    "og-home": (800, 533), "og-crm": (800, 533),
    "marketing-pro": (800, 1000), "crm-pro": (800, 1000), "webdesign-pro": (800, 1000), "social-pro": (800, 1000),
    "photovideo-pro": (800, 1000),
}


def hd(P, slug, sizes, eager=False, pos="50% 50%", cls=""):
    """HD stock photo: srcset 800w, 1600w and 2400w. Decorative (alt empty): the link or heading names the content."""
    base = f"{P}images/stock-hd/{slug}"
    w8, h8 = HD_DIMS[slug]
    c = f' class="{cls}"' if cls else ""
    st = f' style="object-position: {pos}"' if pos != "50% 50%" else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img{c} src="{base}-1600.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w, {base}-2400.webp 2400w" '
            f'sizes="{sizes}" width="{w8}" height="{h8}" alt="" decoding="async" {load}{st}>')



def hd_wide(P, slug, sizes, eager=False, pos="50% 50%", cls=""):
    """HD photo at 16:10 ({slug}-wide-800 and -wide-1600 only; the wide files have no 2400 size)."""
    base = f"{P}images/stock-hd/{slug}-wide"
    c = f' class="{cls}"' if cls else ""
    st = f' style="object-position: {pos}"' if pos != "50% 50%" else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img{c} src="{base}-1600.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w" '
            f'sizes="{sizes}" width="800" height="500" alt="" decoding="async" {load}{st}>')


# ---------- text splitting (spec 15.4) ----------

def esc_char(ch):
    return "&amp;" if ch == "&" else ch


def split_chars(text):
    """Visually hidden full string (read by AT) + per-character spans for the kinetic load/hover."""
    words = []
    for word in text.split(" "):
        chars = []
        for ch in word:
            _IDX[0] += 1
            chars.append(f'<span class="kc__c" style="--i:{_IDX[0] - 1}">{esc_char(ch)}</span>')
        words.append('<span class="kc__w">' + "".join(chars) + "</span>")
    plain = text.replace("&", "&amp;")
    return (f'<span class="visually-hidden">{plain}</span>'
            '<span class="kc" aria-hidden="true">' + " ".join(words) + "</span>")


def split_words(text):
    return " ".join(f'<span class="w">{w}</span>' for w in text.split(" "))


# ---------- B geometry (spec 7.9 SVG twin) ----------

def stroke_d(pts):
    P = [(500 + x * 500, 500 - y * 500) for x, y, _z in pts]
    n = len(P)
    d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    for i in range(n - 1):
        p0 = P[i - 1] if i - 1 >= 0 else P[0]
        p1, p2 = P[i], P[i + 1]
        p3 = P[i + 2] if i + 2 < n else P[n - 1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


B_D = {k: stroke_d(v) for k, v in B_STROKES.items()}
SEP = ('<svg class="marquee__sep" viewBox="0 0 1000 1000" aria-hidden="true" focusable="false">'
       f'<path d="{B_D["ribbon"]}"/><path d="{B_D["stem"]}"/></svg>')
INTRO_SVG = ('<svg class="intro__b" viewBox="0 0 1000 1000" aria-hidden="true" focusable="false">'
             '<defs><linearGradient id="b4g" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#0022cc"/><stop offset=".45" stop-color="#7b00ff"/>'
             '<stop offset=".7" stop-color="#ff2bd6"/><stop offset="1" stop-color="#e60000"/></linearGradient></defs>'
             f'<path pathLength="1" d="{B_D["ribbon"]}"/><path pathLength="1" d="{B_D["stem"]}"/></svg>')


def poster(P, cls="b-poster"):
    return (f'<img class="{cls}" src="{P}images/brand/b-poster-600.webp" '
            f'srcset="{P}images/brand/b-poster-600.webp 600w, {P}images/brand/b-poster-1200.webp 1200w" '
            'sizes="(min-width: 1024px) 40vw, 80vw" width="1200" height="1200" alt="" decoding="async">')


def intro_html():
    return ('<div class="intro">' + INTRO_SVG +
            '<button class="intro__skip btn btn--ghost btn--sm" type="button"><span class="btn__label">Skip intro</span></button></div>')


def marquee(P):
    labels = ["Web Design &amp; Development", "Social Media Management", "Photo &amp; Video Production",
              "CRM", "Buldiy AI", "Marketing"]
    items = "".join(f'<span class="marquee__item">{l}{SEP}</span>' for l in labels)
    return ('<section class="marquee" aria-hidden="true">'
            f'<div class="marquee__row" data-marquee="1">{items}{items}</div>'
            f'<div class="marquee__row marquee__row--2" data-marquee="-1">{items}{items}</div>'
            '</section>')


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
    trig_cls = "hdr__trigger" + (" is-current" if svc_on else "")
    crm_cls = "hdr__link" + (" is-current" if act == "crm" else "")
    motion = ('<button class="hdr__motion" id="motion-toggle" type="button" data-paused="false" aria-label="Pause motion">'
              '<svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg>'
              '<svg class="i-play" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 5l12 7-12 7z"/></svg></button>')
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
    {motion}
    <a class="btn btn--primary btn--sm hdr__cta" href="{P}contact.html" data-magnetic><span class="btn__label">Contact</span></a>
    <button class="hdr__toggle" id="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">{svg("burger", "i-open")}{svg("close", "i-close")}</button>
  </div>
</header>"""


def footer(c):
    P = c["P"]
    return f"""<footer class="ftr">
  <div class="shell ftr__top">
    <div class="ftr__brand">
      <a class="ftr__logo" href="{P}index.html">{logo_img(P, "Logo", cls="", size=400, lazy=True)}</a>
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
    <p>&copy; 2026 Buldiy Ltd. All rights reserved. Reg. Number: <span class="greek">ΗΕ 461255</span> | Cyprus Registry of Companies</p>
    <nav aria-label="Legal">
      <a href="{LIVE}privacy-policy">Privacy Policy</a>
      <a href="{LIVE}terms-and-conditions">Terms &amp; Conditions</a>
    </nav>
  </div>
</footer>"""


# ---------- shared blocks ----------

def cta_burst(P, current=None):
    nav = ""
    if current is not None:
        lis = "".join(
            f'<li><a class="svc-nav__link" href="{P}{href}"{cur(current, key)}>{label}</a></li>'
            for href, label, key in SERVICES
        )
        nav = f'<nav class="svc-nav" aria-label="Services"><ul class="svc-nav__list">{lis}</ul></nav>'
    return f"""<section class="cta" aria-labelledby="cta-title">
  <div class="cta__glow" aria-hidden="true"></div>
  <div class="shell">
    <p class="cta__line">Smart strategy. Strong results.</p>
    <h2 class="cta__title display" id="cta-title"><span class="visually-hidden">Ready to Elevate Your Marketing?</span><span aria-hidden="true">{split_words("Ready to Elevate Your Marketing?")}</span></h2>
    <p class="cta__body">Start growing your brand with targeted strategy, polished content, and marketing that actually delivers.</p>
    {btn("Get in contact with us", P + "contact.html", "light", "lg", " data-magnetic")}
    <p class="cta__sub">Tell us what you are working on.</p>
    {nav}
  </div>
</section>"""


def board(P, demo=False, lazy=False, mock=False):
    """Deal board. mock=True: non-interactive copy (aria-hidden, ids suffixed -m) for the CRM modules panel."""
    sfx = "-m" if mock else ""

    def deal(i, name, sub):
        tag = "div" if mock else "div"
        return (f'<li><{tag} class="deal" id="deal-{i}{sfx}"><span class="deal__name">{name}</span>'
                f'<span class="deal__sub">{sub}</span></{tag}></li>')
    cols = [
        ("new", "New Leads", deal(1, "Skyline Real Estate", "Facebook Lead Gen")),
        ("progress", "In Progress", deal(2, "Smile Dental Clinic", "CRM Automation Setup")),
        ("closed", "Closed", deal(3, "Peak Performance Gym", "SMM &amp; Web Design")),
    ]
    col_html = "".join(
        f'<div class="board__col" data-stage="{key}" role="group" aria-labelledby="st-{key}{sfx}">'
        f'<p class="board__head" id="st-{key}{sfx}"><span class="board__dot" aria-hidden="true"></span>{label}</p>'
        f'<ul class="board__list">{items}</ul></div>'
        for key, label, items in cols
    )
    if mock:
        return (f'<div class="window board board--mock" aria-hidden="true">'
                f'<div class="window__bar">{logo_img(P, "", lazy=True)}<p class="chip-stage">AI Autopilot</p></div>'
                f'<div class="window__body board__cols">{col_html}</div></div>')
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


def spec(items, cls=""):
    parts = []
    for title, body in items:
        if isinstance(body, list):
            inner = '<ul class="spec__list">' + "".join(f"<li>{x}</li>" for x in body) + "</ul>"
        else:
            inner = f'<p class="spec__text">{body}</p>'
        parts.append(f'<div class="spec__item"><h3>{title}</h3>{inner}</div>')
    return f'<div class="spec{" " + cls if cls else ""}">' + "".join(parts) + "</div>"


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


def sheet(P, photos, cls="sheet", eager_count=0):
    lis = []
    for i, stem in enumerate(photos):
        _, alt, w8, h8, w16, h16 = GAL[stem]
        base = f"{P}images/gallery/{stem}"
        load = "eager" if i < eager_count else "lazy"
        img = (f'<img src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp {w16}w" '
               f'sizes="{SZ_SHEET}" width="{w8}" height="{h8}" loading="{load}" decoding="async" alt="{alt}">')
        lis.append(f'<li style="--w: {w8}; --h: {h8}"><a class="sheet__link lb" href="{base}-1600.webp">{img}</a></li>')
    return f'<ul class="{cls}" data-gallery>' + "".join(lis) + "</ul>"


def plan(pid, name, desc, eur_m, usd_m, eur_y, usd_y, shown, url, feats, featured=False):
    cls = "plan plan--featured" if featured else "plan"
    btn_cls = "btn btn--primary plan__btn" if featured else "btn btn--ghost plan__btn"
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
        f'<a class="{btn_cls}" href="{url}"><span class="btn__label">START FREE TRIAL</span></a>'
        '<ul class="plan__users">'
        f'<li>{svg("user")}<span>Users: Unlimited</span></li>'
        f'<li>{svg("users")}<span>Contacts: Unlimited</span></li>'
        "</ul>"
        f'<ul class="plan__list">{feat_lis}</ul>'
        "</article></li>"
    )


ROLLER_FLOOD = ["#0022cc", "#7b00ff", "#e60000", "#7b00ff", "#0022cc"]   # v4.4: each step's colour (turns on when the step enters the view)


def roller(items):
    lis = []
    for i, (label, words) in enumerate(items):
        lis.append(f'<li class="roller__item" style="--flood:{ROLLER_FLOOD[i % len(ROLLER_FLOOD)]}">'
                   f'<div class="roller__inner">{sticker(label, "-4deg")}'
                   f'<h3 class="roller__words display">{" ".join(words)}</h3></div></li>')
    return '<div class="roller" data-roller><ul class="roller__list">' + "".join(lis) + "</ul></div>"


ROLLER_ITEMS = [
    ("CRM System", ["Organize.", "Track.", "Connect."]),
    ("Automations", ["Automate.", "Simplify.", "Scale."]),
    ("Ecommerce", ["Sell.", "Manage.", "Grow."]),
    ("Scheduling", ["Book.", "Sync.", "Meet."]),
    ("Financials", ["Bill.", "Collect.", "Expand."]),
]


PANEL_COL = {"marketing.html": "#7b00ff", "crm.html": "#0022cc", "web-design.html": "#e60000",
             "social-media.html": "#ff2bd6", "photo-video.html": "#7b00ff"}


# link colour on dark: the light text tints of the palette (the bright brand colours are too dark to read as small text)
SVC_TEXT = {"marketing.html": "var(--b4-violet-text)", "crm.html": "var(--b4-blue-text)", "web-design.html": "var(--b4-red-text)",
            "social-media.html": "var(--b4-cyan-text)", "photo-video.html": "var(--b4-violet-text)"}


def svc_photo(P, href):
    m = SVC_PHOTOS[href]
    tall = hd(P, m["tall"], SZ_SVC_TILE, pos=m["pos"], cls="svc__img")
    if not m["wide"]:
        return tall
    base = f"{P}images/stock-hd/{m['tall']}-wide"
    src = f'<source media="(max-width: 639px)" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w" sizes="100vw">'
    return f'<picture>{src}{tall}</picture>'


def svc_card(P, href, label, img, line, chips=""):
    """One home service card: photo (about 2/3 of the card, decorative link) and one line of live text with its link."""
    col = PANEL_COL.get(href, "#7b00ff")
    txt = SVC_TEXT.get(href, "var(--b4-text)")
    return (f'<article class="svc__card" style="--pc:{col};--pct:{txt}">'
            f'<a class="svc__media" href="{P}{href}" tabindex="-1" aria-hidden="true" data-cursor="view">{img}'
            f'<span class="svc__scrim" aria-hidden="true"></span>{chips}</a>'
            f'<a class="svc__body" href="{P}{href}" data-cursor="view">'
            f'<h3 class="svc__title display">{label}</h3>'
            f'<p class="svc__line">{line}</p>'
            f'<span class="svc__more">Explore {label}</span></a></article>')


def scene(P, kind, title_html, text, img, sec_id):
    return (f'<section class="scene scene--{kind}" aria-labelledby="{sec_id}" data-scene="{kind}">'
            f'<div class="scene__media">{img}</div><div class="scene__scrim" aria-hidden="true"></div>'
            f'<div class="scene__copy shell"><h2 id="{sec_id}" class="scene__title display">{title_html}</h2>'
            f'<p class="scene__text" data-words>{split_words(text)}</p></div></section>')


# ---------- page bodies ----------

def body_home(c):
    P = c["P"]
    hero = f"""<section class="hero hero--home" data-universe-zone aria-labelledby="hero-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell hero__shell">
    <div class="hero__copy">
      <h1 id="hero-title" class="hero__title display">
        <span class="hl">{split_chars("Powerful Software.")}</span>
        <span class="hl">{split_chars("Proven Marketing.")}</span>
        <span class="hl">{split_chars("Real Growth.")}</span>
      </h1>
      <p class="hero__line">Operating and supporting clients across 25+ countries.</p>
      <div class="hero__btn">{btn("Get in contact with us", P + "contact.html", "primary", "lg", " data-magnetic")}</div>
    </div>
  </div>
</section>"""

    card_text = {
        "marketing.html": ("Marketing", "Work with professional problem solvers who deliver fast results and support you around the clock.", ""),
        "crm.html": ("CRM", "We prioritize your growth by delivering robust CRM solutions tailored to your business needs. Close deals faster, automate tedious tasks, and keep track of your pipelines with ease.",
                     '<span class="svc__chips" aria-hidden="true"><span class="chip">New Leads</span>'
                     '<span class="chip chip--progress">In Progress</span><span class="chip chip--closed">Closed</span></span>'),
        "web-design.html": ("Web Design &amp; Development", "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.", ""),
        "social-media.html": ("Social Media Management", "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.", ""),
        "photo-video.html": ("Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", ""),
    }
    cards = "".join(svc_card(P, href, card_text[href][0], svc_photo(P, href), card_text[href][1], card_text[href][2])
                    for href in SVC_ORDER)
    services = f"""<section class="svc" data-universe-zone aria-labelledby="svc-title">
  <div class="shell svc__head"><h2 id="svc-title" class="display">Services</h2></div>
  <div class="shell svc__track">{cards}</div>
</section>"""

    scenes = (
        scene(P, "web", '<a href="web-design.html"><span>Web Design &amp;</span> <span>Development</span></a>',
              "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.",
              hd(P, "webdesign-scene", SZ_FULL), "sc-web")
        + scene(P, "social", '<a href="social-media.html"><span class="st-a">Social Media</span> <span class="st-b">Management</span></a>',
                "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.",
                hd(P, "social-scene", SZ_FULL), "sc-social")
        + scene(P, "photo", '<a href="photo-video.html"><span>Photo &amp; Video</span> <span>Production</span></a>',
                "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.",
                pic(P, "gallery-05", SZ_FULL, pos="50% 45%", alt_override=""), "sc-photo")
    )

    reel_items = "".join(
        f'<a class="strip__item lb" href="{P}images/gallery/{s}-1600.webp" data-cursor="view">{pic(P, s, SZ_REEL)}</a>'
        for s in HOME_REEL)
    strip = f"""<section class="strip" aria-labelledby="strip-title">
  <div class="strip__track" role="region" aria-labelledby="strip-title" tabindex="0" data-gallery>
    <div class="strip__head">
      <h2 id="strip-title" class="display">Professional Photos, Lasting Impressions</h2>
      <p class="lead">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>
    </div>
    {reel_items}
    <a class="strip__end" href="{P}photo-video.html" data-magnetic data-cursor="view"><span>Photo &amp; Video Production</span></a>
  </div>
</section>"""

    crm = f"""<section class="sec" aria-labelledby="crm-title">
  <div class="shell head head--split">
    <h2 id="crm-title">Everything in One Place</h2>
    <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
  </div>
  {roller(ROLLER_ITEMS)}
  <div class="shell">
    {spec([
        ("CRM System", ["See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines"]),
        ("Automations", ["Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees"]),
        ("Sites &amp; Forms", ["Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes"]),
        ("Other Tools", ["Custom Calendars", "Communities", "Drag &amp; Drop emails"]),
        ("Ecommerce", ["Payments", "Inventory management", "Client billing", "Invoicing tools"]),
        ("Mobile App", ["Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard"]),
    ])}
    <div class="btn-row btn-row--start">
      {btn("View Pricing", P + "crm.html#pricing", "primary")}
      {btn("CRM", P + "crm.html", "ghost")}
      {sticker("7-Days Free Trial", "6deg")}
    </div>
  </div>
</section>"""

    prompt = ('"Generate a high-converting landing page for a modern marketing agency. Use a clean light theme, '
              'a bold headline, and a lead capture form in the hero section."')
    tiles = "".join(
        f'<div class="ai__tile" data-tilt><h3 class="display">{t}</h3><ul>'
        + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"
        for t, items in [
            ("Instant Generation", ["Turn ideas into live pages", "No technical skills needed", "Bypass development time"]),
            ("Smart Responsive Design", ["Flawless on every screen", "Automatic mobile scaling", "Perfect fluid grids"]),
            ("Conversion-Focused Copy", ["Persuasive sales text", "Tailored to your industry", "Drives immediate action"]),
            ("Chat-Driven Tweaks", ["Refine via simple chat", "Change styles instantly", "Real-time visual feedback"]),
            ("Built-In Automation", ["Direct CRM connection", "Capture leads instantly", "Launch workflows on day one"]),
        ])
    ai = f"""<section class="sec ai" aria-labelledby="ai-title">
  <div class="shell">
    <div class="ai__grid">
      <div class="ai__text">
        <h2 id="ai-title">Stop Coding. Start Creating with Buldiy AI.</h2>
        <p class="lead">Meet your new intelligent assistant. Transform simple text prompts into fully responsive, conversion-ready websites in seconds.</p>
        <div class="btn-row">{btn("Explore Features", LIVE + "buldiy-ai", "primary", "", " data-magnetic")}</div>
      </div>
      <div class="ai__window window">
        <div class="ai__bar" aria-hidden="true"></div>
        <div class="ai__body">
          <p class="prompt" data-words>{split_words(prompt)}</p>
          <p class="ai__status"><img src="{P}images/brand/logo-buldiy.webp" width="400" height="400" alt="" decoding="async" loading="lazy"><span>Generating your website...</span></p>
        </div>
      </div>
    </div>
    <div class="ai__tiles">{tiles}</div>
  </div>
</section>"""
    return hero + services + marquee(P) + scenes + strip + crm + ai + lightbox_html(P) + cta_burst(P)


def body_marketing(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--marketing" data-universe-zone aria-labelledby="hero-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display">{split_chars("Build Your Brand’s Future")}</h1>
      <p class="lead">Work with professional problem solvers who deliver fast results and support you around the clock.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", " data-magnetic")}</div>
    </div>
    <div class="grid-split__media">
      <div class="fan" data-tilt>
        <div class="fan__card">{pic(P, "gallery-02", "(min-width: 1024px) 280px, 42vw", eager=True)}</div>
        <div class="fan__card">{pic(P, "gallery-05", "(min-width: 1024px) 280px, 42vw")}</div>
        <div class="fan__card">{pic(P, "gallery-04", "(min-width: 1024px) 280px, 42vw")}</div>
      </div>
      <div class="sheet-more">{link("Photo &amp; Video Production", P + "photo-video.html")}</div>
    </div>
  </div>
</section>"""

    statement = f"""<section class="sec" aria-labelledby="reach-title">
  <div class="shell grid-split">
    <h2 id="reach-title" class="grid-split__text display">Reach More, Stress Less</h2>
    <div class="grid-split__media"><p class="stmt" data-words>{split_words("Let Buldiy handle your social media and run your website so you can stay focused on running your business. We boost your visibility, strengthen your image, and help you reach your goals, without added stress.")}</p></div>
  </div>
</section>"""

    cards = [
        ("web-design.html", "Web Design &amp; Development", "Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.", hd(P, "webdesign-pro", SZ_CARD)),
        ("social-media.html", "Social Media Management", "Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.", hd(P, "social-pro", SZ_CARD, pos="60% 50%")),
        ("photo-video.html", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", pic(P, "gallery-12", SZ_CARD)),
    ]
    stack = "".join(
        f'<li><a class="stack__card" href="{P}{href}" style="--i:{i}" data-cursor="view">'
        f'<div class="stack__photo">{img}</div><div class="stack__copy"><h3 class="display"><span>{label}</span></h3>'
        f'<p>{text}</p></div><span class="stack__dim" aria-hidden="true"></span></a></li>'
        for i, (href, label, text, img) in enumerate(cards))
    services = f"""<section class="sec" aria-labelledby="services-title">
  <div class="shell">
    <div class="head"><h2 id="services-title">Services</h2></div>
    <ul class="stack">{stack}</ul>
  </div>
</section>"""

    faq = f"""<section class="sec sec--deep" aria-labelledby="faq-title">
  <div class="shell grid-faq">
    <div class="grid-faq__head">
      <h2 id="faq-title">Marketing Services 101</h2>
      <div class="btn-row"><a class="btn btn--ghost" href="{P}contact.html"><span class="btn__label">Get in contact with us</span></a></div>
    </div>
    <div class="grid-faq__list">{accordion(faq_items())}</div>
  </div>
</section>"""
    return hero + statement + marquee(P) + services + faq + cta_burst(P, "marketing")


def body_web(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--web" aria-labelledby="hero-title">
  <div class="shell"><div class="hero__copy">
    <h1 id="hero-title" class="page-title display">{split_chars("Web Design & Development")}</h1>
    <p class="lead">We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.</p>
    <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", " data-magnetic")}</div>
  </div></div>
  <div class="frame">{hd_wide(P, "webdesign-pro", SZ_FULL, eager=True, cls="frame__img")}<span class="frame__scrim" aria-hidden="true"></span></div>
</section>"""

    statement = f"""<section class="sec">
  <div class="shell"><p class="stmt" data-words>{split_words("Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.")}</p></div>
</section>"""

    includes = f"""<section class="sec sec--deep">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <p class="visually-hidden">Includes</p>
      <div class="tiles">{tile("globe", "tile--big tile--blue")}{tile("server", "tile--big tile--blue")}{tile("mail", "tile--big tile--blue")}</div>
      <p class="includes-line display">Includes domain name management, hosting and email services.</p>
    </div>
    <div class="grid-split__media">
      <p class="lead">Secure your unique online identity effortlessly. We offer seamless domain registration, transfer, and management services, ensuring your digital real estate is always protected, active, and perfectly routed.</p>
    </div>
  </div>
</section>"""

    qa_sec = f"""<section class="sec" aria-labelledby="qa-title">
  <div class="shell">
    <article class="qa"><h2 id="qa-title" class="qa__q">Do you design and develop websites/funnels?</h2><p class="qa__a">Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads.</p></article>
  </div>
</section>"""
    return hero + statement + includes + qa_sec + cta_burst(P, "web-design")


def body_social(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--social" aria-labelledby="hero-title">
  <div class="hero__visual-social">{hd_wide(P, "social-pro", SZ_FULL, eager=True)}<span class="hero__scrim" aria-hidden="true"></span></div>
  <div class="shell"><div class="hero__copy">
    <h1 id="hero-title" class="page-title display"><span class="st-a">Social Media</span> <span class="st-b">Management</span></h1>
    <p class="lead">We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.</p>
    <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", " data-magnetic")}</div>
  </div></div>
</section>"""

    statement = f"""<section class="sec">
  <div class="shell"><p class="stmt" data-words>{split_words("Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.")}</p></div>
</section>"""

    qa_sec = f"""<section class="sec sec--deep" aria-labelledby="qa-title">
  <div class="shell grid-split">
    <figure class="grid-split__text tilt-card" data-tilt>{hd(P, "social-qa", "(min-width: 1024px) 472px, 100vw", cls="tilt-card__img")}</figure>
    <div class="grid-split__media">
      <article class="qa"><h2 id="qa-title" class="qa__q">How can social media management services help my business?</h2><p class="qa__a">Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively.</p></article>
    </div>
  </div>
</section>"""
    return hero + statement + qa_sec + cta_burst(P, "social-media")


def lightbox_html(P):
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
    hero = f"""<section class="hero hero--inner hero--photo" data-universe-zone aria-labelledby="hero-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display">{split_chars("Photo & Video Production")}</h1>
      <p class="lead">We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", " data-magnetic")}</div>
    </div>
    <div class="grid-split__media collage" data-tilt>
      <figure>{pic(P, "gallery-05", "(min-width: 1024px) 280px, 42vw", eager=True)}</figure>
      <figure>{pic(P, "gallery-03", "(min-width: 1024px) 280px, 42vw")}</figure>
      <figure>{pic(P, "gallery-04", "(min-width: 1024px) 280px, 42vw")}</figure>
    </div>
  </div>
</section>"""

    photos = [g[0] for g in GALLERY_PHOTOS]
    reel_items = "".join(
        f'<a class="reel__item lb" href="{P}images/gallery/{s}-1600.webp" data-cursor="view">{pic(P, s, SZ_REEL)}</a>'
        for s in photos)
    gallery = f"""<section class="reel sec--deep" aria-labelledby="gallery-title">
  <div class="shell head head--split">
    <h2 id="gallery-title">Professional Photos, Lasting Impressions</h2>
    <p class="lead">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>
  </div>
  <div class="reel--desk">
    <div class="reel__track" role="region" aria-labelledby="gallery-title" tabindex="0" data-gallery>{reel_items}</div>
  </div>
  <div class="reel__mobile shell">{sheet(P, photos, eager_count=2)}</div>
</section>"""
    return hero + gallery + lightbox_html(P) + cta_burst(P, "photo-video")


MOD_LABEL = {"crm": "CRM System", "auto": "Automations", "shop": "Ecommerce", "cal": "Scheduling", "fin": "Financials"}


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
        '</div></li></ol>'
    )
    foot = (
        '<div class="window__foot">'
        f'<span class="window__seg is-on">{svg("mail")}Marketing</span>'
        f'<span class="window__seg">{svg("zap")}CRM Sync</span>'
        f'<span class="window__seg">{svg("coin")}Sales Closure</span>'
        "</div>"
    )
    workflow_win = win(logo_img(P, "", size=400, lazy=True) + '<p class="window__title">Marketing Workflow</p>',
                       workflow, cls=" mock mock--flow", mock=True, foot=foot)
    product_body = (
        '<div class="prod"><p class="prod__name">Asus Rog Strix G16</p>'
        '<p class="prod__spec">16" WUXGA IPS (Intel Core Ultra 9-275HX/32GB/1TB/RTX 5080).</p>'
        '<dl class="price-rows">'
        '<div><dt>Price</dt><dd>3.599,00 €</dd></div>'
        '<div><dt>VAT (19%)</dt><dd>683,81 €</dd></div>'
        '<div><dt>Customs</dt><dd>341,91 €</dd></div>'
        '<div class="price-rows__total"><dt>Final Price</dt><dd>4.282,81 €</dd></div></dl>'
        '<p class="prod__h">Hardware Specifications</p>'
        '<dl class="spec-cells">'
        '<div><dt>Refresh Rate</dt><dd>240Hz</dd></div>'
        '<div><dt>Memory</dt><dd>32GB</dd></div>'
        '<div><dt>Storage</dt><dd>1TB</dd></div>'
        '<div><dt>Weight</dt><dd>2.4kg</dd></div></dl></div>'
    )
    product_win = win(logo_img(P, "", size=400, lazy=True) + '<p class="window__sku">SKU: 2077359</p>',
                      product_body, cls=" mock mock--product", mock=True)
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
    sched_win = win(logo_img(P, "", size=400, lazy=True) + '<p class="window__title">Autonomous Scheduler</p>',
                    '<div class="cal">' + "".join(cal) + "</div>", cls=" mock mock--cal", mock=True)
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
        for ini, name, item, amt in sales_rows) + "</ul>"
    sales_win = win(logo_img(P, "", size=400, lazy=True) + '<p class="chip-count"><span>3</span> <span>Sales</span></p>',
                    sales_body, cls=" mock mock--sales", mock=True)
    panels = [
        ("crm", "Organize. Track. Connect.",
         "Track New Leads, In Progress setups, and Closed accounts. Keep your entire sales pipeline visible at a glance with interactive drag-and-drop boards.",
         board(P, lazy=True, mock=True)),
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
        f'<div class="modules__panel" id="panel-{k}"><div class="modules__text">{sticker(MOD_LABEL[k], "-4deg")}<h3>{h}</h3>'
        f'<p>{p}</p></div><div class="modules__mock">{mock}</div></div>'
        for k, h, p, mock in panels)
    return f'<div class="modules" data-tabs><div class="modules__tabs">{tab_html}</div>{panel_html}</div>'


def body_crm(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--crm" data-universe-zone aria-labelledby="hero-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display">{split_chars("Everything in One Place")}</h1>
      <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
      <div class="btn-row">{btn("View Pricing", "#pricing", "primary", "lg", " data-magnetic")}</div>
    </div>
    <div class="grid-split__media hero__board" data-tilt>{board(P, lazy=False)}</div>
  </div>
</section>"""

    modules = f"""<section class="sec" aria-labelledby="modules-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="modules-title">Manage Clients, Bookings, And Sales Effortlessly</h2>
      <p class="lead">Run your business from one powerful platform designed to keep everything organized and accessible. Our software helps you manage clients, track bookings, monitor sales, and stay in control of your daily operations with ease.</p>
    </div>
    {modules_block(P)}
    <div class="btn-row btn-row--start">{btn("View Pricing", "#pricing", "ghost")}</div>
  </div>
</section>"""

    included = f"""<section class="sec sec--deep" aria-labelledby="inc-title">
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
        + "</ul>")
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
    pricing = f"""<section class="sec sec--deep" id="pricing" aria-labelledby="pricing-title">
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

    app = f"""<section class="sec" aria-labelledby="app-title">
  <div class="shell grid-split">
    <div class="grid-split__text"><h2 id="app-title">Your All-In-One Mobile Lead Management App</h2></div>
    <div class="grid-split__media">
      <p class="lead">Buldiy Marketing gives you a powerful mobile Lead Connector that keeps everything you need on the go. Make calls, send messages, manage conversations, and stay connected with clients from one simple interface. View bookings, track form submissions, and keep your workflow running smoothly wherever you are.</p>
      <p class="lead" style="margin-top: 16px">Stay on top of your pipeline with built-in email and SMS tools for fast, professional outreach. Every lead is organized in a clean dashboard so you can instantly see who needs attention. Buldiy Marketing’s mobile app makes managing your business easier and more effective anytime, anywhere.</p>
      <div class="btn-row" style="margin-top: 24px">
        {btn("Download on the App Store", "https://apps.apple.com/us/app/lead-connector/id1564302502", "ghost")}
        {btn("GET IT ON Google Play", "https://play.google.com/store/apps/details?id=com.LeadConnector", "ghost")}
      </div>
    </div>
  </div>
</section>"""
    return hero + modules + included + pricing + app


def body_contact(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--contact" data-universe-zone aria-labelledby="hero-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell"><div class="hero__copy">
    <h1 id="hero-title" class="page-title display">{split_chars("We’re Ready To Help You")}</h1>
    <p class="lead">Have a question or idea? Reach out, our team’s ready to listen.</p>
  </div></div>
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
        for href, icon, label in rows)
    info = f"""<section class="sec" aria-labelledby="here-title">
  <div class="shell grid-contact">
    <div class="grid-contact__help">
      <h2 id="here-title">We’re Here to Help</h2>
      <h3 class="h3-sub">Get in Touch with Us Today</h3>
      <p class="lead">Quick, friendly support - always ready to help!</p>
      <p class="lead">For marketing clients, please call any of your group (Viber or WhatsApp) members, or simply call us at <a href="tel:+35722522303">+357 22 522303</a>. For software support, you can always call our CY or US phone number to reach out to us.</p>
      <p class="office">Our main office is located in Nicosia, where our core team collaborates and manages daily operations.</p>
      <div class="btn-row" style="margin-top: 24px">{btn("Get in contact with us", LIVE_CONTACT, "primary", "lg", " data-magnetic")}</div>
    </div>
    <div class="grid-contact__dir">
      <div class="postcard" data-tilt>{hd(P, "contact-postcard", "(min-width: 1024px) 400px, 100vw")}</div>
      <h3 class="h3-sub">Contact Info</h3>
      <ul class="dir">{rows_html}</ul>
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
    lis = "".join(f'<li><a class="svc-nav__link" href="{href}">{label}</a></li>' for href, label in items)
    return f"""<section class="nf" aria-labelledby="nf-title">
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell nf__inner">
    <p class="nf__code" aria-hidden="true">404</p>
    <h1 id="nf-title" class="nf__title display">Page not found</h1>
    <nav aria-label="Pages"><ul class="svc-nav__list">{lis}</ul></nav>
  </div>
</section>"""


# (file, active, title, description, body fn, og image path, og w, og h, data-page)
# OG and Twitter images (v4.3): 1200x630 JPG from tools/make_og.py. Marketing and photo keep their own gallery photos.
OG_BASE = "images/stock-hd/og/"
PAGES = [
    ("index.html", "home", "Buldiy Marketing | Powerful Software. Proven Marketing. Real Growth.",
     "Powerful Software. Proven Marketing. Real Growth. Operating and supporting clients across 25+ countries.",
     body_home, OG_BASE + "og-home-1200x630.jpg", 1200, 630, "index"),
    ("marketing.html", "marketing", "Marketing | Buldiy Marketing",
     "Work with professional problem solvers who deliver fast results and support you around the clock.",
     body_marketing, "images/gallery/gallery-05-1600.webp", 1198, 1600, "marketing"),
    ("crm.html", "crm", "CRM | Buldiy Marketing",
     "Access your full suite of tools to build, launch, and scale your marketing.",
     body_crm, OG_BASE + "og-crm-1200x630.jpg", 1200, 630, "crm"),
    ("web-design.html", "web-design", "Web Design &amp; Development | Buldiy Marketing",
     "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.",
     body_web, OG_BASE + "webdesign-hero-1200x630.jpg", 1200, 630, "web"),
    ("social-media.html", "social-media", "Social Media Management | Buldiy Marketing",
     "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.",
     body_social, OG_BASE + "social-hero-1200x630.jpg", 1200, 630, "social"),
    ("photo-video.html", "photo-video", "Photo &amp; Video Production | Buldiy Marketing",
     "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.",
     body_photo, "images/gallery/gallery-02-1600.webp", 1066, 1600, "photo"),
    ("contact.html", "contact", "Contact | Buldiy Marketing",
     "Have a question or idea? Reach out, our team’s ready to listen.",
     body_contact, OG_BASE + "contact-postcard-1200x630.jpg", 1200, 630, "contact"),
]


def ctx(file, active, absolute=False):
    P = "/buldiy-website/" if absolute else ""
    return {"file": file, "active": active, "P": P}


def canon(file):
    return SITE if file == "index.html" else SITE + file


def page(c, title, desc, body, canonical=None, og=None, noindex=False, body_key="", home=False):
    P = c["P"]
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="color-scheme" content="light dark">',
        '<meta name="theme-color" content="#05061a" media="(prefers-color-scheme: dark)">',
        '<meta name="theme-color" content="#f7f8fc" media="(prefers-color-scheme: light)">',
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
    home_attr = ' data-home="1"' if home else ""
    head += [
        f'<link rel="icon" href="{P}images/brand/logo-buldiy.png" type="image/png">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link rel="stylesheet" href="{FONT_URL}">',
        "<script" + home_attr + ">(function(d){var h=d.documentElement;if(!('noModule' in HTMLScriptElement.prototype))return;h.classList.add('js');"
        "if(d.currentScript.dataset.home){try{var r=matchMedia('(prefers-reduced-motion: reduce)').matches;"
        "if(!r&&!sessionStorage.getItem('b4-intro')&&localStorage.getItem('b4-motion')!=='off'){h.classList.add('intro');sessionStorage.setItem('b4-intro','1');}}catch(e){}}})(document)</script>",
        f'<link rel="stylesheet" href="{P}css/site.css">',
        '<script type="importmap">{"imports":{"three":"' + (P or "./") + 'vendor/three/three.module.min.js","three/addons/":"' + (P or "./") + 'vendor/three/addons/"}}</script>',
        f'<script type="module" src="{P}js/main.js"></script>',
    ]
    head_html = "\n  ".join(head)
    intro = intro_html() if home else ""
    return (
        f"<!-- {c['file']} - {VER} - {DATE} -->\n"
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n  ' + head_html + f'\n</head>\n<body data-page="{body_key}">\n'
        '<a class="skip-link" href="#main">Skip to content</a>\n'
        + intro + "\n"
        + '<div class="bg-glow" aria-hidden="true"></div>\n'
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
JS_DIR = os.path.join(OUT, "js")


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


def js_sources():
    out = []
    for root, _dirs, files in os.walk(JS_DIR):
        for name in files:
            if name.endswith(".js") and not (root.endswith(os.sep + "three") and name == "b-path.js"):
                with open(os.path.join(root, name), encoding="utf-8") as f:
                    out.append(f.read())
    return "".join(out)


def build_assets(html_blobs):
    js = js_sources()
    corpus = set(re.findall(r"[A-Za-z_][\w-]*", js + "".join(html_blobs)))
    with open(CSS_SRC, encoding="utf-8") as f:
        src = f.read()
    header_line = "/* site.css - " + VER + " - " + DATE + " */\n"
    write(CSS_OUT, header_line + minify_css(src, corpus).rstrip() + "\n")
    print("wrote css/site.css", os.path.getsize(CSS_OUT), "bytes")


def write_b_path_js():
    body = "export const STROKES = " + repr_js(B_STROKES) + ";\n"
    write(os.path.join(OUT, "js", "three", "b-path.js"),
          f"// b-path.js - {VER} - {DATE} (generated by tools/build.py, do not edit)\n" + body)


def repr_js(obj):
    if isinstance(obj, dict):
        return "{" + ", ".join(f"{k}: {repr_js(v)}" for k, v in obj.items()) + "}"
    if isinstance(obj, list):
        return "[" + ", ".join(repr_js(v) for v in obj) + "]"
    if isinstance(obj, str):
        return '"' + obj + '"'
    return repr(obj)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def trace_html():
    paths = f'<path d="{B_D["ribbon"]}"/><path d="{B_D["stem"]}"/>'
    return ('<!-- trace-b.html - v4.4.0 - 2026-12-18 -->'
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>trace-b (dev, not linked)</title>'
            '<meta name="robots" content="noindex"></head><body style="margin:0;background:#05061a">'
            '<div style="position:relative;width:600px;height:600px">'
            '<img src="../images/brand/logo-buldiy.webp" width="600" height="600" style="position:absolute;inset:0;width:600px;height:600px" alt="">'
            '<svg viewBox="0 0 1000 1000" style="position:absolute;inset:0;width:600px;height:600px;opacity:.6">'
            f'<g fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg></div></body></html>\n')


def main():
    blobs = []
    for file, active, title, desc, body_fn, og_path, og_w, og_h, key in PAGES:
        _IDX[0] = 0
        c = ctx(file, active)
        html = page(c, title, desc, body_fn(c), canonical=canon(file), og=(og_path, og_w, og_h),
                    body_key=key, home=(file == "index.html"))
        blobs.append(html)
        write(os.path.join(OUT, file), html)
        print("wrote", file)

    _IDX[0] = 0
    c404 = ctx("404.html", None, absolute=True)
    html404 = page(c404, "Page not found | Buldiy Marketing", "", body_404(c404), noindex=True, body_key="404")
    blobs.append(html404)
    write(os.path.join(OUT, "404.html"), html404)
    print("wrote 404.html")
    write_b_path_js()
    write(os.path.join(OUT, "tools", "trace-b.html"), trace_html())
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
    write(os.path.join(OUT, "robots.txt"),
          f"# robots.txt - {VER} - {DATE}\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    write(os.path.join(OUT, ".nojekyll"), "")
    print("wrote sitemap.xml, robots.txt, .nojekyll")


if __name__ == "__main__":
    main()
