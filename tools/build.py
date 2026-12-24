# build.py - v4.5.0 - 2026-12-24 (final round 2: light only, no pause buttons, reduced motion = fades)
import json
import os
import re

OUT = "C:/Buldiy/buldiy-website"
VER = "v5.0.0"
DATE = "2026-12-24"
SITE = "https://abdulhadi089.github.io/buldiy-website/"
SITE_NAME = "Buldiy Marketing"
LIVE = "https://buldiymarketing.com/"
LIVE_CONTACT = LIVE + "contact"  # the live GHL form: the fallback link of the contact form slot (FORM_SLOTS) only.
LIVE_AFFILIATE_LOGIN = "https://buldiymarketing.app.clientclub.net/"  # live Affiliate Login (an allowed external link)
CRM_PRICING = "crm.html#pricing"  # Buldiy AI buttons: the local CRM pricing (the live #buldiy-pricing anchor is not on the local CRM page)
from html import escape as hesc
LOGIN = "https://app.buldiymarketing.com/"
INSTA = "https://www.instagram.com/buldiy.ltd/"
FONT_URL = ("https://fonts.googleapis.com/css2?family=Gabarito:wght@500..800"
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
SZ_GAL = "(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw"   # v4.5 marketing gallery: three across at 1024 px, two at 640
SZ_HALF = "(min-width: 1024px) 46vw, 100vw"   # v4.5 slot beside a text column
SZ_HERO_SLOT = "(min-width: 1024px) 46vw, 100vw"

SERVICES = [
    ("web-design.html", "Web Design &amp; Development", "web-design"),
    ("social-media.html", "Social Media Management", "social-media"),
    ("photo-video.html", "Photo &amp; Video Production", "photo-video"),
    ("marketing.html", "Marketing", "marketing"),
]

# ---------- v4.5.0: form slots, photo slots (placeholders), legal documents, marketing gallery ----------
# FORM_SLOTS: one entry per form (v4.5.0, the GHL forms of the live site, embedded). "embed": the iframe URL (api.leadconnectorhq.com,
# listed in tests/links); "min_h": the iframe's minimum height in px (the GHL form grows inside it, no scroll lock); "fallback": the live
# page with the same form, linked under the iframe for no-JS or a blocked iframe; "label": that link's text.
# A form with "embed": "" falls back to a button to the live form page (no iframe).
FORM_SLOTS = {
    "careers-apply": {"title": "Careers application form", "embed": "https://api.leadconnectorhq.com/widget/form/j9MLPgVnwnegCTXbMcF2",
                      "anchor": "join-the-team", "fallback": LIVE + "careers",
                      "label": "Open the application form"},
    "affiliate-signup": {"title": "Affiliate sign-up form", "embed": "https://api.leadconnectorhq.com/widget/form/PFI1XUOiQpXaqL5n7y25",
                         "anchor": "affiliate-signup", "fallback": LIVE + "become-an-affiliate#form-77sdYDJStW",
                         "label": "Open the sign-up form"},
    "contact": {"title": "Contact form", "embed": "https://api.leadconnectorhq.com/widget/form/h9fnQ2tbC63go9QIFGke",
                "anchor": "", "fallback": LIVE_CONTACT,
                "label": "Open the contact form"},
}

# PHOTO_PLACEHOLDERS: one entry per photo still to come. "ready": False draws an empty tinted block (no image is requested, so
# nothing breaks). When the files exist ({slug}-800/-1600/-2400.webp for "tall" 4:5, {slug}-wide-800/-1600/-2400.webp for "wide"
# 16:10, in images/stock-hd/), set "ready": True and add the credit to CREDITS.md.
PHOTO_PLACEHOLDERS = {
    "careers-hero":    {"kind": "wide", "ready": True, "pos": "50% 50%"},     # team at an office table; the wide crop keeps the person at the right edge
    "careers-culture": {"kind": "tall", "ready": True, "pos": "50% 50%"},        # woman on a laptop at a cafe
    "ai-hero":         {"kind": "wide", "ready": True, "pos": "50% 50%"},        # woman coding on a large screen
    "ai-detail":       {"kind": "tall", "ready": True, "pos": "50% 50%"},        # hands on a laptop, top-down, dark room
}
PH_DIMS = {"tall": (800, 1000), "wide": (800, 500)}


def photo_slot(P, key, sizes, eager=False, cls=""):
    """Photo from PHOTO_PLACEHOLDERS: the image once ready, else an empty decorative block with the same shape."""
    d = PHOTO_PLACEHOLDERS[key]
    c = f" {cls}" if cls else ""
    if not d["ready"]:
        return f'<span class="ph ph--{d["kind"]}{c}" data-slot="{key}" aria-hidden="true"></span>'
    base = f"{P}images/stock-hd/{key}" + ("" if d["kind"] == "tall" else "-wide")
    w8, h8 = PH_DIMS[d["kind"]]
    st = f' style="object-position: {d["pos"]}"' if d["pos"] != "50% 50%" else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    cattr = f' class="{cls.strip()}"' if cls.strip() else ''
    return (f'<img{cattr} src="{base}-1600.webp" srcset="{base}-800.webp 800w, {base}-1600.webp 1600w, '
            f'{base}-2400.webp 2400w" sizes="{sizes}" width="{w8}" height="{h8}" alt="" decoding="async" {load}{st}>')


def form_slot(P, key, cls=""):
    """Form slot: the GHL iframe (white card, min height, fallback link under it); a button when no embed is set."""
    f = FORM_SLOTS[key]
    c = f" {cls}" if cls else ""
    if f["embed"]:
        return (f'<div class="formslot formslot--{key}{c}"><div class="formslot__card">'
                f'<iframe class="formslot__frame" src="{f["embed"]}" title="{f["title"]}" loading="lazy"></iframe></div>'
                f'<p class="formslot__fallback"><a class="link" href="{f["fallback"]}">{f["label"]}</a></p></div>')
    return f'<div class="formslot formslot--fallback{c}">{btn(f["label"], f["fallback"], "primary", "lg", "")}</div>'


def cta_live(P, title, body, buttons, sec_id):
    """Closing panel with live text only (v5 CTA panel)."""
    return f"""<section class="cta" data-loop aria-labelledby="{sec_id}">
  <div class="shell cta__panel">
    {cta_panel_b(P)}
    <h2 class="cta__title display" id="{sec_id}" data-r="words">{split_words(title)}</h2>
    <p class="cta__body" data-r="up">{body}</p>
    <div class="btn-row btn-row--center" data-r="up">{buttons}</div>
  </div>
</section>"""


def slot_hero(P, cls, title_html, lead, buttons, slot, sizes):
    """Inner hero with a photo slot on the right (the poster is not drawn here, so the slot is not covered)."""
    return f"""<section class="hero hero--inner {cls}" data-loop aria-labelledby="hero-title">
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display">{title_html}</h1>
      <p class="lead" data-r="up">{lead}</p>
      <div class="btn-row">{buttons}</div>
    </div>
    <div class="grid-split__media slot" data-r="photo">{photo_slot(P, slot, sizes, eager=True)}</div>
  </div>
</section>"""


def poster_hero(P, cls, title_html, lead, buttons):
    """v5 inner hero: copy on the left, the floating logo B on the right (a single column on phones)."""
    return f"""<section class="hero hero--inner {cls}" data-loop aria-labelledby="hero-title">
  <div class="shell hero__grid">
    <div class="hero__copy">
      <h1 id="hero-title" class="page-title display" data-r="words">{title_html}</h1>
      <p class="lead" data-r="up">{lead}</p>
      <div class="btn-row" data-r="up">{buttons}</div>
    </div>
    <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  </div>
</section>"""


# Legal documents: tools/legal/{key}.txt (verbatim from the live site; swap the file to swap the text).
# Format: "# " document title; "Last Updated: ..." line; "## " section heading (numbered); "• " bullet; any other line is a paragraph.
# "[[words]]" links those words to contact.html (the words themselves do not change).
LEGAL_DIR = os.path.join(OUT, "tools", "legal")
LEGAL_TOC_MIN = 5   # table of contents when a document has this many sections or more


def legal_doc(P, key):
    with open(os.path.join(LEGAL_DIR, key + ".txt"), encoding="utf-8") as f:
        lines = [l.rstrip("\n") for l in f if l.strip()]
    title, updated, sections, blocks, ul = "", "", [], [], None
    for l in lines:
        if l.startswith("# "):
            title = l[2:]
        elif l.startswith("Last Updated:"):
            updated = l
        elif l.startswith("## "):
            ul = None
            sid = f"sec-{len(sections) + 1}"
            sections.append((sid, l[3:]))
            blocks.append(("h", l[3:], sid))
        elif l.startswith("• "):
            if ul is None:
                ul = []
                blocks.append(("ul", ul))
            ul.append(l[2:])
        else:
            ul = None
            blocks.append(("p", l, None))

    def inline(text):
        t = hesc(text, quote=False)
        return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<a href="{P}contact.html">{m.group(1)}</a>', t)

    body = []
    for b in blocks:
        if b[0] == "h":
            body.append(f'<h3 id="{b[2]}" class="legal__h">{inline(b[1])}</h3>')
        elif b[0] == "ul":
            body.append('<ul class="legal__list">' + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
        else:
            body.append(f'<p class="legal__p">{inline(b[1])}</p>')
    toc = ""
    if len(sections) >= LEGAL_TOC_MIN:
        items = "".join(f'<li><a href="#{sid}">{inline(name)}</a></li>' for sid, name in sections)
        toc = (f'<nav class="legal__toc" aria-labelledby="toc-title"><p id="toc-title" class="legal__toc-title">Contents</p>'
               f'<ol class="legal__toc-list">{items}</ol></nav>')
    upd = f'<p class="legal__updated">{inline(updated)}</p>' if updated else ""
    return (f'<section class="sec legal" aria-labelledby="doc-title"><div class="shell">'
            f'<article class="legal__doc"><h2 id="doc-title" class="legal__title">{inline(title)}</h2>{upd}{toc}'
            + "".join(body) + '</article></div></section>')


def body_legal(c, key, h1, lead):
    P = c["P"]
    hero = (f'<section class="hero hero--legal" aria-labelledby="hero-title"><div class="shell"><div class="hero__copy">'
            f'<h1 id="hero-title" class="page-title display">{h1}</h1><p class="lead" data-r="up">{lead}</p>'
            '</div></div></section>')
    return hero + legal_doc(P, key)


# Marketing gallery (v4.5.0): six of Buldiy's own photos (gallery-01..15, live order), in this order, a 3x2 grid. No stock
# photo is in the gallery (ui-direction-standalone.md, P-GAL). Each tile is a link to the lightbox (keyboard: Enter or Space).
MARKETING_GALLERY = [("own", "gallery-02"), ("own", "gallery-04"), ("own", "gallery-05"), ("own", "gallery-12"),
                     ("own", "gallery-03"), ("own", "gallery-10")]


def marketing_gallery(P):
    n = len(MARKETING_GALLERY)
    lis = []
    for i, (kind, stem) in enumerate(MARKETING_GALLERY, 1):
        if kind == "own":
            img = pic(P, stem, SZ_GAL, cls="gal__img")
            href = f"{P}images/gallery/{stem}-1600.webp"
        else:
            img = hd(P, stem, SZ_GAL, cls="gal__img")
            href = f"{P}images/stock-hd/{stem}-1600.webp"
        lis.append(f'<li class="gal__item" data-r="photo"><a class="gal__link lb" href="{href}" aria-label="View photo {i} of {n}">{img}</a></li>')
    return '<ul class="gal" data-gallery>' + "".join(lis) + "</ul>"


def marketing_gallery_section(P):
    return f"""<section class="sec" aria-labelledby="gallery-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="gallery-title">Professional Photos, Lasting Impressions</h2>
      <p class="lead" data-r="up">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>
    </div>
    {marketing_gallery(P)}
  </div>
</section>"""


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


def tile_pop(name):
    return tile(name, "tile--big tile--blue").replace('<span class="tile', '<span data-r="pop" class="tile', 1)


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


def split_words(text, kw=False):
    """Word spans; with kw=True the gradient words of a section heading get the kw class (KW_HEADS)."""
    marks = kw_indices(text) if kw else set()
    return " ".join(f'<span class="w kw">{w}</span>' if i in marks else f'<span class="w">{w}</span>'
                    for i, w in enumerate(text.split(" ")))


_PLAIN_H = re.compile(r'<h([12])([^>]*)>([^<]+)</h\1>')
_PLAIN_H3 = re.compile(r'<h3([^>]*)>([^<]+)</h3>')
# Gradient key words in section headings (theme, 2026-12-24). Key = the heading text as it reads; value = the words in
# the gradient (None = the whole heading). The CTA band headings stay white and the H1s are already gradient.
KW_HEADS = {
    "Services": None,
    "Reach More, Stress Less": None,
    "Everything in One Place": "One Place",
    "Stop Coding. Start Creating with Buldiy AI.": "Creating with Buldiy AI.",
    "Organize. Track. Connect.": None,
    "Automate. Simplify. Scale.": None,
    "Sell. Manage. Grow.": None,
    "Book. Sync. Meet.": None,
    "Bill. Collect. Expand.": None,
    "Simple Pricing, For All": "For All",
    "Your All-In-One Mobile Lead Management App": "Mobile Lead Management",
    "Marketing Services 101": "101",
    "Instant Results. Flawless Execution.": None,
    "Your Career at Buldiy Marketing": "Career",
    "Explore Roles": "Roles",
    "Hiring FAQ": "FAQ",
    "Your Affiliate Program Essentials": "Essentials",
}


def kw_indices(text):
    """Word positions of the gradient words in a heading (empty set when the heading has none)."""
    if text not in KW_HEADS:
        return set()
    words = text.split(" ")
    spec = KW_HEADS[text]
    if spec is None:
        return set(range(len(words)))
    sub = spec.split(" ")
    for i in range(len(words) - len(sub) + 1):
        if words[i:i + len(sub)] == sub:
            return set(range(i, i + len(sub)))
    return set()


def head_words(text, kw=False):
    """Heading for the word reveal (spec 5.2): the plain string for AT, the word spans hidden from it."""
    plain = re.sub(r"&(?!amp;|#\d+;|\w+;)", "&amp;", text)
    marks = kw_indices(text) if kw else set()
    words = " ".join(f'<span class="w kw">{w}</span>' if i in marks else f'<span class="w">{w}</span>'
                     for i, w in enumerate(text.split(" ")))
    return f'<span class="visually-hidden">{plain}</span><span aria-hidden="true">{words}</span>'


def words_headings(html, kw=True):
    """Every plain H1/H2 (no inner markup) gets data-r="words" (spec 9: words on H1 and H2)."""
    def rep_h(m):
        lvl, attrs, text = m.group(1), m.group(2), m.group(3)
        if "data-r=" in attrs:
            return m.group(0)
        return f'<h{lvl}{attrs} data-r="words">{head_words(text, kw=(kw and lvl == "2"))}</h{lvl}>'
    def rep_h3(m):
        attrs, text = m.group(1), m.group(2)
        marks = kw_indices(text) if kw else set()
        if not marks:
            return m.group(0)
        words = text.split(" ")
        inner = " ".join(f'<span class="kw">{w}</span>' if i in marks else w for i, w in enumerate(words))
        return f'<h3{attrs}>{inner}</h3>'
    return _PLAIN_H3.sub(rep_h3, _PLAIN_H.sub(rep_h, html))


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
    """v5: the logo B as a float with a light sweep (masked by the same image) and two tint blobs."""
    base = f"{P}images/brand/b-poster"
    return (f'<div class="stage-b" aria-hidden="true"><i class="blob blob--sky"></i><i class="blob blob--blush"></i>'
            f'<div class="b-float"><img class="{cls}" src="{base}-600.webp" '
            f'srcset="{base}-600.webp 600w, {base}-1200.webp 1200w" sizes="(min-width: 1024px) 40vw, 80vw" '
            'width="1200" height="1200" alt="" decoding="async">'
            '<span class="b-sweep"></span></div></div>')


def intro_html():
    return ""   # v5: no intro overlay


def marquee(P):
    labels = ["Web Design &amp; Development", "Social Media Management", "Photo &amp; Video Production",
              "CRM", "Buldiy AI", "Marketing"]
    sep = f'<img class="marquee__sep" src="{P}images/brand/logo-buldiy-120.webp" width="26" height="26" alt="" decoding="async">'
    items = "".join(f'<span class="marquee__item">{l}{sep}</span>' for l in labels)
    return ('<section class="marquee" aria-hidden="true">'
            f'<div class="marquee__row" data-loop>{items}{items}</div>'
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
    ai_cls = "hdr__link" + (" is-current" if act == "buldiy-ai" else "")
    careers_cls = "hdr__link" + (" is-current" if act == "careers" else "")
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
        <li class="hdr__item"><a class="{ai_cls}" href="{P}buldiy-ai.html"{cur(act, "buldiy-ai")}>Buldiy AI</a></li>
        <li class="hdr__item"><a class="{careers_cls}" href="{P}careers.html"{cur(act, "careers")}>Careers</a></li>
        <li class="hdr__item hdr__item--login"><a class="hdr__link hdr__login" href="{LOGIN}">Login</a></li>
      </ul>
    </nav>
    <a class="btn btn--primary btn--sm hdr__cta" href="{P}contact.html"><span class="btn__label">Contact</span></a>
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
        <li><a href="{P}careers.html">Careers</a></li>
        <li><a href="{P}contact.html">Contact</a></li>
      </ul>
    </nav>
    <nav class="ftr__col ftr__col--partner" aria-labelledby="f-partner">
      <h2 id="f-partner">Partner With Us</h2>
      <ul class="ftr__list">
        <li><a href="{LOGIN}">Login</a></li>
        <li><a href="{P}become-an-affiliate.html">Become An Affiliate</a></li>
        <li><a href="{P}affiliate-terms.html">Affiliate Legal Terms</a></li>
      </ul>
    </nav>
    <nav class="ftr__col ftr__col--services" aria-labelledby="f-services">
      <h2 id="f-services">Services</h2>
      <ul class="ftr__list">
        <li><a href="{P}web-design.html">Web Design &amp; Development</a></li>
        <li><a href="{P}social-media.html">Social Media Management</a></li>
        <li><a href="{P}photo-video.html">Photo &amp; Video Production</a></li>
        <li><a href="{P}crm.html">CRM</a></li>
        <li><a href="{P}buldiy-ai.html">Buldiy AI</a></li>
        <li><a href="{P}marketing.html">Marketing</a></li>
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
    <p>&copy; 2026 Buldiy Ltd. All rights reserved. Reg. Number: <span class="greek">ΗΕ 461255</span> | Cyprus Registry of Companies</p>
    <nav aria-label="Legal">
      <a href="{P}privacy-policy.html">Privacy Policy</a>
      <a href="{P}terms-and-conditions.html">Terms &amp; Conditions</a>
    </nav>
  </div>
</footer>"""


# ---------- shared blocks ----------

def cta_panel_b(P):
    base = f"{P}images/brand/b-poster"
    return ('<span class="cta__blobs" aria-hidden="true"><i class="blob blob--sky"></i><i class="blob blob--blush"></i></span>'
            f'<div class="cta__b" aria-hidden="true">'
            f'<img src="{base}-600.webp" srcset="{base}-600.webp 600w, {base}-1200.webp 1200w" sizes="150px" '
            'width="600" height="600" alt="" decoding="async" class="b-poster"></div>')


def cta_burst(P, current=None):
    nav = ""
    if current is not None:
        lis = "".join(
            f'<li><a class="svc-nav__link" href="{P}{href}"{cur(current, key)}>{label}</a></li>'
            for href, label, key in SERVICES
        )
        nav = f'<nav class="svc-nav" aria-label="Services"><ul class="svc-nav__list">{lis}</ul></nav>'
    return f"""<section class="cta" data-loop aria-labelledby="cta-title">
  <div class="shell cta__panel">
    {cta_panel_b(P)}
    <p class="cta__line" data-r="up">Smart strategy. Strong results.</p>
    <h2 class="cta__title display" id="cta-title" data-r="words">{split_words("Ready to Elevate Your Marketing?")}</h2>
    <p class="cta__body" data-r="up">Start growing your brand with targeted strategy, polished content, and marketing that actually delivers.</p>
    <div class="btn-row btn-row--center" data-r="up">{btn("Get in contact with us", P + "contact.html", "primary", "lg")}</div>
    <p class="cta__sub" data-r="up">Tell us what you are working on.</p>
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


def slogans():
    """v5 slogans: one line at a time (JS turns .is-on every 2.8 s); all five stay in the DOM."""
    items = []
    for i, (label, words) in enumerate(ROLLER_ITEMS):
        items.append(f'<div class="slogan{" is-on" if i == 0 else ""}"><p class="slogan__chip">{label}</p>'
                     f'<h3 class="slogan__words display">{split_words(" ".join(words), kw=True)}</h3></div>')
    return '<div class="slogans" data-slogans>' + "".join(items) + "</div>"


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
            f'<a class="svc__media" href="{P}{href}" tabindex="-1" aria-hidden="true">{img}'
            f'<span class="svc__scrim" aria-hidden="true"></span>{chips}</a>'
            f'<a class="svc__body" href="{P}{href}">'
            f'<h3 class="svc__title display">{label}</h3>'
            f'<p class="svc__line">{line}</p>'
            f'<span class="svc__more">Explore {label}</span></a></article>')


def scene(P, kind, title_html, text, img, sec_id):
    return (f'<section class="scene scene--{kind}" aria-labelledby="{sec_id}" data-scene="{kind}">'
            f'<div class="scene__media">{img}</div><div class="scene__scrim" aria-hidden="true"></div>'
            f'<div class="scene__copy shell"><h2 id="{sec_id}" class="scene__title display">{title_html}</h2>'
            f'<p class="scene__text" data-words>{split_words(text)}</p></div></section>')


# ---------- page bodies ----------

def phone_feed(P):
    """v5 phone feed: three posts plus a copy of the first, slid up one post at a time (CSS loop)."""
    def post(n):
        return ('<article class="post"><div class="post__head">'
                f'<span class="post__av"><img src="{P}images/brand/logo-buldiy-120.webp" width="24" height="24" alt="" decoding="async"></span>'
                '<span class="post__bar post__bar--a"></span><span class="post__bar post__bar--b"></span></div>'
                f'<img class="post__img" src="{P}images/gallery/gallery-{n}-480.webp" alt="" decoding="async" loading="lazy">'
                '<div class="post__foot"><span class="heart"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                '<path d="M12 21s-7-4.4-9.3-8.6C1.2 9.4 2.6 6 6 6c2 0 3.4 1.2 4 2.4C10.6 7.2 12 6 14 6c3.4 0 4.8 3.4 3.3 6.4C19 16.6 12 21 12 21z"/>'
                '</svg></span></div></article>')
    feed = "".join(post(n) for n in ("12", "04", "08", "12"))
    return ('<div class="phone-panel" aria-hidden="true"><div class="phone"><div class="phone__screen">'
            f'<div class="feed">{feed}</div></div></div></div>')


def viewfinder(P, n):
    src = f"{P}images/gallery/gallery-{n}"
    return ('<figure class="finder" aria-hidden="true">'
            f'<img class="finder__img" src="{src}-800.webp" srcset="{src}-480.webp 480w, {src}-800.webp 800w" '
            'sizes="(min-width: 1024px) 40vw, 90vw" alt="" decoding="async" loading="lazy">'
            f'<img class="finder__blur" src="{src}-480.webp" alt="" decoding="async">'
            '<span class="br br--tl"></span><span class="br br--tr"></span><span class="br br--bl"></span>'
            '<span class="br br--br"></span><span class="rec"></span></figure>')


AIWIN_BLOCKS = ["nav", "h1", "h2", "btn", "pic", "card1", "card2", "card3"]


def aiwin(prompt):
    words = " ".join(f'<span class="w" style="--i:{i}">{w}</span>' for i, w in enumerate(prompt.split(" ")))
    blocks = "".join(f'<i class="blk blk--{b}" style="--i:{i}"></i>' for i, b in enumerate(AIWIN_BLOCKS))
    return ('<div class="aiwin" data-restart="11000"><div class="aiwin__win">'
            '<div class="aiwin__bar" aria-hidden="true"><i></i><i></i><i></i></div>'
            f'<div class="aiwin__body"><p class="aiwin__prompt">{words}</p>'
            '<p class="aiwin__status">Generating your website...</p>'
            f'<div class="aiwin__wire" aria-hidden="true">{blocks}</div></div></div></div>')


def wave_item(P, p, i):
    src = f"{P}images/gallery/gallery-{p['n']}-480.webp"
    alt = hesc(p["alt"], quote=True)
    return (f'<li class="wave__li" style="--i:{i}"><a class="wave__item lb" '
            f'href="{P}images/gallery/gallery-{p["n"]}-1600.webp" style="background-image:url({p["preview"]})">'
            f'<img src="{src}" srcset="{src} 480w, {P}images/gallery/gallery-{p["n"]}-800.webp 800w" sizes="260px" '
            f'width="{p["iw"]}" height="{p["ih"]}" alt="{alt}" loading="lazy" decoding="async"></a></li>')


def wave_section(P):
    rows = []
    for k in (0, 1):
        items = "".join(wave_item(P, p, i) for i, p in enumerate([q for q in WALL_PHOTOS if q["ring"] == k]))
        rows.append(f'<div class="wave__row{" wave__row--rev" if k else ""}" tabindex="0" role="region" aria-label="Photos, row {k + 1} of 2"><div class="wave__track">'
                    f'<ul class="wave__set">{items}</ul></div></div>')
    return ('<section class="wave" aria-labelledby="gallery-title" data-wall data-gallery data-loop>'
            '<div class="wave__rows">' + "".join(rows) + '</div></section>')


def stat_chips(items):
    return "".join(f'<span class="chip" data-r="pop">{t}</span>' for t in items)


HOME_PROMPT = ('"Generate a high-converting landing page for a modern marketing agency. Use a clean light theme, '
               'a bold headline, and a lead capture form in the hero section."')
STORY = [
    ("Web Design &amp; Development", "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.", "web-design.html", "right", "webdesign"),
    ("Social Media Management", "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.", "social-media.html", "left", "phone"),
    ("Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", "photo-video.html", "right", "finder"),
]
RIBBON = ('<div class="ribbon" aria-hidden="true"><svg viewBox="0 0 1000 3000" preserveAspectRatio="none" focusable="false">'
          '<defs><linearGradient id="ribbon-g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="3000">'
          '<stop offset="0" stop-color="#0022cc"/><stop offset=".33" stop-color="#7b00ff"/>'
          '<stop offset=".5" stop-color="#ff2bd6"/><stop offset=".67" stop-color="#7b00ff"/><stop offset="1" stop-color="#0022cc"/>'
          '</linearGradient></defs>'
          '<path d="M500 0 C500 250 780 250 780 500 S500 780 500 1000 S220 1250 220 1500 S500 1780 500 2000 S780 2250 780 2500 S500 2800 500 3000"/>'
          '</svg></div>')


def story_row(P, label, line, href, side, kind, n):
    if kind == "webdesign":
        media = hd(P, "webdesign-panel-2", "(min-width: 1024px) 40vw, 90vw", cls="story__img")
        media = f'<figure class="story__pic" data-r="photo">{media}</figure>'
    elif kind == "phone":
        media = f'<div class="story__pic" data-r="photo">{phone_feed(P)}</div>'
    else:
        media = viewfinder(P, "03")
    text = (f'<div class="story__text"><h3 class="display" data-r="words">{split_words(label)}</h3>'
            f'<p class="story__line" data-r="up">{line}</p>'
            f'<a class="tlink" href="{P}{href}" data-r="up">Explore {label}</a></div>')
    media_html = f'<div class="story__media">{media}</div>'
    cls = f"story__row story__row--{side}"
    return f'<div class="{cls}" data-loop>' + (text + media_html if side == "left" else media_html + text) + "</div>"


def service_row(P, label, line, href, side, media_html):
    """Marketing service row: the Home story row (6.3) without the ribbon."""
    text = (f'<div class="story__text"><h3 class="display" data-r="words">{split_words(label)}</h3>'
            f'<p class="story__line" data-r="up">{line}</p>'
            f'<a class="tlink" href="{P}{href}" data-r="up">Explore {label}</a></div>')
    media = f'<div class="story__media">{media_html}</div>'
    return f'<div class="story__row story__row--{side}" data-loop>' + (text + media if side == "left" else media + text) + "</div>"


def body_home(c):
    P = c["P"]
    hero = f"""<section class="hero hero--home" data-loop aria-labelledby="hero-title">
  <div class="shell hero__grid">
    <div class="hero__copy">
      <h1 id="hero-title" class="hero__title display" data-r="words"><span class="hl">{split_words("Powerful Software.")}</span> <span class="hl">{split_words("Proven Marketing.")}</span> <span class="hl">{split_words("Real Growth.")}</span></h1>
      <p class="hero__line" data-r="up">Operating and supporting clients across 25+ countries.</p>
      <div class="hero__btn" data-r="up">{btn("Get in contact with us", P + "contact.html", "primary", "lg")}</div>
    </div>
    <div class="stage">
      <figure class="stage__photo" data-r="photo">{pic(P, "gallery-02", "(min-width: 1024px) 40vw, 80vw", eager=True)}</figure>
      {poster(P)}
    </div>
  </div>
</section>"""

    rows = "".join(story_row(P, label, line, href, side, kind, i) for i, (label, line, href, side, kind) in enumerate(STORY))
    story = f"""<section class="story" aria-labelledby="story-title">
  <div class="shell story__intro">
    <h2 id="story-title" class="display" data-r="words">{split_words("Reach More, Stress Less", kw=True)}</h2>
    <p class="lead" data-r="up">Let Buldiy handle your social media and run your website so you can stay focused on running your business. We boost your visibility, strengthen your image, and help you reach your goals, without added stress.</p>
  </div>
  <div class="shell story__rows">{RIBBON}{rows}</div>
</section>"""

    board_html = board(P, demo=True).replace('class="window board" data-board', 'class="window board" data-board data-board-auto', 1)
    crm = f"""<section class="sec crm-home" aria-labelledby="crm-title">
  <div class="shell crm-home__row">
    <div class="crm-home__copy">
      <h2 id="crm-title" class="display" data-r="words">{split_words("Everything in One Place", kw=True)}</h2>
      <p class="lead" data-r="up">Access your full suite of tools to build, launch, and scale your marketing.</p>
      <div class="btn-row" data-r="up">{btn("View Pricing", P + "crm.html#pricing", "primary")}{btn("CRM", P + "crm.html", "ghost")}{sticker("7-Days Free Trial", "0deg")}</div>
    </div>
    <div class="crm-home__panel" data-r="photo">{board_html}</div>
  </div>
  {slogans()}
  <div class="shell">
    {spec([
        ("CRM System", ["See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines"]),
        ("Automations", ["Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees"]),
        ("Sites &amp; Forms", ["Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes"]),
        ("Other Tools", ["Custom Calendars", "Communities", "Drag &amp; Drop emails"]),
        ("Ecommerce", ["Payments", "Inventory management", "Client billing", "Invoicing tools"]),
        ("Mobile App", ["Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard"]),
    ])}
  </div>
</section>"""

    ai = f"""<section class="sec ai-home" data-loop aria-labelledby="ai-title">
  <div class="shell ai-home__row">
    <div class="ai-home__copy">
      <h2 id="ai-title" class="display" data-r="words">{split_words("Stop Coding. Start Creating with Buldiy AI.", kw=True)}</h2>
      <p class="lead" data-r="up">Meet your new intelligent assistant. Transform simple text prompts into fully responsive, conversion-ready websites in seconds.</p>
      <div class="btn-row" data-r="up">{btn("Explore Features", P + "buldiy-ai.html", "primary")}</div>
    </div>
    <div class="ai-home__visual" data-r="pop">{aiwin(HOME_PROMPT)}</div>
  </div>
  <div class="shell chips-row">{stat_chips(["Instant Generation", "Smart Responsive Design", "Conversion-Focused Copy", "Chat-Driven Tweaks", "Built-In Automation"])}</div>
</section>"""
    return hero + story + marquee(P) + crm + ai + lightbox_html(P) + cta_burst(P)


def body_photo(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--photo" aria-labelledby="hero-title">
  <div class="shell hero__center">
    <h1 id="hero-title" class="page-title display" data-r="words">{split_words("Photo &amp; Video Production")}</h1>
    <p class="lead" data-r="up">We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.</p>
    <div class="btn-row btn-row--center" data-r="up">{btn("Get in contact with us", "contact.html", "primary", "lg")}</div>
  </div>
</section>"""
    head = (f'<div class="shell wave__head"><h2 id="gallery-title" class="display" data-r="words">'
            f'{split_words("Professional Photos, Lasting Impressions")}</h2>'
            f'<p class="lead" data-r="up">{WALL_LEAD}</p></div>')
    return hero + wave_section(P) + head + lightbox_html(P) + cta_burst(P, "photo-video")


def body_marketing(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--marketing" aria-labelledby="hero-title" data-loop>
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display" data-r="words">{head_words("Build Your Brand’s Future")}</h1>
      <p class="lead" data-r="up">Work with professional problem solvers who deliver fast results and support you around the clock.</p>
      <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", "")}</div>
    </div>
    <div class="grid-split__media">
      <div class="fan">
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
    media = [
        f'<figure class="story__pic" data-r="photo">{hd(P, "webdesign-pro", "(min-width: 1024px) 40vw, 90vw", cls="story__img")}</figure>',
        f'<div class="story__pic" data-r="photo">{phone_feed(P)}</div>',
        f'<figure class="story__pic" data-r="photo">{pic(P, "gallery-12", "(min-width: 1024px) 40vw, 90vw", cls="story__img")}</figure>',
    ]
    rows = "".join(service_row(P, label, text, href, "left" if i % 2 == 0 else "right", media[i])
                   for i, (href, label, text, _img) in enumerate(cards))
    services = f"""<section class="sec" aria-labelledby="services-title">
  <div class="shell">
    <div class="head"><h2 id="services-title">Services</h2></div>
    <div class="svc-rows">{rows}</div>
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
    return hero + statement + marketing_gallery_section(P) + lightbox_html(P) + marquee(P) + services + faq + cta_burst(P, "marketing")


def body_web(c):
    P = c["P"]
    hero = f"""<section class="hero hero--inner hero--web" data-loop aria-labelledby="hero-title">
  <div class="shell"><div class="hero__copy" data-r="up">
    <h1 id="hero-title" class="page-title display" data-r="words">{head_words("Web Design & Development")}</h1>
    <p class="lead" data-r="up">We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.</p>
    <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", "")}</div>
  </div></div>
  <div class="browser" data-r="photo"><div class="browser__bar" aria-hidden="true"><i></i><i></i><i></i></div><div class="browser__view">{hd_wide(P, "webdesign-pro", SZ_FULL, eager=True)}</div></div>
</section>"""

    statement = f"""<section class="sec">
  <div class="shell"><p class="stmt" data-words>{split_words("Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.")}</p></div>
</section>"""

    includes = f"""<section class="sec sec--deep" data-loop>
  <div class="shell grid-split">
    <div class="grid-split__text">
      <p class="visually-hidden">Includes</p>
      <div class="tiles">{tile_pop("globe")}{tile_pop("server")}{tile_pop("mail")}</div>
      <p class="includes-line display">Includes domain name management, hosting and email services.</p>
    </div>
    <div class="grid-split__media">
      <p class="lead" data-r="up">Secure your unique online identity effortlessly. We offer seamless domain registration, transfer, and management services, ensuring your digital real estate is always protected, active, and perfectly routed.</p>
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
    hero = f"""<section class="hero hero--inner hero--social" data-loop aria-labelledby="hero-title">
  <div class="hero__visual-social" data-r="photo">{phone_feed(P)}</div>
  <div class="shell"><div class="hero__copy" data-r="up">
    <h1 id="hero-title" class="page-title display"><span class="st-a">Social Media</span> <span class="st-b">Management</span></h1>
    <p class="lead" data-r="up">We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.</p>
    <div class="btn-row">{btn("Get in contact with us", "contact.html", "primary", "lg", "")}</div>
  </div></div>
</section>"""

    statement = f"""<section class="sec">
  <div class="shell"><p class="stmt" data-words>{split_words("Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.")}</p></div>
</section>"""

    qa_sec = f"""<section class="sec sec--deep" aria-labelledby="qa-title">
  <div class="shell grid-split">
    <figure class="grid-split__text tilt-card" data-r="photo">{hd(P, "social-qa", "(min-width: 1024px) 472px, 100vw", cls="tilt-card__img")}</figure>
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


# ---------- photo wall (photo-video.html; 26 photos from gallery demo 1, data in tools/wall/photos.json) ----------
WALL_PHOTOS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "wall", "photos.json"), encoding="utf-8"))
WALL_BLANK = "data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw=="
WALL_LEAD = "Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography."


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
    hero = f"""<section class="hero hero--inner hero--crm" aria-labelledby="hero-title" data-loop>
  <div class="shell grid-split">
    <div class="grid-split__text hero__copy">
      <h1 id="hero-title" class="page-title display" data-r="words">{head_words("Everything in One Place")}</h1>
      <p class="lead" data-r="up">Access your full suite of tools to build, launch, and scale your marketing.</p>
      <div class="btn-row">{btn("View Pricing", "#pricing", "primary", "lg", "")}</div>
    </div>
    <div class="grid-split__media hero__board sky-panel">{board(P, lazy=False).replace('class="window board" data-board', 'class="window board" data-board data-board-auto', 1)}</div>
  </div>
</section>"""

    modules = f"""<section class="sec" aria-labelledby="modules-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="modules-title">Manage Clients, Bookings, And Sales Effortlessly</h2>
      <p class="lead" data-r="up">Run your business from one powerful platform designed to keep everything organized and accessible. Our software helps you manage clients, track bookings, monitor sales, and stay in control of your daily operations with ease.</p>
    </div>
    {modules_block(P)}
    <div class="btn-row btn-row--start">{btn("View Pricing", "#pricing", "ghost")}</div>
  </div>
</section>"""

    included = f"""<section class="sec sec--deep" aria-labelledby="inc-title">
  <div class="shell">
    <div class="head head--split">
      <h2 id="inc-title">Everything Included With Your CRM</h2>
      <p class="lead" data-r="up">We prioritize your growth by delivering robust CRM solutions tailored to your business needs. Close deals faster, automate tedious tasks, and keep track of your pipelines with ease.</p>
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
      <p class="lead" data-r="up">Buldiy Marketing gives you a powerful mobile Lead Connector that keeps everything you need on the go. Make calls, send messages, manage conversations, and stay connected with clients from one simple interface. View bookings, track form submissions, and keep your workflow running smoothly wherever you are.</p>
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
    hero = f"""<section class="hero hero--inner hero--contact" aria-labelledby="hero-title" data-loop>
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell"><div class="hero__copy">
    <h1 id="hero-title" class="page-title display" data-r="words">{head_words("We’re Ready To Help You")}</h1>
    <p class="lead" data-r="up">Have a question or idea? Reach out, our team’s ready to listen.</p>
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
      <p class="lead" data-r="up">Quick, friendly support - always ready to help!</p>
      <p class="lead" data-r="up">For marketing clients, please call any of your group (Viber or WhatsApp) members, or simply call us at <a href="tel:+35722522303">+357 22 522303</a>. For software support, you can always call our CY or US phone number to reach out to us.</p>
      <p class="office">Our main office is located in Nicosia, where our core team collaborates and manages daily operations.</p>
      {form_slot(P, "contact")}
    </div>
    <div class="grid-contact__dir">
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
    return f"""<section class="nf" aria-labelledby="nf-title" data-loop>
  <div class="hero__visual" aria-hidden="true">{poster(P)}</div>
  <div class="shell nf__inner">
    <p class="nf__code" aria-hidden="true">404</p>
    <h1 id="nf-title" class="nf__title display">Page not found</h1>
    <nav aria-label="Pages"><ul class="svc-nav__list">{lis}</ul></nav>
  </div>
</section>"""


# ---------- v4.5.0 page bodies: Buldiy AI, Careers, Become an Affiliate (live text only) ----------
AI_PROMPT = ("Generate a high-converting landing page for a modern marketing agency. Use a clean light theme, "
             "a bold headline, and a lead capture form in the hero section.")
AI_FEATURES = [
    ("Natural Language Design", "Simply type what you need. Our AI interprets your plain English prompts and constructs full web pages with appropriate sections, dynamic layouts, and stunning imagery instantly. Go from an abstract concept to a live, beautiful reality without writing a single line of code."),
    ("Auto-Responsive Layouts", "Every website generated is automatically optimized for all devices. From ultra-wide desktop monitors to the smallest mobile screens, your site adapts with perfect fluid grids and touch-friendly navigation."),
    ("AI Copywriting", "Buldiy AI populates your newly generated site with highly persuasive, industry-specific copy designed to drive instant conversions."),
    ("Prompt&#8209;Based Editing", "Need a change? \"Make the hero darker\" or \"Change to a pricing table.\" The AI refines your site iteratively via chat."),
    ("Direct CRM Sync", "Your AI-generated lead forms and interactive elements are instantly hooked into the powerful Buldiy CRM. Capture data, trigger automations, and close deals effortlessly the moment your site goes live."),
]

CAREER_ROLES = [
    ("Sales Person", "Client Acquisition &amp; Outreach", ["Find and onboard new clients", "Attend meetings and present services", "Track leads and manage sales records"]),
    ("Media Manager", "Content Creation &amp; Scheduling", ["Produce and schedule client content", "Maintain posting calendars", "Support clients and answer questions"]),
    ("Web Developer", "Website Design &amp; Development", ["Design and build client websites", "Handle frontend and backend tasks", "Maintain and update existing sites"]),
    ("Tribe Manager", "Team Coordination &amp; Productivity", ["Organize workloads and assignments", "Ensure deadlines and project flow", "Support staff and solve issues"]),
]
CAREER_AREAS = [
    ("Sales &amp; SMM", "Drive growth through strategic outreach and social media management, helping brands expand their digital footprint."),
    ("Development &amp; Design", "Craft high-performing websites and stunning visuals that convert visitors into loyal customers."),
    ("Tribe Management", "Lead and support our internal communities, ensuring our teams stay connected, motivated, and supported."),
]
CAREER_FAQ = [
    ("How Do I Apply for a Position?", "You can apply directly by filling out the application form available above. Once submitted, our team will review your information and contact you with the next steps if you’re a good fit for the role."),
    ("What Qualities Do You Look for in Applicants?", "We look for individuals who are motivated, reliable, and eager to grow. Strong communication skills and the ability to collaborate within a professional environment are highly valued."),
    ("Where Is Your Office Based?", "Our main office is located in Nicosia, where our core team collaborates and manages daily operations. Some roles also offer remote or flexible options depending on the position."),
    ("Do You Offer Remote or Flexible Work Options?", "Yes, most of the time we do! Also team members who consistently demonstrate a strong work ethic and reliability may be granted flexibility with specific working hours or days, depending on the position and team needs."),
]

AFF_EARN = [
    ("Your Dashboard", "Track clicks, referrals, commissions, and performance in one easy-to-use place."),
    ("Monthly Payouts", "Get paid on time every month with clear reporting and transparent earnings."),
    ("Cookie Tracking", "Earn credit for referrals up to 120 days after someone clicks your link."),
]
AFF_ESSENTIALS_TEXT = ("Before joining our affiliate program, we ask that you review our full Terms & Conditions to understand how "
                       "commissions, payouts, and promotional guidelines work. Affiliates earn 40% monthly recurring commissions, "
                       "receive monthly payouts, and benefit from a 120-day cookie period for long-term tracking. You’ll also get "
                       "helpful reports to monitor your progress and support from us and other affiliates, ensuring a smooth and "
                       "transparent experience from the start. If you’d like to become an affiliate, simply fill out the form below.")
AFF_STATS = [("40%", "monthly recurring commissions"), ("Monthly", "payouts"), ("120-day", "cookie period")]
AFF_FAQ = [
    ("What is 'Two Tier Program'?", "A two tier affiliate program, also called a tiered affiliate program, is an affiliate marketing model that allows you to make commissions not only on your own sales but the sales from others (your sub-affiliates) that you refer into the program. On Buldiy Marketing Two Tier Program, you get 5% on each sale that your affiliates drive us. (Also based on monthly recurring commission)"),
    ("I can't Login to my Account/Forgot my Password", 'Contact us here <a href="mailto:admin@buldiymarketing.com">admin@buldiymarketing.com</a> and we will login you to your account as soon as possible.'),
    ("For How Long do i Get Paid for Each Sale?", "You can get paid as long as the customer you drove is still having an active plan. If the customer is still paying, then you are getting paid too!"),
    ("What if the Customer Stays for Only Some Days?", "The customer have to pay in order for you to get paid. By the time that the customer starts paying, you will see that on your dashboard and you will get paid directly when the month ends."),
]


def body_buldiy_ai(c):
    P = c["P"]
    hero = slot_hero(P, "hero--ai", "Bring your ideas to life",
                     "Bring your way past roadblocks with a smart platform delivering instant results.",
                     btn("Get Access To Buldiy AI", CRM_PRICING, "primary", "lg", "")
                     + btn("Explore Features", "#bento-features", "ghost", "lg"),
                     "ai-hero", SZ_HERO_SLOT)
    intro = f"""<section class="sec" aria-labelledby="ai-title">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <p class="kicker">The Future of Web Design is Here</p>
      <div class="head"><h2 id="ai-title">Stop Coding. Start Creating with Buldiy AI.</h2>
      <p class="lead" data-r="up">Transform your ideas into high-converting, fully functional websites in seconds. Describe what you want in plain English, and let Buldiy AI generate modern layouts, compelling copy, and seamless integrations instantly.</p></div>
    </div>
    <div class="grid-split__media">{aiwin(AI_PROMPT)}</div>
  </div>
</section>"""
    features = f"""<section class="sec sec--deep" id="bento-features" aria-labelledby="features-title">
  <div class="shell">
    <div class="head"><h2 id="features-title">Instant Results. Flawless Execution.</h2>
    <p class="lead" data-r="up">Work with professional problem-solvers who deliver fast results and support you around the clock.</p></div>
    {spec(AI_FEATURES, "spec--ai")}
  </div>
</section>"""
    cta = cta_live(P, "Ready to Transform Your Future?",
                   "Join thousands of businesses scaling faster with Buldiy Marketing. Step into the future of AI-driven business growth and watch your ideas come to life instantly.",
                   btn("Get Access To Buldiy AI Now", CRM_PRICING, "light", "lg", ""), "cta-title")
    return hero + intro + features + cta


def body_careers(c):
    P = c["P"]
    hero = slot_hero(P, "hero--careers", "Build Your Future Here",
                     "Join a team driven by innovation, collaboration, and growth.",
                     btn("Join the Team", "#join-the-team", "primary", "lg", ""),
                     "careers-hero", SZ_HERO_SLOT)
    roles = "".join(
        f'<li class="role" data-r="up"><h3 class="role__name">{name}</h3><p class="role__tag">{tag}</p>'
        '<ul class="role__list">' + "".join(f"<li>{x}</li>" for x in items) + "</ul></li>"
        for name, tag, items in CAREER_ROLES)
    work = f"""<section class="sec" aria-labelledby="work-title">
  <div class="shell">
    <div class="head"><h2 id="work-title">Work With Purpose, Grow With Us</h2>
    <p class="lead" data-r="up">Be part of a team that values flexibility, creativity, and a healthy work environment. At Buldiy, you’ll develop your skills, contribute to meaningful projects, and grow alongside professionals who are dedicated to doing great work every day. If you’re interested in joining us, you can easily apply using the form below.</p></div>
    <ul class="roles">{roles}</ul>
  </div>
</section>"""
    culture = f"""<section class="sec sec--deep" aria-labelledby="culture-title">
  <div class="shell grid-split">
    <div class="grid-split__text">
      <div class="head"><h2 id="culture-title">Your Career at Buldiy Marketing</h2>
      <p class="lead" data-r="up">We offer opportunities across sales, social media management, web development, design, and tribe management, giving you room to advance in a role that fits your strengths. Our team values flexibility and a supportive work environment, helping you stay productive while maintaining balance in your day-to-day work.</p></div>
    </div>
    <div class="grid-split__media slot" data-r="photo">{photo_slot(P, "careers-culture", SZ_HALF)}</div>
  </div>
</section>"""
    areas = spec(CAREER_AREAS, "spec--areas")
    explore = f"""<section class="sec" aria-labelledby="explore-title">
  <div class="shell">
    <div class="head"><h2 id="explore-title">Explore Roles</h2></div>
    {areas}
  </div>
</section>"""
    faq = f"""<section class="sec" aria-labelledby="faq-title">
  <div class="shell grid-faq">
    <div class="grid-faq__head"><h2 id="faq-title">Hiring FAQ</h2></div>
    <div class="grid-faq__list">{accordion(CAREER_FAQ)}</div>
  </div>
</section>"""
    join = f"""<section class="sec" id="join-the-team" aria-labelledby="join-title">
  <div class="shell">
    <div class="head"><h2 id="join-title">Join the Team</h2></div>
    {form_slot(P, "careers-apply")}
  </div>
</section>"""
    return hero + work + join + culture + explore + faq


def body_affiliate(c):
    P = c["P"]
    hero = poster_hero(P, "hero--affiliate", head_words("Drive Clients and Get Paid, We do the Rest"),
                       "Join our affiliate program and get rewarded for spreading the word.",
                       btn("Sign up now", "#affiliate-signup", "primary", "lg", "")
                       + btn("Affiliate Login", LIVE_AFFILIATE_LOGIN, "ghost", "lg"))
    earn = f"""<section class="sec" aria-labelledby="earn-title">
  <div class="shell">
    <div class="head"><h2 id="earn-title">Earn More, Grow Faster</h2>
    <p class="lead" data-r="up">Join Buildiy as an affiliate and earn recurring income by promoting our services. Share your link to bring in new clients or new affiliates, and enjoy steady monthly commissions with full support from our team.</p></div>
    {spec(AFF_EARN, "spec--aff")}
  </div>
</section>"""
    stats = "".join(f'<li class="stat" data-r="pop"><p class="stat__value">{v}</p><p class="stat__label">{l}</p></li>' for v, l in AFF_STATS)
    essentials_text = AFF_ESSENTIALS_TEXT.replace("Terms & Conditions", '<a href="' + P + 'affiliate-terms.html">Terms &amp; Conditions</a>')
    essentials = f"""<section class="sec sec--deep" aria-labelledby="essentials-title">
  <div class="shell">
    <div class="head"><p class="kicker">Partner Program</p><h2 id="essentials-title">Your Affiliate Program Essentials</h2></div>
    <ul class="stats">{stats}</ul>
    <p class="lead essentials__text">{essentials_text}</p>
    <div class="essentials__faq">{accordion(AFF_FAQ)}</div>
  </div>
</section>"""
    signup = f"""<section class="sec" id="affiliate-signup" aria-labelledby="signup-title">
  <div class="shell">
    <div class="head"><h2 id="signup-title">Sign up now</h2></div>
    {form_slot(P, "affiliate-signup")}
    <p class="legal-link"><a class="link" href="{P}affiliate-terms.html">Affiliate Legal Terms</a></p>
  </div>
</section>"""
    return hero + earn + essentials + signup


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
    ("buldiy-ai.html", "buldiy-ai", "Buldiy AI | Buldiy Marketing",
     "Bring your way past roadblocks with a smart platform delivering instant results.",
     body_buldiy_ai, OG_BASE + "og-home-1200x630.jpg", 1200, 630, "buldiy-ai"),
    ("careers.html", "careers", "Careers | Buldiy Marketing",
     "Join a team driven by innovation, collaboration, and growth.",
     body_careers, OG_BASE + "og-home-1200x630.jpg", 1200, 630, "careers"),
    ("become-an-affiliate.html", "affiliate", "Become an Affiliate | Buldiy Marketing",
     "Join our affiliate program and get rewarded for spreading the word.",
     body_affiliate, OG_BASE + "og-home-1200x630.jpg", 1200, 630, "affiliate"),
    ("affiliate-terms.html", "affiliate-terms", "Affiliate Legal Terms | Buldiy Marketing",
     "Review our simple affiliate guidelines.",
     lambda c: body_legal(c, "affiliate-terms", "Understand Before You Earn", "Review our simple affiliate guidelines."),
     OG_BASE + "og-home-1200x630.jpg", 1200, 630, "affiliate-terms"),
    ("privacy-policy.html", "privacy-policy", "Privacy Policy | Buldiy Marketing",
     "Learn how we protect your information and ensure full transparency.",
     lambda c: body_legal(c, "privacy-policy", "We Respect Your Privacy", "Learn how we protect your information and ensure full transparency."),
     OG_BASE + "og-home-1200x630.jpg", 1200, 630, "privacy-policy"),
    ("terms-and-conditions.html", "terms-and-conditions", "Terms &amp; Conditions | Buldiy Marketing",
     "Review the terms that protect your rights and define our partnership.",
     lambda c: body_legal(c, "terms-and-conditions", "Our Promise Of Fair Use", "Review the terms that protect your rights and define our partnership."),
     OG_BASE + "og-home-1200x630.jpg", 1200, 630, "terms-and-conditions"),
]


def ctx(file, active, absolute=False):
    P = "/buldiy-website/" if absolute else ""
    return {"file": file, "active": active, "P": P}


def canon(file):
    return SITE if file == "index.html" else SITE + file


HEAD_SCRIPT = r"""<script>(function(d){var h=d.documentElement;if(!('noModule' in HTMLScriptElement.prototype))return;var on=/[?&]motion=on\b/.test(location.search),calm=!on&&matchMedia('(prefers-reduced-motion: reduce)').matches;h.classList.add('js',calm?'calm':'anim');try{localStorage.removeItem('b4-motion')}catch(e){}setTimeout(function(){if(!window.b5){h.classList.remove('anim','calm')}},4000)})(document)</script>"""


# Background dots (theme, 2026-12-24): 14 small coloured dots that drift slowly; CSS only, behind the content.
_DOTS = [(8, 12, "#3b82f6", 14, -8, 38), (22, 64, "#ec4899", -10, 12, 44), (38, 18, "#22c55e", 12, 10, 52),
         (47, 82, "#ef4444", -14, -6, 36), (61, 9, "#eab308", 10, -12, 46), (72, 58, "#06b6d4", -8, 14, 58),
         (84, 24, "#3b82f6", 16, 6, 41), (92, 76, "#ec4899", -12, -10, 49), (16, 40, "#eab308", 9, -16, 55),
         (55, 46, "#22c55e", -12, 8, 43), (30, 92, "#06b6d4", 8, -10, 50), (78, 40, "#ef4444", -10, 12, 47),
         (68, 88, "#3b82f6", 12, -8, 39), (4, 70, "#ec4899", 14, 4, 51)]
BG_DOTS = ('<div class="bg-dots" aria-hidden="true">'
           + "".join(f'<i style="--x:{x}%;--y:{y}%;--c:{c};--dx:{dx}px;--dy:{dy}px;--d:{d}s"></i>' for x, y, c, dx, dy, d in _DOTS)
           + "</div>\n")


def page(c, title, desc, body, canonical=None, og=None, noindex=False, body_key="", home=False):
    P = c["P"]
    body = words_headings(body)
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="color-scheme" content="light">',
        '<meta name="theme-color" content="#ffffff">',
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
        f'<link rel="stylesheet" href="{P}fonts/fonts.css">',
        f'<link rel="stylesheet" href="{P}css/site.css">',
        HEAD_SCRIPT,
        f'<script type="module" src="{P}js/main.js"></script>',
    ]
    head_html = "\n  ".join(head)
    return (
        f"<!-- {c['file']} - {VER} - {DATE} -->\n"
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n  ' + head_html + f'\n</head>\n<body data-page="{body_key}">\n{BG_DOTS}'
        '<a class="skip-link" href="#main">Skip to content</a>\n'
        + header(c)
        + '\n<main id="main">\n'
        + body
        + "\n</main>\n"
        + words_headings(footer(c), kw=False)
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


JS_IN_USE = ["main.js", "motion.js", "wall.js", "ui/header.js", "ui/board.js", "ui/tabs.js", "ui/pricing.js", "ui/lightbox.js"]


def js_sources():
    """v5: only the modules main.js still imports (unused files stay on disk, unlinked, so their CSS is pruned)."""
    out = []
    for rel in JS_IN_USE:
        with open(os.path.join(JS_DIR, rel.replace("/", os.sep)), encoding="utf-8") as f:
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
    return ('<!-- trace-b.html - v4.5.0 - 2026-12-18 -->'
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
