# Buldiy Marketing: standalone website (v2.0.0)

Static HTML, CSS and JavaScript for GitHub Pages. No framework, no CDN script, no build step for the browser. Built 2026-12-17 from the live Buldiy Ltd site (buldiymarketing.com) and the client's approved wording. Domain Management is not a page: its wording sits in Web Design & Development.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

## Pages

| File | Page |
|---|---|
| `index.html` | Home |
| `marketing.html` | Marketing (services hub and FAQ) |
| `crm.html` | CRM: features, Everything Included, pricing (`#pricing`), mobile app |
| `web-design.html` | Web Design & Development (domain, hosting and email wording) |
| `social-media.html` | Social Media Management |
| `photo-video.html` | Photo & Video Production, with Buldiy's own photo gallery and lightbox |
| `contact.html` | Contact: contact details (the live form is linked, not copied) |
| `404.html` | Not found (uses `/buldiy-website/` paths, as the site is served at that path) |

Also: `sitemap.xml`, `robots.txt`, `.nojekyll`.

## Files

- `tools/build.py`: the generator. Writes every page, `sitemap.xml`, `robots.txt`, `.nojekyll`, and `css/site.css`. Copy, prices, gallery list, navigation, footer and photo slots all live here.
- `tools/site.src.css`: the readable stylesheet source (design tokens first). `build.py` minifies it into `css/site.css` and drops any selector whose class name no page or script uses. Edit this file, not `css/site.css`.
- `css/site.css`: generated. Do not edit by hand.
- `js/site.js`: progressive enhancement only. Header, Services panel, mobile menu, pricing toggles, reveal, counters, scroll story, marquee pause, AI prompt typing, bento spotlight, lightbox. The site works without it. A small inline script in each page's head adds the `js` class before the stylesheet loads.
- `images/brand/`: logo (webp and png; the png is the favicon) and two background blobs (not used by v2.0.0 pages).
- `images/photos/`: stock mood photos, each as `{stem}-800.webp` and `{stem}-1600.webp` (3:2). See `CREDITS.md`.
- `images/gallery/`: Buldiy's own photos for the gallery on `photo-video.html`: 15 photos in the live order, each as 800 px and 1600 px WebP. Each photo keeps its own shape (no crop).
- `CREDITS.md`: sources and licences for every photo used.

## Editing

- Text, prices, navigation, footer, contact details and photo slots: change `tools/build.py`, then run `python tools/build.py` from the repository root. The generator writes all pages and the stylesheet.
- Styles: change `tools/site.src.css`, then run `python tools/build.py`.
- Behaviour: change `js/site.js` directly (keep it under the size budget in the UI direction spec).
- Business facts: the phone numbers and emails appear in `footer()` and in `body_contact()` in `tools/build.py`. Search the file for the old value and change every match, then rebuild.
- Prices: the `plan(...)` calls in `body_crm()` hold the monthly and yearly values for EUR and USD (`59.50 / 119 / 297.50` monthly EUR, with the USD and yearly values stored beside them).
- "Get in contact with us" buttons go to `contact.html`. Only `contact.html` links to the live form at https://buldiymarketing.com/contact.
- Login: `LOGIN` at the top of `tools/build.py`.

## Preview on your computer

Open a terminal in the repository root and run:

    python -m http.server 8000

Then open http://localhost:8000/ in a browser. The 404 page links to `/buldiy-website/`, so to check it locally serve the folder's parent under that name.

## Publish (GitHub Pages)

1. Put the contents of this folder at the root of the `buldiy-website` repository (not inside a sub-folder).
2. In the repository settings, open Pages, choose "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Wait for the Pages build, then check https://abdulhadi089.github.io/buldiy-website/.

All links between pages are relative, so the site works under the `/buldiy-website/` path.

## Changelog

- v2.0.0, 2026-12-17: redesign ("Bold & premium"), per `Customers/Buldiy Ltd/AGENT/ui-direction-standalone.md`.
  - Look: near-black sections with slow blue, violet and red glows from the Buldiy gradient; large Inter headlines; bento grids; a sticky scroll story; a marquee strip on the four service and CRM pages; a counter; a pricing card set with the Pro plan featured; an accordion FAQ; a photo gallery with the lightbox restyled. The logo files are unchanged from v1.
  - Header: Services (Web Design & Development, Social Media Management, Photo & Video Production, with a Marketing panel), CRM, Buldiy AI (live link), Contact (gradient button), Login. Careers is in the footer only. On small screens the links open from a menu button.
  - Home: a single stat, "25+ countries". "24/7 Priority Support" and "7-Days Free Trial" appear only on the CRM page. No flag strip and no integrations logo wall.
  - Social page: the marquee reads "Facebook · Instagram · TikTok" as plain text.
  - Photos: 23 new stock mood photos (Unsplash) and 2 older stock photos (`crm`, `marketing`) are used; every stock image has `alt=""`. Gallery: the same 15 Buldiy photos, unchanged.
  - Build: `tools/build.py` writes all pages and minifies `tools/site.src.css` into `css/site.css`. Unused selectors are dropped at build time.
  - Removed: the 26 files of the 13 new photo stems that no page used (candidates that failed the slot check or were spares not needed), and `_staging/`. The v1 stock files `hero`, `web-design`, `social-media` and `photo-video` are no longer referenced; they are kept in `images/photos/` (credits in the v1.2.0 history).
  - Accessibility: skip link; keyboard use of the Services panel, the mobile menu, pricing toggles, the lightbox and the marquee pause. Pages were checked with JavaScript off and with reduced motion on.
- v1.2.0, 2026-12-17: Buldiy's own gallery on `photo-video.html`, with a lightbox.
- v1.1.0, 2026-12-17: review round (photos, contact, CRM, header, service pages, fonts).
- v1.0.0, 2026-12-17: first build. Seven pages plus 404.

## Open items

- Gallery (`photo-video.html`): six photos show other businesses' names or logos: `gallery-06`, `gallery-09`, `gallery-11`, `gallery-13`, `gallery-14`, `gallery-15`. Still unconfirmed with the client. If the client says no, remove those entries from `GALLERY_PHOTOS` in `tools/build.py` and their files, then rebuild.
- Gallery: not used: `marketing-04` (a second copy of the chicken sign) and `marketing-extra-01` (a face photo; written consent needed).
- Home: the line "Operating and supporting clients across 25+ countries." appears both in the hero and in the single stat below it. Decide whether one of them should go.
- Marketing FAQ: the answer "Yes, we always 24/7 provide ongoing support for our clients." is SC wording. The decision that "24/7 Priority Support" and "7-Days Free Trial" appear only on the CRM page is kept; confirm that this FAQ sentence is acceptable.
- The stock photos are Unsplash images, decorative only. Replace them with the client's own photos when they are supplied.
- The footer's Instagram icon (drawn as SVG here) and GDPR badge are loaded from the live site's storage. Save a copy into `images/brand/` if the client wants them hosted here.
- Not built here (linked to the live site): Buldiy AI, Careers, Become An Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions.
