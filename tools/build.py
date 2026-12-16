# -*- coding: utf-8 -*-
# build.py - v1.2.0 - 2026-12-17. Writes the static HTML into the site folder.
import os

OUT = "C:/Buldiy/buldiy-website"
VER = "v1.1.0"
DATE = "2026-12-17"
# Pages changed in v1.2.0 carry the new version; the others keep VER.
PAGE_VER = {"photo-video.html": "v1.2.0"}
SITE = "https://abdulhadi089.github.io/buldiy-website/"
SITE_NAME = "Buldiy Marketing"
LIVE = "https://buldiymarketing.com/"
LIVE_CONTACT = LIVE + "contact"  # the live GHL form. Only contact.html links here.
LOGIN = "https://app.buldiymarketing.com/"
INSTA = "https://www.instagram.com/buldiy.ltd/"
INSTA_ICON = "https://storage.googleapis.com/msgsndr/obNPMyU86WlbhmCl95Le/media/6914130c2f19bc5b7b51aafd.svg"
GDPR = "https://storage.googleapis.com/msgsndr/XIeY6KZqAZV67JiIvlra/media/6921f99577eb5b75135c1f3e.png"
FONTS_BAND = ("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800"
              "&amp;family=Playfair+Display:ital,wght@1,700&amp;display=swap")
FONTS_INTER = "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap"
HERO_SIZES = "(min-width: 1440px) 640px, (min-width: 960px) 45vw, calc(100vw - 2.5rem)"

ALT = {
    "hero": "Overhead view of four colleagues at a desk with open laptops, sticky notes and printed charts.",
    "marketing": "Top-down view of hands working over a planning sheet and notebook beside a laptop, a phone and sticky notes.",
    "crm": "Close-up of a laptop screen showing a bar and line chart of quarterly revenue.",
    "web-design": "A designer at a desk reviewing wireframe sketches, with a laptop showing colourful diagrams and sticky notes nearby.",
    "social-media": "A hand holding a smartphone that shows a photo feed, against a blurred warm background.",
    "photo-video": "Broadcast cameras on pedestals in a studio with a green screen and overhead lights.",
}

ICON_PATHS = {
    "arrow": '<path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path>',
    "chev": '<path d="M6 9l6 6 6-6"></path>',
    "monitor": '<rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line>',
    "social": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path>',
    "camera": '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path><circle cx="12" cy="13" r="4"></circle>',
    "check": '<polyline points="20 6 9 17 4 12"></polyline>',
    "burger": '<line x1="4" y1="7" x2="20" y2="7"></line><line x1="4" y1="12" x2="20" y2="12"></line><line x1="4" y1="17" x2="20" y2="17"></line>',
    "close": '<line x1="6" y1="6" x2="18" y2="18"></line><line x1="18" y1="6" x2="6" y2="18"></line>',
    "user": '<path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/>',
    "users": '<path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/>',
}


def svg(name, cls="", filled=False, stroke_w="2"):
    c = f' class="{cls}"' if cls else ""
    if filled:
        return (f'<svg{c} viewBox="0 0 24 24" width="18" height="18" fill="currentColor" '
                f'aria-hidden="true" focusable="false">{ICON_PATHS[name]}</svg>')
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{stroke_w}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICON_PATHS[name]}</svg>')


def tile(tone, icon, sm=False):
    cls = f"tile tile--{tone}" + (" tile--sm" if sm else "")
    return f'<span class="{cls}" aria-hidden="true">{svg(icon)}</span>'


def arrow():
    return f'<span class="arrow-disc" aria-hidden="true">{svg("arrow")}</span>'


def cur(active, key):
    return ' aria-current="page"' if active == key else ""


def header(c):
    L, A, act = c["L"], c["A"], c["active"]
    svc_on = act in ("web-design", "social-media", "photo-video", "marketing")
    btn_cls = "nav-services-btn" + (" is-current" if svc_on else "")
    return f"""<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{L}index.html"><img src="{A}images/brand/logo-buldiy.webp" width="50" height="50" alt="Buldiy Logo"></a>
    <button class="nav-toggle" id="nav-toggle" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="Open menu">{svg("burger", "icon-open")}{svg("close", "icon-close")}</button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <ul class="nav-list">
        <li class="nav-item nav-item--services">
          <button class="{btn_cls}" id="nav-services-btn" type="button" aria-controls="nav-services">Services{svg("chev")}</button>
          <div class="dropdown" id="nav-services">
            <a class="dropdown__row" href="{L}web-design.html"{cur(act, "web-design")}>{tile("web", "monitor", True)}<span>Web Design &amp; Development</span></a>
            <a class="dropdown__row" href="{L}social-media.html"{cur(act, "social-media")}>{tile("social", "social", True)}<span>Social Media Management</span></a>
            <a class="dropdown__row" href="{L}photo-video.html"{cur(act, "photo-video")}>{tile("photo", "camera", True)}<span>Photo &amp; Video Production</span></a>
            <span class="dropdown__rule" aria-hidden="true"></span>
            <a class="dropdown__all" href="{L}marketing.html"{cur(act, "marketing")}><span>Marketing</span>{svg("arrow")}</a>
          </div>
        </li>
        <li class="nav-item"><a class="nav-link" href="{L}crm.html"{cur(act, "crm")}>CRM</a></li>
        <li class="nav-item"><a class="nav-link" href="https://buldiymarketing.com/buldiy-ai">Buldiy AI</a></li>
        <li class="nav-item"><a class="nav-link" href="{L}contact.html"{cur(act, "contact")}>Contact</a></li>
        <li class="nav-item nav-item--login"><a class="nav-btn" href="{LOGIN}">Login</a></li>
      </ul>
    </nav>
  </div>
</header>"""


def footer(c):
    L, A = c["L"], c["A"]
    return f"""<footer class="site-footer">
  <div class="shell footer-grid">
    <div class="footer-brand">
      <a href="{L}index.html"><img class="footer-logo" src="{A}images/brand/logo-buldiy.webp" width="96" height="96" alt="Buldiy Logo" loading="lazy" decoding="async"></a>
      <div class="footer-social">
        <a href="{INSTA}" target="_blank" rel="noopener noreferrer"><img src="{INSTA_ICON}" width="38" height="38" alt="Instagram" loading="lazy" decoding="async"></a>
        <img class="footer-gdpr" src="{GDPR}" width="123" height="36" alt="GDPR Friendly Tools" loading="lazy" decoding="async">
      </div>
    </div>
    <nav class="footer-col" aria-labelledby="f-company">
      <h2 id="f-company">Company</h2>
      <ul class="footer-list">
        <li><a href="{L}index.html">Home</a></li>
        <li><a href="{LIVE}careers">Careers</a></li>
        <li><a href="{L}contact.html">Contact</a></li>
      </ul>
    </nav>
    <nav class="footer-col footer-services" aria-labelledby="f-services">
      <h2 id="f-services">Services</h2>
      <ul class="footer-list footer-list--two">
        <li><a href="{L}web-design.html">Web Design &amp; Development</a></li>
        <li><a href="{L}social-media.html">Social Media Management</a></li>
        <li><a href="{L}photo-video.html">Photo &amp; Video Production</a></li>
        <li><a href="{L}crm.html">CRM</a></li>
        <li><a href="{LIVE}buldiy-ai">Buldiy AI</a></li>
        <li><a href="{L}marketing.html">Marketing</a></li>
      </ul>
    </nav>
    <nav class="footer-col" aria-labelledby="f-partner">
      <h2 id="f-partner">Partner With Us</h2>
      <ul class="footer-list">
        <li><a href="{LOGIN}">Login</a></li>
        <li><a href="{LIVE}become-an-affiliate">Become An Affiliate</a></li>
        <li><a href="{LIVE}affiliate-terms">Affiliate Legal Terms</a></li>
      </ul>
    </nav>
    <nav class="footer-col footer-contact" aria-labelledby="f-contact">
      <h2 id="f-contact">Contact Info</h2>
      <ul class="footer-list">
        <li><a href="tel:+35722522303">+357 22 522303 (CY)</a></li>
        <li><a href="tel:+18622420873">+1 (862) 242-0873 (US)</a></li>
        <li><a href="mailto:admin@buldiymarketing.com">admin@buldiymarketing.com</a></li>
        <li><a href="mailto:info@buldiy.com">info@buldiy.com</a></li>
      </ul>
    </nav>
  </div>
  <div class="shell footer-legal">
    <p>&copy; 2026 Buldiy Ltd. All rights reserved. Reg. Number: ΗΕ 461255 | Cyprus Registry of Companies</p>
    <nav aria-label="Legal">
      <a href="{LIVE}privacy-policy">Privacy Policy</a>
      <a href="{LIVE}terms-and-conditions">Terms &amp; Conditions</a>
    </nav>
  </div>
</footer>"""


# CTA band: the button goes to the local contact page (which links to the live form).
BAND = """<section class="band" aria-labelledby="band-title">
  <div class="band__frame"><div class="band__card">
    <p class="band__eyebrow">Smart strategy. Strong results.</p>
    <h2 class="band__title" id="band-title">Ready to Elevate Your Marketing?</h2>
    <p class="band__body">Start growing your brand with targeted strategy, polished content, and marketing that actually delivers.</p>
    <a class="band__btn" href="contact.html">Get in contact with us</a>
    <p class="band__sub">Tell us what you are working on.</p>
  </div></div>
</section>"""


def chips(c, current):
    L = c["L"]
    items = [
        ("web-design.html", "Web Design &amp; Development", "web-design"),
        ("social-media.html", "Social Media Management", "social-media"),
        ("photo-video.html", "Photo &amp; Video Production", "photo-video"),
        ("marketing.html", "Marketing", "marketing"),
    ]
    lis = "".join(
        f'<li><a class="chip" href="{L}{href}"{cur(current, key)}>{label}</a></li>'
        for href, label, key in items
    )
    return f'<nav class="chips-section" aria-label="Services"><ul class="chips">{lis}</ul></nav>'


def hero(c, title_html, lead_html="", stem=None, extra=""):
    A = c["A"]
    cls = "hero" if stem else "hero hero--solo"
    media = ""
    if stem:
        media = (
            f'<figure class="hero__media"><img src="{A}images/photos/{stem}-1600.webp" '
            f'srcset="{A}images/photos/{stem}-800.webp 800w, {A}images/photos/{stem}-1600.webp 1600w" '
            f'sizes="{HERO_SIZES}" width="1600" height="1067" alt="{ALT[stem]}" '
            'decoding="async" fetchpriority="high"></figure>'
        )
    return (
        f'<section class="{cls}" aria-labelledby="hero-title"><div class="shell hero__grid">'
        f'<div class="hero__text"><h1 id="hero-title">{title_html}</h1>{lead_html}{extra}</div>'
        f"{media}</div></section>"
    )


def lead(text):
    return f'<p class="lead">{text}</p>'


def svc_card(tone, icon, title, text, href, n):
    tid = f"svc-{n}"
    return (
        f'<a class="svc-card" href="{href}" aria-labelledby="{tid}">{tile(tone, icon)}'
        f'<h3 class="svc-card__title" id="{tid}">{title}</h3>'
        f'<p class="svc-card__text">{text}</p>{arrow()}</a>'
    )


def qa_static(q, a):
    return f'<article class="qa glass"><h2 class="qa__q">{q}</h2><p class="qa__a">{a}</p></article>'


def accordion(items):
    parts = []
    for q, a in items:
        parts.append(
            '<details class="acc__item">'
            f'<summary class="acc__q"><h3 class="acc__q-text">{q}</h3><span class="acc__icon" aria-hidden="true"></span></summary>'
            f'<div class="acc__a"><p>{a}</p></div></details>'
        )
    return '<div class="acc">' + "".join(parts) + "</div>"


def bullets_panel(rows):
    out = []
    for name, tags in rows:
        lis = "".join(f"<li>{t}</li>" for t in tags)
        out.append(
            f'<li class="feat__row"><h3 class="feat__name">{name}</h3><ul class="tags">{lis}</ul></li>'
        )
    return '<ul class="feat__list">' + "".join(out) + "</ul>"


def page(c, title, desc, body, canonical=None, og_stem="hero", noindex=False, band=True):
    A = c["A"]
    head = [
        "<meta charset=\"utf-8\">",
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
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
            f'<meta property="og:image" content="{SITE}images/photos/{og_stem}-1600.webp">',
            '<meta property="og:image:width" content="1600">',
            '<meta property="og:image:height" content="1067">',
            '<meta name="twitter:card" content="summary_large_image">',
            f'<meta name="twitter:title" content="{title}">',
            f'<meta name="twitter:description" content="{desc}">',
            f'<meta name="twitter:image" content="{SITE}images/photos/{og_stem}-1600.webp">',
        ]
    head += [
        f'<link rel="icon" href="{A}images/brand/logo-buldiy.png" type="image/png">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link rel="stylesheet" href="{FONTS_BAND if band else FONTS_INTER}">',
        "<script>document.documentElement.classList.add('js')</script>",
        f'<link rel="stylesheet" href="{A}css/site.css">',
        f'<script src="{A}js/site.js" defer></script>',
    ]
    head_html = "\n  ".join(head)
    return (
        f"<!-- {c['file']} - {PAGE_VER.get(c['file'], VER)} - {DATE} -->\n"
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n  ' + head_html + "\n</head>\n<body>\n"
        '<a class="skip-link" href="#main">Skip to content</a>\n'
        + header(c)
        + "\n<main id=\"main\">\n"
        + body
        + "\n</main>\n"
        + footer(c)
        + "\n</body>\n</html>\n"
    )


def ctx(file, active, abs_mode=False):
    if abs_mode:
        return {"file": file, "active": active, "A": "/buldiy-website/", "L": "/buldiy-website/"}
    return {"file": file, "active": active, "A": "./", "L": ""}


def canon(file):
    return SITE if file == "index.html" else SITE + file


# ---------- page bodies ----------

def body_home(c):
    h = hero(
        c,
        'Powerful Software. Proven Marketing. <span class="grad">Real Growth.</span>',
        stem="hero",
        extra=(
            '<p class="strip">Operating and supporting clients across 25+ countries.</p>'
            '<div class="btn-row"><a class="btn" href="contact.html">Get in contact with us</a></div>'
        ),
    )
    services = f"""<section class="section" aria-labelledby="services-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <h2 id="services-title"><span class="grad">Services</span></h2>
    </div>
    <ul class="svc-compact-grid">
      <li data-reveal><a class="svc-compact" href="web-design.html" aria-labelledby="sc-web">{tile("web", "monitor")}<span class="svc-compact__name" id="sc-web">Web Design &amp; Development</span>{arrow()}</a></li>
      <li data-reveal><a class="svc-compact" href="social-media.html" aria-labelledby="sc-social">{tile("social", "social")}<span class="svc-compact__name" id="sc-social">Social Media Management</span>{arrow()}</a></li>
      <li data-reveal><a class="svc-compact" href="photo-video.html" aria-labelledby="sc-photo">{tile("photo", "camera")}<span class="svc-compact__name" id="sc-photo">Photo &amp; Video Production</span>{arrow()}</a></li>
    </ul>
    <p class="more-link"><a class="link-arrow" href="marketing.html">Marketing{svg("arrow")}</a></p>
  </div>
</section>"""
    crm = f"""<section class="section sw" aria-labelledby="crm-title">
  <div class="shell sw__grid">
    <div class="sw__intro" data-reveal>
      <p class="pill">CRM</p>
      <h2 id="crm-title">Everything in <span class="grad">One Place</span></h2>
      <p class="lead">Access your full suite of tools to build, launch, and scale your marketing.</p>
      <div class="btn-row">
        <a class="btn" href="crm.html">CRM</a>
        <a class="link-arrow" href="crm.html#pricing">View Pricing{svg("arrow")}</a>
      </div>
    </div>
    <div class="glass feat" data-reveal>
      {bullets_panel([
          ("CRM System", ["See all contacts info", "Filters &amp; relations", "Conversions", "Pipelines"]),
          ("Automations", ["Marketing automation", "Social post scheduling", "Detailed Reporting", "AI Employees"]),
          ("Sites &amp; Forms", ["Website &amp; funnels", "Forms &amp; Surveys", "Web chatbots", "QR Codes"]),
          ("Other Tools", ["Custom Calendars", "Communities", "Drag &amp; Drop emails"]),
          ("Ecommerce", ["Payments", "Inventory management", "Client billing", "Invoicing tools"]),
          ("Mobile App", ["Mobile lead hub", "Real-time bookings", "Instant outreach", "Organized dashboard"]),
      ])}
    </div>
  </div>
</section>"""
    ai = f"""<section class="section sw" aria-labelledby="ai-title">
  <div class="shell sw__grid">
    <div class="sw__intro" data-reveal>
      <p class="pill">Buldiy AI</p>
      <h2 id="ai-title">Stop Coding.<br> Start <span class="grad">Creating with Buldiy AI.</span></h2>
      <p class="lead">Meet your new intelligent assistant. Transform simple text prompts into fully responsive, conversion-ready websites in seconds.</p>
      <div class="btn-row">
        <a class="btn btn--grad" href="{LIVE}buldiy-ai">Explore Features</a>
      </div>
    </div>
    <div class="glass feat" data-reveal>
      {bullets_panel([
          ("Instant Generation", ["Turn ideas into live pages", "No technical skills needed", "Bypass development time"]),
          ("Smart Responsive Design", ["Flawless on every screen", "Automatic mobile scaling", "Perfect fluid grids"]),
          ("Conversion-Focused Copy", ["Persuasive sales text", "Tailored to your industry", "Drives immediate action"]),
          ("Chat-Driven Tweaks", ["Refine via simple chat", "Change styles instantly", "Real-time visual feedback"]),
          ("Built-In Automation", ["Direct CRM connection", "Capture leads instantly", "Launch workflows on day one"]),
      ])}
    </div>
  </div>
</section>"""
    return h + services + crm + ai + BAND


def body_marketing(c):
    h = hero(
        c,
        "Build Your Brand’s Future",
        lead("Work with professional problem solvers who deliver fast results and support you around the clock."),
        stem="marketing",
    )
    hub = f"""<section class="section" aria-labelledby="hub-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <h2 id="hub-title"><span class="grad">Reach More, Stress Less</span></h2>
      <p class="lead">Let Buldiy handle your social media and run your website so you can stay focused on running your business. We boost your visibility, strengthen your image, and help you reach your goals, without added stress.</p>
    </div>
    <ul class="hub-grid">
      <li data-reveal>{svc_card("web", "monitor", "Web Design &amp; Development", "Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.", "web-design.html", "web")}</li>
      <li data-reveal>{svc_card("social", "social", "Social Media Management", "Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.", "social-media.html", "social")}</li>
      <li data-reveal>{svc_card("photo", "camera", "Photo &amp; Video Production", "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.", "photo-video.html", "photo")}</li>
    </ul>
  </div>
</section>"""
    faq = accordion([
        ("What services does Buldiy Marketing offer?", "We provide a full range of digital marketing solutions, including social media management (SMMA), web design and development, SEO, paid advertising (Google &amp; social ads), content creation, branding, and more specific marketing services."),
        ("Do you work with businesses worldwide?", "Yes! Buldiy Marketing is a global software and marketing company. We work with clients from all over the world, delivering solutions and strategies that suit both local and international markets."),
        ("How can social media management services help my business?", "Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively."),
        ("Do you design and develop websites/funnels?", "Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads."),
        ("Can you handle both small businesses and large companies?", "Yes, we do work with businesses of any size! We work with startups, small/medium businesses, and large enterprises. Our strategies are scalable and designed to fit your specific needs and budget."),
        ("Do you offer ongoing support and maintenance?", "Yes, we always 24/7 provide ongoing support for our clients."),
        ("Why is Buldiy Marketing more affordable than other agencies?", "We focus on delivering digital marketing services at competitive prices by using efficient systems, automation tools, and a remote-first model. Plus, due to our large customer base, this allows us to reduce overhead costs and pass the savings directly to our clients, without losing on quality."),
    ])
    faq_sec = f"""<section class="section" aria-labelledby="faq-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <h2 id="faq-title">Marketing Services <span class="grad">101</span></h2>
    </div>
    {faq}
  </div>
</section>"""
    return h + hub + faq_sec + BAND


def body_web(c):
    h = hero(
        c,
        "Web Design &amp; Development",
        lead("We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand."),
        stem="web-design",
    )
    body = f"""<section class="section">
  <div class="shell--narrow stack">
    <div class="glass intro-card">
      <p class="lead">Generate high-converting landing pages instantly or let our experts craft a custom, mobile-optimized experience. We build fast, beautiful, and fully functional websites tailored perfectly to your business identity.</p>
      <p class="lead">We offer seamless domain registration, transfer, and management services, ensuring your digital real estate is always protected, active, and perfectly routed.</p>
      <p class="lead">Includes domain name management, hosting and email services.</p>
      <div class="btn-row"><a class="btn" href="contact.html">Get in contact with us</a></div>
    </div>
    {qa_static("Do you design and develop websites/funnels?", "Absolutely. We create high-performing, mobile-friendly websites/funnels using our software, designed for your business. We will build you something that convert visitors into customers or leads.")}
  </div>
</section>"""
    return h + body + BAND + chips(c, "web-design")


def body_social(c):
    h = hero(
        c,
        "Social Media Management",
        lead("We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure."),
        stem="social-media",
    )
    body = f"""<section class="section">
  <div class="shell--narrow stack">
    <div class="glass intro-card">
      <p class="lead">Engage your audience and build your brand with data-driven social media strategies. We handle everything from content creation to community management across all major platforms to maximize your online footprint.</p>
      <div class="btn-row"><a class="btn" href="contact.html">Get in contact with us</a></div>
    </div>
    {qa_static("How can social media management services help my business?", "Our social media marketing services are designed to boost your online presence, increase engagement, and generate more leads. We manage platforms like Facebook, Instagram and TikTok to help your brand grow effectively.")}
  </div>
</section>"""
    return h + body + BAND + chips(c, "social-media")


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
    A = c["A"]
    items = []
    for stem, alt, w8, h8, w16, h16 in GALLERY_PHOTOS:
        base = f"{A}images/gallery/{stem}"
        items.append(
            f'<li><a class="gallery__link" href="{base}-1600.webp">'
            f'<img src="{base}-800.webp" srcset="{base}-800.webp 800w, {base}-1600.webp {w16}w" '
            f'sizes="(min-width: 768px) 33vw, 50vw" width="{w8}" height="{h8}" '
            f'loading="lazy" decoding="async" alt="{alt}"></a></li>'
        )
    return (
        '<section class="section gallery-section" aria-labelledby="gallery-title">\n'
        '  <div class="shell">\n'
        '    <div class="section-head" data-reveal>\n'
        '      <h2 id="gallery-title">Professional Photos, <span class="grad">Lasting Impressions</span></h2>\n'
        '      <p class="lead">Browse professional photos captured by our in-house team, showcasing the quality of our photo and video production services. We offer full video production as well, and this section will be updated in the future to include our video projects alongside our photography.</p>\n'
        '    </div>\n'
        '    <ul class="gallery" data-gallery>' + "".join(items) + "</ul>\n"
        '  </div>\n'
        '</section>\n'
    )


def body_photo(c):
    h = hero(
        c,
        "Photo &amp; Video Production",
        lead("We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence."),
        stem="photo-video",
    )
    return h + gallery_section(c) + BAND + chips(c, "photo-video")


def body_crm(c):
    h = hero(
        c,
        "Everything in One Place",
        lead("Access your full suite of tools to build, launch, and scale your marketing."),
        stem="crm",
        extra='<div class="btn-row"><a class="btn" href="#pricing">View Pricing</a></div>',
    )
    rows = [
        ("CRM System", "Organize. Track. Connect.", "Track New Leads, In Progress setups, and Closed accounts. Keep your entire sales pipeline visible at a glance with interactive drag-and-drop boards."),
        ("Automations", "Automate. Simplify. Scale.", "Visually map out complex workflows with AI Automator. Trigger marketing actions, send welcome series, and automatically move contacts to hot leads without lifting a finger."),
        ("Ecommerce", "Sell. Manage. Grow.", "Handle product variations, specifications, and dynamic pricing with ease. Show detailed specifications, automatically calculate VAT, and seamlessly guide customers to checkout."),
        ("Scheduling", "Book. Sync. Meet.", "Organize your team's schedule, block deep work sessions, and manage client meetings in an intuitive calendar view. Let the autonomous scheduler handle the heavy lifting."),
        ("Financials", "Bill. Collect. Expand.", "Keep a steady pulse on your business financials. Track total revenue in real-time, view live sales notifications, and watch your balance climb with every new closure."),
    ]
    lis = []
    for i, (label, title, text) in enumerate(rows, 1):
        lis.append(
            f'<li data-reveal><article class="glass feature-card">'
            f'<div class="feature-card__top"><span class="feature-card__num" aria-hidden="true">{i}</span>'
            f'<span class="pill">{label}</span></div>'
            f'<h2 class="feature-card__title">{title}</h2>'
            f'<p class="feature-card__text">{text}</p>'
            f"</article></li>"
        )
    features = f"""<section class="section" aria-labelledby="manage-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <h2 id="manage-title">Manage Clients, Bookings, And Sales Effortlessly</h2>
      <p class="lead">Run your business from one powerful platform designed to keep everything organized and accessible. Our software helps you manage clients, track bookings, monitor sales, and stay in control of your daily operations with ease.</p>
    </div>
    <ul class="feature-grid">{"".join(lis)}</ul>
    <div class="section-cta"><a class="btn" href="#pricing">View Pricing</a></div>
  </div>
</section>"""
    inc = [
        ("Lead &amp; Contact Management", "Organize all your leads and customers in one unified database with rich profiles, activity history, and custom tags."),
        ("Pipeline Tracking", "Visualize your sales process with customizable drag-and-drop kanban boards to close deals faster."),
        ("Automated Workflows", "Put your follow-ups on autopilot. Create triggers that send emails, texts, and internal notifications automatically."),
        ("Unified Inbox", "Manage SMS, emails, social media DMs, and webchat conversations from a single, centralized dashboard."),
        ("Advanced Reporting", "Gain insights into your team's performance, conversion rates, and revenue projections with real-time analytics."),
        ("24/7 Priority Support", "Our dedicated support team is available around the clock to help you troubleshoot issues and optimize your setup."),
    ]
    inc_lis = "".join(
        f'<li data-reveal><article class="glass included-card"><h3>{t}</h3><p class="feature-card__text">{x}</p></article></li>'
        for t, x in inc
    )
    included = f"""<section class="section" aria-labelledby="inc-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <h2 id="inc-title">Everything Included With Your CRM</h2>
      <p class="lead">We prioritize your growth by delivering robust CRM solutions tailored to your business needs. Close deals faster, automate tedious tasks, and keep track of your pipelines with ease.</p>
    </div>
    <ul class="included-grid">{inc_lis}</ul>
  </div>
</section>"""

    def plan(pid, name, desc, eur_m, usd_m, eur_y, usd_y, shown, url, feats, featured=False):
        cls = "plan plan--featured" if featured else "plan"
        feat_lis = "".join(f'<li>{svg("check", stroke_w="3")}<span>{f}</span></li>' for f in feats)
        return (
            f'<li data-reveal><article class="{cls}" aria-labelledby="{pid}">'
            f'<h3 class="plan__name" id="{pid}">{name}</h3>'
            f'<p class="plan__desc">{desc}</p>'
            '<p class="plan__trial">7-Days Free Trial</p>'
            '<div class="plan__rule" aria-hidden="true"></div>'
            f'<p class="plan__price"><span class="plan__currency" data-symbol>€</span>'
            f'<span class="plan__amount" data-price data-eur-m="{eur_m}" data-usd-m="{usd_m}" '
            f'data-eur-y="{eur_y}" data-usd-y="{usd_y}">{shown}</span>'
            '<span class="plan__period" data-period>/month</span></p>'
            f'<a class="plan__btn" href="{url}">START FREE TRIAL</a>'
            '<div class="plan__users">'
            f'<div>{svg("user", filled=True)}<span>Users: Unlimited</span></div>'
            f'<div>{svg("users", filled=True)}<span>Contacts: Unlimited</span></div>'
            "</div>"
            f'<ul class="plan__features">{feat_lis}</ul>'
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
    pricing = f"""<section class="section" id="pricing" aria-labelledby="pricing-title">
  <div class="shell">
    <div class="section-head" data-reveal>
      <p class="pill">Pricing</p>
      <h2 id="pricing-title">Simple Pricing, <span class="grad">For All</span></h2>
    </div>
    {toggles}
    <p class="pricing-note">All monthly users can get 2 months off by paying yearly, contact your account manager. (Only for existing users*). If you are just starting out, please proceed with a monthly plan and then you can switch to yearly if you want and get 2 months discount.</p>
    <p class="visually-hidden" id="pricing-status" aria-live="polite"></p>
    {plans}
  </div>
</section>"""
    app = """<section class="section" aria-labelledby="app-title">
  <div class="shell">
    <div class="app-block" data-reveal>
      <h2 id="app-title">Your All-In-One Mobile Lead Management App</h2>
      <p class="lead">Buldiy Marketing gives you a powerful mobile Lead Connector that keeps everything you need on the go. Make calls, send messages, manage conversations, and stay connected with clients from one simple interface. View bookings, track form submissions, and keep your workflow running smoothly wherever you are.</p>
      <p class="lead">Stay on top of your pipeline with built-in email and SMS tools for fast, professional outreach. Every lead is organized in a clean dashboard so you can instantly see who needs attention. Buldiy Marketing’s mobile app makes managing your business easier and more effective anytime, anywhere.</p>
      <div class="btn-row">
        <a class="btn" href="https://apps.apple.com/us/app/lead-connector/id1564302502">Download on the App Store</a>
        <a class="btn btn--ghost" href="https://play.google.com/store/apps/details?id=com.LeadConnector">GET IT ON Google Play</a>
      </div>
    </div>
  </div>
</section>"""
    return h + features + included + pricing + app


def body_contact(c):
    h = hero(
        c,
        "We’re Ready To Help You",
        lead("Have a question or idea? Reach out, our team’s ready to listen."),
    )
    info = f"""<section class="section" aria-labelledby="here-title">
  <div class="shell contact-block">
    <div class="contact-intro" data-reveal>
      <h2 id="here-title">We’re Here to Help</h2>
      <h3>Get in Touch with Us Today</h3>
      <p class="lead">Quick, friendly support - always ready to help!</p>
      <p class="lead">For marketing clients, please call any of your group (Viber or WhatsApp) members, or simply call us at <a href="tel:+35722522303">+357 22 522303</a>. For software support, you can always call our CY or US phone number to reach out to us.</p>
    </div>
    <div class="glass contact-card" data-reveal>
      <h3 id="info-title">Contact Info</h3>
      <div class="contact-list">
        <div class="contact-list__group">
          <a href="tel:+35722522303">+357 22 522303 (CY)</a>
          <a href="tel:+18622420873">+1 (862) 242-0873 (US)</a>
        </div>
        <div class="contact-list__group">
          <a href="mailto:admin@buldiymarketing.com">admin@buldiymarketing.com</a>
          <a href="mailto:info@buldiy.com">info@buldiy.com</a>
        </div>
      </div>
      <p class="lead">Our main office is located in Nicosia, where our core team collaborates and manages daily operations.</p>
      <div class="btn-row"><a class="btn" href="{LIVE_CONTACT}">Get in contact with us</a></div>
    </div>
  </div>
</section>"""
    return h + info


def body_404(c):
    items = [
        ("/buldiy-website/", "Home"),
        ("/buldiy-website/marketing.html", "Marketing"),
        ("/buldiy-website/web-design.html", "Web Design &amp; Development"),
        ("/buldiy-website/social-media.html", "Social Media Management"),
        ("/buldiy-website/photo-video.html", "Photo &amp; Video Production"),
        ("/buldiy-website/crm.html", "CRM"),
        ("/buldiy-website/contact.html", "Contact"),
    ]
    lis = "".join(f'<li><a class="chip" href="{href}">{label}</a></li>' for href, label in items)
    return f"""<section class="notfound">
  <div class="shell">
    <h1>Page not found</h1>
    <nav aria-label="Pages">
      <ul class="chips">{lis}</ul>
    </nav>
  </div>
</section>"""


# (file, active, title, description, body function, og image stem, uses Playfair band)
PAGES = [
    ("index.html", "home", "Buldiy Marketing | Powerful Software. Proven Marketing. Real Growth.",
     "Powerful Software. Proven Marketing. Real Growth. Operating and supporting clients across 25+ countries.",
     body_home, "hero", True),
    ("marketing.html", "marketing", "Marketing | Buldiy Marketing",
     "Work with professional problem solvers who deliver fast results and support you around the clock.",
     body_marketing, "marketing", True),
    ("crm.html", "crm", "CRM | Buldiy Marketing",
     "Access your full suite of tools to build, launch, and scale your marketing.",
     body_crm, "crm", False),
    ("web-design.html", "web-design", "Web Design &amp; Development | Buldiy Marketing",
     "We create high-quality, modern websites with fast and reliable delivery, fully mobile-optimized designs, and an SEO-ready structure tailored for your brand.",
     body_web, "web-design", True),
    ("social-media.html", "social-media", "Social Media Management | Buldiy Marketing",
     "We manage your social channels with weekly content posting, strategic growth and engagement, creative reels, and consistent efforts to boost online exposure.",
     body_social, "social-media", True),
    ("photo-video.html", "photo-video", "Photo &amp; Video Production | Buldiy Marketing",
     "We deliver professional photography, high-end video production, expert editing and retouching, and branded visual content that elevates your business presence.",
     body_photo, "photo-video", True),
    ("contact.html", "contact", "Contact | Buldiy Marketing",
     "Have a question or idea? Reach out, our team’s ready to listen.",
     body_contact, "hero", False),
]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    for file, active, title, desc, body_fn, stem, band in PAGES:
        c = ctx(file, active)
        html = page(c, title, desc, body_fn(c), canonical=canon(file), og_stem=stem, band=band)
        write(os.path.join(OUT, file), html)
        print("wrote", file)

    c404 = ctx("404.html", None, abs_mode=True)
    html404 = page(c404, "Page not found | Buldiy Marketing", "", body_404(c404), canonical=None, noindex=True, band=False)
    write(os.path.join(OUT, "404.html"), html404)
    print("wrote 404.html")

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
