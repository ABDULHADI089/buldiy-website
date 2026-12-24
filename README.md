# Buldiy Marketing: standalone website (v4.5.0 "Buldiy Universe")

Static HTML, CSS and JavaScript for GitHub Pages. No framework and no build step in the browser: `tools/build.py` writes the pages, `css/site.css` and `js/three/b-path.js`. Last built 2026-12-24 (v4.5.0) from the Buldiy Ltd site content (`Customers/Buldiy Ltd/AGENT/site-content-2026-12-16.md`) and the copy already live on the v3.1.0 standalone site. Not a GoHighLevel site.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

v4 design spec: `Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.md`. Light and dark spec (part 2): `Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.4-light.md`. Previous versions: v3.1.0 `812361d` (white, Archivo), v2.0.0 `0de912b` (dark).

## What v4 is

- A 3D Buldiy universe: the ribbon "B" from the logo, traced into a path (`tools/build.py` `B_STROKES`) and drawn live with Three.js (glowing shells; the bloom pass is off, see the changelog). The camera reacts to the scroll position but never holds it. On Home the five services are one row of cards from 1024 px (three across from 768, two from 640, one column on phones), each card a real link.
- Full-screen scenes (Web, Social, Photo & Video) that scroll past like the rest of the page, a horizontal photo reel (Buldiy's own photos, a native scroller), a CRM roller whose five steps stack and turn colour as they enter, the Buldiy AI prompt, a CTA burst.
- Four runtime tiers (full, lite, flat, static) and a no-JavaScript version of every page. Reduced motion and a Pause button give the static version. v4.4: nothing is pinned, snapped or sticky, and there is no smooth-scroll library: one wheel tick always moves the page.
- Fonts: Anybody (display) and Manrope (text, Greek subset for "ΗΕ 461255"), one Google Fonts request.

## Pages

| File | Page | Notes |
|---|---|---|
| `index.html` | Home | Hero with the 3D B, Services track, marquee, three scenes, photo reel, CRM roller, Buldiy AI, CTA. Intro once per tab session. |
| `marketing.html` | Marketing | Photo fan hero, statement, service cards stacked in the page flow, FAQ. |
| `crm.html` | CRM | Live deal board in the hero, module tabs (CRM, Automations, Ecommerce, Scheduling, Financials), plans with EUR/USD and monthly/yearly toggles, mobile app. |
| `web-design.html` | Web Design & Development | Frame hero (full: the photo settles as the hero passes), statement, what is included (domain, hosting, email), Q&A. |
| `social-media.html` | Social Media Management | Photo hero (full: the photo settles as the hero passes), statement, Q&A card. |
| `photo-video.html` | Photo & Video Production | Collage hero, the 3D photo wall (26 photos, `js/gallery/wall3d.js`, own viewer), lead paragraph. |
| `contact.html` | Contact | Postcard, live contact links, Nicosia office line. |
| `buldiy-ai.html` | Buldiy AI (v4.5) | Photo hero (`ai-hero`), the prompt example and `ai-detail` photo, five feature cards (`#bento-features`), closing CTA to the CRM pricing. |
| `careers.html` | Careers (v4.5) | Photo hero (`careers-hero`), the four roles, `careers-culture` photo, Explore Roles (3), Hiring FAQ (4), the application form (GHL iframe). |
| `become-an-affiliate.html` | Become an Affiliate (v4.5) | 3D B hero with Sign up now and Affiliate Login, three program cards, essentials (40% recurring, monthly payouts, 120-day cookie), two-tier and FAQ, the sign-up form (GHL iframe). |
| `affiliate-terms.html` | Affiliate Legal Terms (v4.5) | Legal document, 11 sections, contents with anchor links, 68 character column, print styles. |
| `privacy-policy.html` | Privacy Policy (v4.5) | Legal document, 6 sections, contents, print styles. |
| `terms-and-conditions.html` | Terms & Conditions (v4.5) | Legal document, 12 sections, contents, print styles. |
| `404.html` | Not found | No 3D, no GSAP, `noindex`. Absolute `/buldiy-website/` paths. |

## v4.5.0: new pages, forms, legal text, gallery and polish (2026-12-18)

Built by `tools/build.py` only. Text is the live text of 2026-12-18 (`Customers/Buldiy Ltd/AGENT/site-content-2026-12-16.md` for the pages, `legal-text-2026-12-18.md` for the three legal documents). Nothing was added that the live site does not say.

**Forms (no fake forms).** `FORM_SLOTS` in `tools/build.py` has one entry per form: `careers-apply`, `affiliate-signup`, `contact`. Each is the live GHL form, embedded in an iframe (`api.leadconnectorhq.com`, white card, `loading="lazy"`) with a small link under it to the live page's form for no-JS or a blocked iframe. The frame heights are set per breakpoint in `tools/site.src.css` (`.formslot--<key>`): careers 1500 / 1100 / 1000 px, affiliate 1000 / 900 / 800 px, contact 900 / 800 / 700 px (at under 768 / 768 to 1023 / 1024 px and up). These are estimates from the field count of each live form, because the build sandbox cannot load the live forms. A frame shorter than its form scrolls inside itself and takes the wheel, so the heights must cover the form at each width: measure them on the live embed and adjust the CSS. An entry with `"embed": ""` falls back to a button to the live page. The contact page's old button to the live form is replaced by the contact embed.

**Photo slots.** `PHOTO_PLACEHOLDERS` in `tools/build.py` has four entries: `careers-hero` (wide), `careers-culture` (4:5), `ai-hero` (wide), `ai-detail` (4:5). All four are `ready: True` with the files in `images/stock-hd/` (800, 1600 and 2400 px; 4:5 and 16:10). Setting `ready: False` draws an empty tinted block of the same shape instead, so nothing breaks while a photo is missing.

**Legal text.** `tools/legal/affiliate-terms.txt`, `privacy-policy.txt` and `terms-and-conditions.txt` hold the body text, word for word from `legal-text-2026-12-18.md`. To swap the text, replace these files (format: `# ` title, `Last Updated:` line, `## ` numbered section, `• ` bullet, any other line a paragraph, `[[words]]` a link to contact.html). "Last Updated" is a GHL merge tag (a dynamic date), so it is rendered as the value seen live, `17/12/2026`, with an HTML comment in the built page saying so. A contents list with anchor links appears when a document has 5 sections or more (all three do). The privacy "Contact Page" link points to contact.html.

**Relinks.** Every internal link goes to a local page: header, mobile menu, footer, CTAs, and the 404 page. The only `buldiymarketing.com` hrefs left are the Login link (`https://app.buldiymarketing.com/`), the three CRM plan checkout links, the form fallbacks above, and the `mailto:admin@buldiymarketing.com` address (a mailto, kept as on the live site). The Affiliate Login link is `https://buldiymarketing.app.clientclub.net/`. The Buldiy AI buttons point to `crm.html#pricing` (the live link was `/crm-pricing`). The affiliate form fallback points to `become-an-affiliate#form-77sdYDJStW` (the live sign-up anchor).

**Marketing gallery (`marketing.html`).** A 3 by 2 grid of 4:5 tiles, 16 px gaps, 16 px rounded corners, under the live heading "Professional Photos, Lasting Impressions". Each tile is a link to the existing lightbox (keyboard: Enter or Space), `loading="lazy"`, with `srcset`. Order: gallery-02, gallery-04, gallery-05, gallery-12, gallery-03, gallery-10. All six are Buldiy's own photos (`images/gallery/`, the own set gallery-01 to gallery-15; alt text from the own photo list). No stock photo is in the gallery (ui-direction-standalone.md, P-GAL). No captions. Hover zoom 1.04 only with a fine pointer and motion allowed.

**Polish (whole site, text unchanged).**
- Changed: tilt amplitude 16 to 6 degrees (about 3 degrees at the edge) and the glare halved (`js/fx/tilt.js`); cursor glow 280 to 180 px and half the opacity; background glow field about 40% weaker (dark); hero 3D B drop shadow softer; service card shadows neutral (no coloured glow); stickers flat (solid violet, no tilt, no 3D shadow); collage tilts -6/6 to -2/2, postcard 3 to 1 degrees, fan cards 8 to 3 degrees; marquee text smaller; gradient underlines and rules replaced by solid colour (spec rule, header current item, hover underlines, modules bar, window top bar); scene titles capped at 72 px from 1280 px.
- Removed: the second marquee row; the window top gradient bar.
- Kept: the 3D B, the subtle motion, the tiers and reduced-motion handling, the flood CTA, the primary and secondary buttons.
- Not changed: the spacing scale (already one scale of tokens: `--b4-sec` for sections, `--b4-s-*` for gaps); the type scale (the tokens are unchanged, a few component sizes remain); the radius family (8, 16, 24 px).

**Sizes.** `css/site.css` is about 74 KB raw (over the 56 KB budget) after the six pages, the forms, the legal layout, the gallery and the photo wall were added. Gzip is about 15 KB.

**Light and dark.** Every new component uses the existing tokens, so both schemes follow `prefers-color-scheme`. The forms sit on a white card in both schemes (the GHL iframe is white).

## Tiers (decided once per page load: `js/tier.js`, written to `html[data-tier]`)

| Tier | When | What runs |
|---|---|---|
| `full` | desktop, fine pointer, at least 4 cores and 4 GB, at least 1024 px, WebGL2 with a hardware renderer | 3D B with glow shells (bloom pass off), kinetic hero, magnetic buttons, tilt, glow cursor, reveals (once, on enter), the services row, the CRM tabs; nothing pinned |
| `lite` | phones, tablets, weaker laptops with WebGL2 | 3D B with glow shells, the services row (one column on phones), reveals, native swipe reels, the CRM tabs, the CRM roller stacked |
| `flat` | no WebGL2, software GL, save-data, 2G/3G, 1 GB or less, or a runtime fallback | the still B poster (floats slowly), the services row, reveals, the CRM tabs |
| `static` | reduced motion, or Pause motion pressed | still poster, all content in flow, no animation; the services row as a plain grid (no scroll-snap) |
| no JS | JavaScript off or an old browser | every page complete in flow; menus open on hover or focus; EUR monthly pricing |

Testing override (harmless on normal visits): `?tier=full`, `?tier=lite`, `?tier=flat` or `?tier=static` in the address. `?debug=fps` shows a frame-rate readout on Home; `?adapt=0` turns off the automatic quality steps (testing only).

## Files

```
index.html marketing.html crm.html web-design.html social-media.html photo-video.html contact.html 404.html   (generated)
css/site.css                  (generated from tools/site.src.css, minified)
tools/build.py                (generator: pages, CSS, js/three/b-path.js, sitemap, robots)
tools/site.src.css            (readable stylesheet source: tokens, components, tier layouts)
tools/make_poster.py          (Pillow: b-poster-600.webp and b-poster-1200.webp from the 3000 px logo)
tools/trace-b.html            (dev only, not linked: the B path over the logo, to check alignment)
js/main.js  js/tier.js        (entry; tier detection)
js/ui/header.js  board.js  tabs.js  pricing.js  lightbox.js  motion-toggle.js
js/fx/kinetic.js  magnetic.js  tilt.js  cursor.js  marquee.js  intro.js
js/motion/setup.js  home.js  inner.js     (GSAP and ScrollTrigger; the reveals and the page scroll stories; no pins)
js/three/universe.js  ribbon.js  b-path.js (generated)
vendor/three/  vendor/gsap/  vendor/VERSIONS.txt  vendor/LICENSES/
images/brand/b-poster-600.webp  b-poster-1200.webp  (B poster, made by tools/make_poster.py)
images/stock-hd/              stock photos, WebP at 800, 1600 and 2400 px (see MANIFEST.md there); og/ holds the five 1200 x 630 JPG share images
tools/make_og.py             (Pillow: the og/ JPGs from the stock-hd 1600 px files)
```

`js/site.js` (v3) is replaced by the modules above and was deleted. Git keeps it.

## Behaviour

- Keyboard: skip link first; on Home "Skip intro" second (also Esc). Services menu, mobile menu, deal board, module tabs (arrows, Home, End), pricing toggles, accordion, lightbox (arrows, Esc, focus returns to the photo). Focus in a horizontal reel or strip scrolls that row; nothing else moves the page.
- Pause motion (header, every page): stores the choice and reloads at the same scroll position as a static page. Play motion removes the choice and reloads. Reduced motion has the same effect automatically.
- Intro (Home, once per tab session): the B draws itself for about 0.9 s and the intro is gone within 1.5 s at most; skippable (button or Esc); the page underneath is never held back; never with reduced motion.
- Deal board: click or drag a deal to the next stage. The Home demo moves one deal once, unless you touch the page first.
- Photos: the reel and the sheet open the lightbox. The photo & video wall has its own viewer (click or Enter; arrows; Esc). Each gallery on a page has its own photo list.
- Colour scheme: follows the device's light or dark setting (`prefers-color-scheme`). No toggle, nothing stored. Changing the setting while a page is open switches the page, the header and the 3D background at once, with no reload. The lightbox stays dark in both.

## Editing

- Copy: every visible string comes from `tools/build.py` (page bodies) and the cited lines of the site content. Change the text there, then run `python tools/build.py` from the repo root.
- Styles: edit `tools/site.src.css` (tokens are at the top, copied from the v4 spec section 5), then run the build. The build drops selectors whose class names no page or script uses.
- The B shape: `B_STROKES` in `tools/build.py` (normalised [-1, 1] points). Build, then open `tools/trace-b.html` to see the path over the logo. Keep the point count.
- The B poster: `python -I tools/make_poster.py` (needs Pillow and the 3000 px source PNG; the path is at the top of the script).
- Run `python tools/build.py` after any change. It writes every page, `css/site.css`, `js/three/b-path.js`, `tools/trace-b.html`, `sitemap.xml`, `robots.txt` and `.nojekyll`.

## Sizes and budgets (measured 2026-12-18, v4.4.0)

Gzip sizes (level 9, computed from the files):

| File | Raw | Gzip | Budget |
|---|---|---|---|
| `css/site.css` | 60.1 KB (61,483 bytes) | 12.3 KB | 56 KB raw ✗ (over by 4.1 KB; part 2 added 4.0 KB raw, 0.9 KB gzip; see open items) |
| `index.html` | 65.3 KB (66,907 bytes) | 8.7 KB | 55 KB raw ✗ (over by about 10.3 KB; see open items) |
| `crm.html` | 33.7 KB | 7.4 KB | 75 KB ✓ |
| other pages (6) | 9.0 to 50.9 KB | 2.5 to 6.6 KB | 55 KB ✓ |
| `vendor/gsap` + `ScrollTrigger` | 118 KB | 46.5 KB | ≈ 46 KB ✓ |
| `vendor/three` (core + module) | 749 KB | 191 KB | ≈ 175 KB ✗ (over by about 16 KB) |
| bloom addons in `vendor/three/addons/postprocessing` | (shipped) | (shipped) | not loaded (`BLOOM_ON = false`) |
| `js/three/universe.js` | 20.9 KB (21,352 bytes) | 7.5 KB | own JS (part 2: the light and dark theme table and the shader uniforms) |
| `images/brand/b-poster-600.webp` | 42.5 KB | (already compressed) | ≤ 50 KB ✓ |
| `images/brand/b-poster-1200.webp` | 99.4 KB | (already compressed) | ≤ 140 KB ✓ |
| own JS (`js/**`, unminified, 20 files) | 70.9 KB | 27.7 KB (sum of the per-file gzip sizes) | core + fx + motion + three ≈ 98 KB ✓ |
| `images/stock-hd/og/*.jpg` (5 share images, 1200 x 630) | 120.8, 74.5, 28.5, 45.5, 87.9 KB | (already compressed) | no budget set; largest is `og-home-1200x630.jpg` (120.8 KB) |
| `images/stock-hd/*.webp` (76 files: the slugs at 800, 1600, 2400 px; the five -pro 16:10 files at 800 and 1600 px) | 8.8 MB on disk | (already compressed) | per slot, see Photo slots |

First view at 390 px (lite): the test server does not compress, so the raw figure from the browser (v4.0.0 measurement: 1025 KB for index) includes the lazily loaded three.js (749 KB raw) and the fonts. Without the lazy libraries the first view is HTML + CSS + own JS + the poster, well inside the 300 KB budget.

## Photo slots (v4.4.0, part 2 photos)

Every HD photo is an `img` with `srcset` 800w, 1600w and 2400w. The 16:10 `-wide` files have 800w and 1600w only. `src` is the 1600 file. `width` and `height` are the 800 px size, so the aspect ratio is the file's. The `sizes` values are set in `tools/build.py` (`SZ_SVC_TILE`, `SZ_FULL`, `SZ_CARD`, and the literal values in the page bodies). The widths below were measured at 1440 px with `offsetWidth`, which ignores transforms.

| Slot | Page | File stem | `sizes` | Layout width at 1440 |
|---|---|---|---|---|
| Services card photos (5) | Home `.svc__img` (five across from 1024 px, three across from 768, two from 640, one column with 16:10 photos below 640) | marketing-pro, crm-pro, webdesign-pro, social-pro, photovideo-pro | `(min-width: 1024px) 20vw, (min-width: 768px) 34vw, (min-width: 640px) 50vw, 100vw` | 218 x 269 at 1440 (4:5, card 580 px tall); 350 x 219 at 390 (16:10) |
| Home scene, web | Home `.scene__media` (not changed in part 2) | webdesign-scene | `100vw` | 1425 x 900 (full) |
| Home scene, social | Home `.scene__media` (not changed in part 2) | social-scene | `100vw` | 1425 x 900 (full) |
| Marketing stack cards (2) | `marketing.html` `.stack__photo` | webdesign-pro, social-pro (were marketing-card-webdesign, marketing-card-social) | `(min-width: 1024px) 640px, 100vw` | 627 x 628 |
| Web hero frame | `web-design.html` `.frame` (eager) | webdesign-pro, 16:10 `-wide` files (was webdesign-hero) | `100vw` | 1425 x 900 (full); 552 x 345 (lite, flat, static, two columns) |
| Social hero | `social-media.html` hero visual (eager) | social-pro, 16:10 `-wide` files (was social-hero) | `100vw` | 1425 x 950 (full); 552 x 368 (lite, flat, static, two columns) |
| Social Q&A figure | `social-media.html` `.tilt-card__img` (kept on social-qa) | social-qa | `(min-width: 1024px) 472px, 100vw` | 472 x 314 |
| Contact postcard | `contact.html` | contact-postcard | `(min-width: 1024px) 400px, 100vw` | 400 x 267 |

Services slots: one dict in `tools/build.py`, `SVC_PHOTOS`, keyed by the page. Each entry gives `tall` (the 4:5 slug), `wide` (whether the 16:10 `-wide` files are used below 640 px) and `pos` (the object position). The 4:5 files are `{slug}-800.webp`, `{slug}-1600.webp` and `{slug}-2400.webp`. The 16:10 files are `{slug}-wide-800.webp` and `{slug}-wide-1600.webp`, sent through a `<picture>` source below 640 px.

marketing-pro is `wide: False`. Its 16:10 file shows an "INSURANCE" sheet (an umbrella logo) at the top right, and no object position can hide it at that ratio. So on phones the 4:5 file is shown in the 16:10 box at `50% 45%`. The 4:5 file has no sheet.

Services card object positions (`pos=` in `tools/build.py`): marketing 50% 45%, CRM 50% 30% (faces kept whole), Web Design 50% 40%, Social 50% 40%, Photo & Video 50% 40%. Marketing stack social card 60% 50%. Checked in before and after crops at 1440 and at 390 (light): each subject stays in frame at 4:5 and at 16:10.

The web and social heroes use `100vw` on every tier, so on lite, flat and static (552 px wide) a 2x screen downloads the 2400 file. This is kept: one image serves every tier, and the full tier needs 2400. The new heroes use the 16:10 files, which have no 2400 size, so their largest download is 1600 px.

Own gallery photos (`images/gallery/`) are unchanged: the Marketing fan, the Photo & Video collage and sheet, the reels and the Photo & Video page.

## Light and dark (v4.4.0 part 2)

Spec: `Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.4-light.md`.

- The page follows the device setting only (`prefers-color-scheme`). `color-scheme: light dark` and two `theme-color` meta tags are set. No toggle, no storage.
- Light tokens are one `@media (prefers-color-scheme: light)` block near the top of `tools/site.src.css`. The light islands (the Home CTA as a full gradient section, the roller when it carries a flood, the on-photo copy, which stays white) are in a second block before the reduced-motion rules. The `--b4-lightbox` tokens are not overridden, so the lightbox stays dark in both schemes.
- Dark is unchanged. Its values are the part-1 values; the light values only apply under the media query.
- Header: at the top of the page it is solid. Once scrolled, it is a glass header (16 px blur, 90 % off-white), with a 96 % solid fallback where `backdrop-filter` is not supported.
- 3D background (`js/three/universe.js`): one `THEMES` table. Dark is as before. Light uses the off-white clear colour (`#f7f8fc`), a shaded ribbon with an ink edge so its silhouette holds on white, no additive shells, no nebula sprites, a faint lilac halo (10 %), and soft ink dust only on the Home full-tier flight. `applyTheme()` runs at start and on each `prefers-color-scheme` change (a `matchMedia` listener, removed by `stop()`).

## v4.5.0 final review fixes (2026-12-24)

- 3D B: the universe starts only on pages with a `[data-universe-zone]` (`js/main.js`). Buldiy AI, Careers and the three legal pages have no zone, so they keep the static poster in the hero and no 3D B runs during the scroll. Marketing, Photo & Video, CRM, Contact and Home keep their zones.
- Phone and tablet heroes with a zone (up to 1023 px): the H1 starts below the B (`.hero--inner[data-universe-zone] .hero__copy`).
- Contact directory rows: 26 px at 1440 with a 64 px minimum height; they reveal from 24 px below (`js/motion/inner.js`).
- `#here-title`, `#app-title` and `#reach-title` use the h2 size.
- Legal contents: no list numbering (the headings already carry numbers); the links are 44 px tall on coarse pointers.
- `.hero__copy > .lead` spacing.
- Photo wall viewer: dark in light mode, like the other lightboxes.
- Affiliate stats: no wrap, and 32 px from 640 to 1023 px.
- Form link labels: "Open the application form", "Open the sign-up form", "Open the contact form".
- Legal pages: the developer comment about the merge-tag date is removed; the date text is unchanged.
- Small: contact hero minimum height 60svh; Buldiy AI and Careers H1 78 px from 1280 px; wall glow lower (12% 66%, both schemes); the affiliate essentials "Terms & Conditions" links to `affiliate-terms.html`; the 404 buttons are left-aligned and the B sits above them on phones; the careers FAQ has no grey band; "Prompt&#8209;Based" uses a non-breaking hyphen.
- Stylesheet: `css/site.css` is now 74.9 KB raw, 14.9 KB gzip.

Checks (2026-12-24, scratch harness; screenshots in the scratchpad `fix2/shots` folder): the universe canvas is absent on Buldiy AI, Careers and the legal page and present on Marketing (mid-scroll shots); the phone heroes clear the B; the contact rows measure 26 px and 64 px; the three ids measure 64 px at 1440; the affiliate stats measure 32 px at 768; the 404 poster overlaps no link at 390; the TOC has no numbering and 44 px links with a coarse pointer; the wall viewer is dark in light mode; the Buldiy AI and Careers H1s measure 78 px at 1440. Screenshots of Home, Web Design, Social Media, CRM and the open wall viewer at 1440 light were taken. Headless Chrome defaults to the flat tier, so the 3D checks were run with `?tier=full`.
- Widths (56 checks per scheme, 320 to 1440 on all 14 pages): 0 failures in light and in dark.
- Clip (all 14 pages, light and dark): 0 failures.
- Links (all 14 pages): 583 hrefs, 3 iframes, 0 failures.
- Contrast at 1440 on the 11 pages this round can change (Buldiy AI, Careers, Become an Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions, Contact, Marketing, Photo & Video, CRM, 404): 742 checks per scheme, 0 failures in light and in dark.

## v4.5.0 addition: 3D photo wall on `photo-video.html` (2026-12-24)

The 3D wall from gallery demo 1 (v1.1.0, `Customers/Buldiy Ltd/AGENT/gallery-demo/demo-1-3d.html`, read only) replaces the photo reel on `photo-video.html`, under the same heading "Professional Photos, Lasting Impressions". It shows all 26 photos in the demo's order. Dark mode keeps the demo's look; light mode uses the site's light tokens. The existing lead paragraph sits below the wall.

Files: `js/gallery/wall3d.js` (new: the wall); `js/main.js` (a `safe('wall')` hook that imports the wall only when it is within 300 px of the screen); `tools/wall/photos.json` (26 entries: order, alt text, 480 and 1600 px sizes, tiny preview); `tools/build.py` (`wall_card`, `wall_section`); `tools/site.src.css` (the `.bg3d` block; the old `.reel` rules were removed; the strip rules stay for the home page). Photos 16 to 26 are credited in `CREDITS.md`.

Behaviour:
- Each card links to the 1600 px file; the wall shows the 480 px file. The tiny previews are in the HTML, so the wall is never blank while the photos load.
- No scroll lock. The wheel and touch move the page past the wall; the viewer does not lock the page.
- The site's Pause motion switch stops the spin (its state is read on load); the wall's own pause button works too.
- Lite tier: at most 30 frames a second and no mouse tilt. Flat tier, reduced motion and no JS: a plain grid of the 26 photos (no 3D code is loaded).
- Stage height: the viewport minus the heading area and the sticky header (`--b4-header`).
- Loading: the wall script and the photos load only when the wall is within 300 px of the screen. At 1440 by 900 and 768 by 1024 the wall is on screen at load, so it loads at once. At 390 by 844 its top edge is 17 px below the fold and it loads at once too. At 390 by 500 nothing from the wall loads until it is near.
- Differences from the demo: the demo waits up to 6 s before it shows the wall; here the previews show at once and the photos sharpen in. The lead paragraph sits below the wall (it is six lines at 56 characters and would push the wall down). The plain grid uses a 150 px minimum column instead of the demo's 140 px wrap. The viewer (`dialog`) is the demo's, with the document scroll lock removed.
- The wall cards are not lightbox links, so the site lightbox does not open on them.

Results (2026-12-24, scratch harness `wall.mjs` and `suite41.mjs` reels and interact (scratchpad, not in the repo), both schemes):
- Core, 390, 768 and 1440 in light and dark: 26 cards, 26 previews on first paint, 26 photos decoded, 26 cards visible, no horizontal overflow, the wheel over the wall moves the page in every run, click and Enter open the viewer, arrow keys move to the next photo, Escape and the close button close it, the site Pause motion and the wall's own button stop the spin and Play resumes it, no console or network errors.
- Load rule: 390 by 500 on load: 0 wall requests and no wall script. 1440 by 500 is 299 px from the wall, inside the 300 px margin, so it loads.
- Reduced motion (390, both schemes) and the flat tier (1440): plain grid, all 26 photos loaded after scrolling the wall, no 3D script.
- No JS (390, both schemes): all 26 photos load as plain images, no wall script.
- Suite reels: 26 of 26 on desktop and 26 of 26 on the 390 lite run, both schemes. Interactions: the viewer opens with a click, moves on and closes with Escape, both schemes.
- Frame rate at 4x CPU slowdown (1440 by 900, light; the slowdown is checked: a fixed loop takes about 45 ms at 1x and 400 ms at 4x): full tier 60 wall renders a second and 60 page frames a second, script 160 ms a second; the same page with the wall paused by its button: script 135 ms a second, so the spinning wall adds about 25 ms a second. Lite tier: 30 renders a second (the cap), 60 page frames a second. The demo alone: 58 renders a second, script 39 ms a second, but the demo page has no site motion or background 3D, so the demo figure is not like for like. Headless Chrome does not throttle raster, so the frame rate is a weak test here; the script figure is the better guide.
- Links check: 14 pages, 582 hrefs, 3 iframes, 0 failures.

## Testing (v4.5.0 final, 2026-12-24, light and dark; scratch harness, not in the repo)

Sequential run, one browser at a time, 14 pages. Results per scheme: suite (widths at 320, 390, 768, 1440 on 56 page-width checks; tiers; interactions; keys; reels; clip: 3248 headings in 224 loads at 1024 to 1920 px on all four tiers; scroll: 42 combinations; links: 586 hrefs and 3 iframes, all allowed; fps) 0 failures in light and in dark. Contrast at 1440, 768 and 390 (static tier) and at 1440 on the full tier: 1014 checks per run, 0 failures, both schemes. Network: no HTTP errors; the only flag is the empty `img.lightbox__img` inside the closed lightbox dialog (no `src` until a photo opens), not a request.

Fixed in this run: the affiliate form fallback anchor (`#form-77sdYDJStW`); the form frame heights (per breakpoint, see the v4.5.0 section); the clip failure at 1920 px (scene titles capped at 72 px from 1280 px; the lite, flat and static tiers no longer carry the motion offset on the scene words).

Scroll: `careers.html` at 390 px sticks at y 4500 when a wheel tick lands on the form frame. In the same test (`test/wheel.mjs`, one real wheel tick over the frame), 5 of 9 ticks in the earlier runs did not move the page; the cause is not proven. In the final runs 8 of 8 ticks (full and lite, after a 0.3 s to 3.5 s settle) moved it, and the suite's scroll check passed 42 of 42 combinations in both schemes. Cross-origin test pages showed the mechanism: a short frame passes the wheel to the page; a frame whose content is taller than the frame keeps it (inner scroll). The GHL forms cannot be loaded from the build sandbox (no DNS), so the frame height is an estimate per breakpoint; measure the live form at 390, 768 and 1440 and set the heights in `tools/site.src.css`. `crm.html` at 390 px (full, y 6300) stuck once in the light run and passed 4 of 4 re-runs and the full scroll suite in both schemes: a timing flake under load.

Not verified here: that the Submit button is inside each form frame (the forms do not load in the sandbox).

**Page weights (2026-12-24, before the photo wall; the wall adds about 6.5 KB raw and 1.4 KB gzip to the stylesheet).** `css/site.css` 67.3 KB raw, 13.4 KB gzip (budget 56 KB). HTML, raw and gzip: Buldiy AI 13.1 / 4.1 KB, Careers 15.3 / 4.6 KB, Become an Affiliate 15.9 / 4.5 KB, Affiliate Legal Terms 15.4 / 4.8 KB, Privacy Policy 13.9 / 4.5 KB, Terms & Conditions 16.9 / 5.4 KB, Contact 13.9 / 3.8 KB. First-load scripts on an inner page (non-static tier): 161 KB raw, 64 KB gzip (main, tier, UI, effects, motion setup, inner motion, GSAP and ScrollTrigger). The 3D universe (three.js, about 772 KB raw, 198 KB gzip) loads on idle on the full and lite tiers, on the pages that are not Web or Social. First-load images (eager only, 1x): about 51 to 60 KB on the four pages with a photo or poster hero (Buldiy AI, Careers, Become an Affiliate, Contact), 7 KB on the legal pages.

## Testing (v4.4.0 part 2, light and dark; headless Chrome with SwiftShader WebGL; scratch harness, not in the repo)

Run on the part-2 build (2026-12-18), once with the emulated scheme dark and once with light. Every number is from the console output of the run.

- Suite (`suite41.mjs`, scheme set by `SCHEME`): widths (32 loads, 320 to 1440, all eight pages) 0 failures in both schemes; tiers 10 checks, 0 failures; interactions 19 checks, 0 failures; keyboard 4 checks, 0 failures; reels 3 of 3 (0 failures).
- Scroll (one wheel tick at a time, 300 px, from the top to the bottom; 24 combinations): 24 of 24 reached the bottom in both schemes, 0 pins, 0 inline fixed or sticky. The rule for a stuck tick is now "the page has not moved after 1.6 s". The first run used 400 ms and reported 3 stuck ticks in dark and 4 in light (all reached the bottom). The part-1 build showed the same stuck ticks under the same probe, and every one of them moved after a longer wait: under SwiftShader a tick can take longer than 400 ms. The strict-400 ms script is kept as `suite41-strict400.mjs` in the scratch folder.
- Network (`net-check.mjs pages`, 16 entries, all eight pages at 1440 full and 390 lite): 0 HTTP errors, 0 failed requests, 0 broken images in both schemes. The lightbox `img` has no `src` by design. 13 lazy images were not requested during the pass.
- Contrast, static tier (text against its real background, every visible text node on all eight pages, 680 checks per run): at 320, 390, 768, 1024 and 1440 in both schemes, 0 failures (AA: 4.5:1 normal text, 3:1 large text). Lowest light values: body, button and link text 4.81:1, secondary text 5.15:1. Lowest dark values: body, button and link 4.81:1, secondary 9.39:1.
- Contrast, full tier (scroll positions 0 to 11700 px in steps of 900; 8274 checks per run; 390 and 1440, both schemes): 0 failures. Text that sits on a photo (the hero copy and the Home photo scenes) is not in this count, because the page colour is not the background there. It is measured on the pixels instead (copy made transparent, the 99th percentile and the brightest pixel under the copy box): web hero headline 6.8:1 (worst pixel) and paragraph 8.2:1; social hero headline 4.7:1 and paragraph 12.7:1; Home web scene title 8.7:1 and text 18.9:1; Home photo scene title 8.9:1 and text 16.3:1. The 3D canvas behind the hero copy is not part of these measurements.
- Live switch (`live-switch.mjs`): Home (full tier) loaded in dark, scrolled 600 px, the emulated scheme changed to light and back, no reload (the same document, a marker in the window survives). Light: root background `rgb(247, 248, 252)`, body text `rgb(11, 13, 46)`, header `rgba(247, 248, 252, 0.9)`, `window.b4.theme` = `light`, `window.b4.clear` = `#f7f8fc`. Back to dark: `rgb(5, 6, 26)`, `rgb(244, 245, 255)`, `rgba(5, 6, 26, 0.86)`, `dark`, `#05061a`. Canvas corner pixels match the clear colour (dark (5, 6, 26), light (247, 248, 252)).
- Dark identity (static tier, 1440, the same capture script on the part-1 build and on this build): photo-video 0 differing pixels. crm 0 differing pixels against the second part-1 capture (the first part-1 capture of crm was itself noisy, 1,621 pixels, and was not reproduced). contact 82 pixels differ, maximum 22 of 255 levels, at the postcard shadow edge and the GDPR badge. Both builds have identical computed styles and positions there, the CSS change in dark is the root `color-scheme` declaration and one unused token, and neither removing the colour-scheme meta nor resetting the root colour scheme changed the 82 pixels. The cause is not isolated. The marketing, web and social pages differ in their photo boxes only (part 2 photos; the web hero scrim is also changed in dark). The index page differs in its services photo band, and its static full-page capture is noisy (two captures of the same build differ by about 5,300 pixels), so it is not a clean identity test.
- Screenshots (`shots-v4`, scratch): light: `index-1440-light.png`, `services-grid-1440-light.png`, `crm-1440-light.png`, `index-390-light.png`, `services-390-light.png`, `header-glass-1440-light.png`, `contact-sheet-1440-light.png` and `contact-sheet-390-light.png` (all eight pages); dark: `services-grid-1440-dark.png` (new photos).

Fix round (after the code-checker report, same version):

- Clipped Home scene title (the static tier also ran past the right edge at 1440): full-tier scene title at 100 % stretch (was the 110 % mega width), overflow-wrap guard on the scene title.
- Clipped Marketing stack heading ("Web Design & Development"): the stack grid uses minmax(0, 55fr) minmax(0, 45fr) from 1024 px, the copy column has min-width 0, the heading has the overflow-wrap guard, and its size is capped (60 px from 1280 px, 46 px from 1024 to 1279 px) so that "Development" fits on one line.
- Kinetic inner titles (CRM, Photo and Video): one word per line was 7 to 47 px wider than the 552 px column from 1340 px up. The inner page title is capped at 86 px from 1280 px.
- Removed: the leftover scroll-snap-align on the strip end, five empty CSS rules.
- universe.js degrade(): the first degrade step now follows the current theme's shell setting (THEMES[currentTheme].shells) instead of forcing the shells on.
- CREDITS.md line 3 updated.
- Suite: new clip mode (every visible h1 to h3 scrolled into view; visible text and box inside the viewport and inside any clipping ancestor; scrollWidth not above clientWidth; widths 1024, 1280, 1440, 1920; tiers full, lite, flat, static). Run both schemes: 128 loads, 1,696 headings, 0 failures each.

Fix round results (same build, both schemes, run in the order below):

- Suite widths (32 loads, 320 to 1440, all eight pages): 0 failures in dark and in light.
- Scroll (24 combinations): 24 of 24 in both schemes; no stuck tick (the 1.6 s rule).
- Clip (heading check, 128 loads, 1,696 headings, widths 1024, 1280, 1440, 1920, tiers full, lite, flat, static): 0 failures in dark and in light.
- Network (16 entries): 0 HTTP errors, 0 failed requests, 0 broken images in both schemes; 12 lazy images not requested.
- Contrast, static tier (591 checks per run at 320, 390, 768, 1024 and 1440): 0 failures in both schemes. Light lowest: body, button and link 4.81:1, secondary 5.15:1. Dark lowest: 4.81:1 and 9.39:1.
- Contrast, full tier (8,274 checks per run at 390 and 1440, scroll 0 to 11,700 px): 0 failures in both schemes.
- The contrast checker now skips visually hidden copies and on-photo copy (measured on the pixels, see above), which is why the static count is 591 and not 680 as in the first part 2 run.
- Screenshots (shots-v4): `fix-scene-title-1440-light.png` (after; the Home web scene title in two lines), `fix-scene-title-1440-full-dark.png`, `fix-marketing-card-1440-light.png` (after), `before-marketing-card-1440-light.png` (before, at 1440: "Development" runs to the padding edge of the copy column; the clip the checker found was at the narrower widths, not captured), `static-index-title-crop2.png` (before, scene title clipped), `static-index-dark-title.png` (after, dark).

Found and fixed in part 2 (after the first light screenshots):

- Web hero (both schemes): the new web photo has a light wall at the top left, and the headline sat on it (white on light grey, 1.7 to 2.5:1). The frame scrim now has a navy top layer (`html.js[data-tier="full"] .hero--web .frame__scrim`). Measured after the fix: 4.4:1 (dark) and 4.8:1 (light) at the 95th percentile under the headline.
- Social hero (light): the H1 stayed navy on the dark photo, because it inherits its colour from the body and the light override only changed the custom property. The light on-photo block now sets `color: var(--b4-text)` as well.
- AI status line (light): the light override used the `background` shorthand, which reset `background-clip`, so the shimmer painted a solid bar and hid the text. It now sets `background-image` only.
- Checker artefacts fixed in the contrast script: gradient-clipped text is measured by its painted stops, hidden text is skipped, and on-photo copy is measured on the pixels.

Open from the testing (not fixed here):

- Fixed in the fix round (see the list above): the clipped Home scene title and Marketing heading. Not changed: the static-tier scene lead text reveals word by word, so a mid-reveal frame can show words at uneven heights (seen in one capture, not a clip).
- Not checked: the focus ring in light (token `#0b0d2e`, about 17:1 on the page background, but not seen in a capture), the custom cursor (no fine pointer is emulated), a real-device check.

## Testing (v4.4.0, headless Chrome with SwiftShader WebGL; scratch harness, not in the repo)

Run on the final v4.4.0 build (2026-12-18). Every result below is from the console output of the run, after the last change.

- Scroll (new in v4.4.0): every page (8) in three combinations: 1440 x 900 full, 390 x 844 lite and 390 x 844 forced to full. Each run wheels 300 px at a time (real mouse-wheel events, 400 ms apart) from the top to the bottom. Result: 24 of 24 reached the bottom, `scrollY` rose at every step (fewest steps: 2, the 404 page at 1440), 0 `.pin-spacer` elements, and 0 inline `position: fixed` or `sticky` styles.
- Widths 320, 390, 768 and 1440 on all eight pages (32 loads): 0 failures. The home poster at 768 px was cut at the right edge in the first run of this round (the B sat at 81% of the width); the 768 to 1023 px rule is now centred and fits (right edge 599 px at 768, 996 px at 1024, 1202 px at 1280, lite).
- Tiers: 10 checks, 0 failures.
- Interactions: 18 checks, 0 failures. The intro is now checked on a real first visit (session storage cleared), with Skip pressed while the intro is still on: the intro is shown, the root element is displayed during it, and after Skip the page is rendered at full height. Module tabs on the full tier are visible (flex), the first panel shows and the others are hidden; clicking the second tab switches the panel.
- Keyboard: 4 checks, 0 failures (tab order with the intro, arrow keys on the module tabs, End key, tabs visible on full).
- Reels: home strip 8 of 8 loaded, photo reel 15 of 15, photo sheet at 390 15 of 15.
- Network, all eight pages at 1440 (full) and 390 (lite), scrolled through: 0 HTTP errors, 0 failed requests, 0 broken images. The lightbox `img` has no `src` by design (4 entries). 12 lazy images were not requested during the scroll pass.
- Services card fit (v4.4.0 five-up): 1024 x 768, 1280 x 720 and 1440 x 900 on full, lite and static: 45 of 45 cards fit (no card or body overflow, the Explore link inside its card).
- Screenshots (`shots-v4` in the scratch folder): `services-grid-1440.png` (five cards in one row, 1440 wide), `services-grid-1280.png` (1280 wide), `services-390.png` (one column, 16:10 photos). Each is the whole services block.
- No JavaScript and static tier, all eight pages at 1440: no visible element below full opacity or hidden, except decorative items by design (three stacked-card dimmers on Marketing at opacity 0, and the 404 poster at 0.35).
- First visit (a new tab): the intro is on screen for about 1.4 s (measured 1,384 ms, inside the 1.5 s limit), then the page is there at full height.
- Found and fixed in this round:
  - First visit showed a blank page. The base rule `.intro { display: none }` matched the root element, which also carries class `intro` on a first visit, so the root was hidden during the intro and after it. `intro.js` also queried `.intro` and got the root, so the hide at the end went onto the root. Both now target `body .intro`. The same base rule is in the committed v4.3.0 stylesheet (fe1ed4d), so it has been there since the intro was added; the test runs before this fix reused session storage, which is why they did not show it.
  - CRM module tabs: the tab row was 1 px taller than its box (the bottom border and the indicator bar), so it became a scroll container that took the wheel at the CRM page's tab row, and one wheel step stopped there. The border is now an inset shadow and the indicator sits inside the row.
  - Full tier: the scene and frame photo scrims started at opacity 0 for timelines that were removed; they now start at 1.

## Testing (v4.3.0 results, superseded where v4.4.0 says so)

Run on the v4.3.0 build (after the fix round: social hero grid, services card fit, focus and tabindex, CRM copy):

- Widths 320, 390, 768 and 1440 on all eight pages (32 loads): 0 failures (no overflow, no unclipped element past the edge, no broken images, no console errors).
- Tiers: 10 checks, 0 failures.
- Interactions, keyboard and reels: 0 failures. Reels loaded: home strip 8 of 8, photo reel 15 of 15, photo sheet at 390 15 of 15.
- Network, all eight pages at 1440 (full) and 390 (lite), scrolled through: 0 HTTP errors (no 4xx or 5xx, so no 404), 0 failed requests, 0 broken images. The lightbox element has no `src` by design; it is filled when a photo opens. A few lazy images below the fold were not requested by the (fast) scroll of this check; none is broken.
- Services cards (fix round): all five cards at 1024 x 768, 1280 x 720 and 1440 x 900, on full (pinned), lite (pinned) and static (snap row): the body, the "Explore" link and the card contents all sit inside the card; the link is 24 px above the card bottom in every case. Measured with the browser cache off.
- Social hero (fix round): at 1440 on lite, on static and with JavaScript disabled, the photo sits to the right of the headline (552 x 368 px at 1440).
- Lazy images: a slow full scroll of index at 1440 requested 19 image files. The one not yet requested is the social panel at the far end of the services track; Chrome requests it when the track reaches it. Fast scrolling can leave a few more unrequested; that is timing, not an error.
- Image bytes, index at 1440, cache off, first load with no scroll (measured on the first build of v4.3.0; the fix round changed no image source): 473 KB of images at DPR 1 (4 image requests; 1632 KB in total) and 853 KB at DPR 2 (5 requests; 2012 KB in total). The services photos load in the first view only when the track is inside the lazy-load window, so an earlier DPR 2 run measured 1249 KB. After a full scroll: 1648 KB of images at DPR 1 and 2586 KB at DPR 2 (20 image requests each).
- Services photos: mid-scroll captures at 1280 and 1440 (full tier) and the five card crops at 1440 show each subject in frame. Marketing cards at 1440 checked.
- Web hero: the photo is visible beside the headline at 1024, 1280 and 1440 (static) and stacked below the headline at 768. Measured frame sizes: 390 px 350 x 219, 768 px 673 x 421, 1000 px 905 x 566 (stacked). Social Q&A column at 1440: the heading sits across the full column.

Earlier checks (v4.2.0 build; still valid unless the list above says otherwise):

- Services (checked by script): full at 1440 pins (900 px tall), the track moves with the scroll, cards turn in 3D away from the centre (rotateY up to 24 deg, depth -180 px), the streak variable follows scroll speed; flat at 1280 pins with no 3D; static at 1280, 1440 and 2560 is a scroll-snap row, focusing the fourth card scrolls it into view; the CRM chips sit above the card's own title with a 48 px gap (no overlap); the photo is 66 % of each card height; at 390 (lite) the cards stack full width inside the gutter.
- Gutter audit (every visible text element on the eight pages must sit at or inside the gutter; horizontal scrollers and animated or rotated elements are excluded): lite at 768, 800 and 900; full at 1024 and 1280; flat at 1024 and 1280; static at 1024 and 1280. 0 failures. The lite 768 and full 1024 re-runs on the final build are also clean. The CRM module tab row is a horizontal scroller that bleeds to the viewport edge and is excluded from the audit by design.
- Frame rate (SwiftShader CPU, a floor only): about 7 fps for full at rest, 1440 x 900 (in-page readout `?debug=fps`); the services track was not measured separately.
- Not run here: a Tab-order sweep with real focus, a screen reader pass, the forced-colours check, the View Transitions iris, a Lighthouse run, the contrast picker check, a 1920 px poster alignment check, a real-GPU frame rate, and a full no-JS visual pass of the services row.
- Not run in v4.3.0: a Tab-order sweep with real focus, a screen reader pass, a real-device check of the phone heroes, and a Lighthouse run.

## Unused files (after the v4.4.0 part 2 build)

Not referenced by any built page, script or stylesheet. Kept on disk; deleting needs the owner's OK. Counts: 58 + 21 + 6 = 85 files.

- `images/photos/`: all 58 files (29 photos, each at `-800.webp` and `-1600.webp`): abstract-tech-1, abstract-tech-2, abstract-tech-3, agency-1, agency-2, agency-3, agency-4, camera-studio-1, camera-studio-2, camera-studio-3, creative-team-2, creative-team-4, crm, cyprus-1, cyprus-3, design-work-1, design-work-2, design-work-3, design-work-4, hero, marketing, phone-social-1, phone-social-2, phone-social-3, phone-social-4, photo-video, social-media, web-design, workspace-1. The committed v4.2.0 build referenced 18 of them (the services track, the OG tags, the Q&A and contact photos).
- `images/stock-hd/`, replaced in v4.4.0 part 2 (21 files, not on any page): `marketing-panel`, `photovideo-panel`, `social-panel`, `crm-panel-2`, `webdesign-panel-2` (each at `-800`, `-1600`, `-2400.webp`, 15 files) and `marketing-card-webdesign`, `marketing-card-social` (each at the three sizes, 6 files).
- `images/stock-hd/`, the v4.2 stock files (6 files, not on any page): `crm-panel-800.webp`, `crm-panel-1600.webp`, `crm-panel-2400.webp`, `webdesign-panel-800.webp`, `webdesign-panel-1600.webp`, `webdesign-panel-2400.webp`.
- Kept, not on a page: `webdesign-hero-*` and `social-hero-*` (the 800, 1600 and 2400 files). Their `-1600.webp` files are the sources of the Web Design and Social Media share images (`og/webdesign-hero-1200x630.jpg`, `og/social-hero-1200x630.jpg`), so they stay. `og-home-*` and `og-crm-*` are the sources of the Home and CRM share images in the same way.
- `images/gallery/`: every file is still referenced by a page or a reel.

## Open items

- Services photos (part 2): the five cards use the -pro photos, and the Web Design and Social hero frames and the Marketing stack cards use the same two -pro photos. The Home scenes (`webdesign-scene`, `social-scene`) are still the v4.3 photos; the brief did not name them. The Social Q&A card keeps `social-qa` so the same photo is not on the Social page twice. Owner decision: marketing-pro is shown as 4:5 on phones, because its 16:10 file shows an "INSURANCE" sheet. A different 16:10 crop of that photo would fix it.
- Share images: the five Open Graph and Twitter images are 1200 x 630 JPG files in `images/stock-hd/og/`. The JPG is a centre crop of the 1600 px WebP, made by `tools/make_og.py`. The Marketing and Photo & Video pages keep their own gallery photos for sharing.
- CREDITS.md is updated to v4.4.0 part 2 (the five -pro photos; the "Used on" column matches the built HTML; replaced slots are marked as not used). Check it before the site goes live.
- Unused photo files: the list is under Unused files (85 files). Deleting them needs the owner's OK.
- Web and Social heroes on lite, flat and static: the `sizes` value is `100vw` (one image for every tier), so a 2x screen downloads the largest file there even though the frame is 552 px wide. Accepted, see Photo slots.
- Poster on a 2x screen: the first load of index at DPR 2 requested `b-poster-1200.webp` twice (about 102 KB each, two request IDs). Not investigated in v4.3.0; the poster code is in `js/fx/intro.js` and `tools/build.py` (`poster()`).
- Heading clipping (fixed in the v4.4.0 fix round): the Home scene titles, the Marketing stack headings and the kinetic inner titles no longer run past their box or the viewport. The clip check covers every h1 to h3 on every page at 1024, 1280, 1440 and 1920, on all four tiers, in both schemes (see Testing). Two side effects to review: the Marketing stack headings are capped at 60 px (46 px from 1024 to 1279 px), and the inner page titles at 86 px from 1280 px up.
- Index size: `index.html` is 65.3 KB, over the 55 KB budget by about 10.3 KB. Options: move the Home CRM spec groups or the AI tiles into a lazy fragment, or accept the size.
- CSS size: `css/site.css` is 61,483 bytes (60.1 KB), 4.1 KB over the 56 KB budget (12.3 KB gzip). Part 2 added 4.0 KB raw and 0.9 KB gzip (the light blocks, the web hero scrim, the title caps). Options: trim the light overrides (the dark rules are not touched), or accept.
- three.js is 191 KB gzip (budget about 175 KB). Options: a smaller build of three, or accept.
- Bloom: the bloom pass is off (`BLOOM_ON = false` in `js/three/universe.js`). The composer path washed the whole frame to a periwinkle in the tests. Re-enable only after the wash is fixed and checked on the services frames.
- Web and Social Media heroes: from 768 px they stack (headline, then the real photo). From 1024 px on lite, flat and static both heroes are two columns (copy, then the photo); full keeps the photo behind the copy. The heroes have no 3D (their pages do not start the universe).
- Home H1 size: the spec's size (up to 109 px) does not fit left of the B at 1440. The shipped size is 8.2 % of the viewport height (about 74 px at 900 px tall), width 88 %, and the B sits further right (see the spec deviations in the v4 changelog).
- Photos: the Home reel uses 8 own photos; the other 7 (gallery-01, 06, 09, 11, 13, 14, 15) show other businesses' names or logos and stay on the Photo & Video page until the client confirms.
- Stock photos are mood images only. The Photo & Video scene uses Buldiy's own photo (`gallery-05`) at the user's request.
- Not done (from the v4.1 fix round): pause-restore by section index (it restores by scroll fraction); footer contact text nowrap (it would overflow at 1024 px).
- Still open from v3: "Includes €10 / €20 / €30 credit" wording when USD is selected; the CRM board and mock demo names and prices are the live demo data (kept, as the user accepted in v3).
- Built in v4.5.0 (see that section): Buldiy AI, Careers, Become An Affiliate, Affiliate Legal Terms, Privacy Policy and Terms & Conditions. Still links to the live site: the app-store links, the plan checkouts, the affiliate login and the form fallback links. The Careers, Affiliate and Contact forms are GHL embeds (iframes).

## v5.0.0 "Ribbon on white" (2026-12-24)

- One theme: white. No dark mode, no `prefers-color-scheme` rules, one theme-colour (#ffffff).
- No pause button anywhere (header, photo wave). The stored `b4-motion` value is no longer read or written.
- No tiers, no `data-tier`, no WebGL, no GSAP, no 3D B, no cylinder wall. Motion is CSS, the Web Animations API and IntersectionObserver (`js/motion.js`, `js/wall.js`, `js/ui/board.js`).
- Slow connections, save-data, low memory and browsers without WebGL get the same animations. Reduced motion and `?motion=on` / `calm`: calm shows every page complete with fades only and no loops (head script in `tools/build.py`).
- Home: hero with the logo B and a photo (gallery-02), marquee, "Reach More, Stress Less" story with the ribbon, phone feed (three photos in the phone), viewfinder (gallery-03), self-running deal board, slogans, six feature groups, Buldiy AI window with five chips, CTA panel.
- Photo & Video: short hero, then the photo wave: two rows of the 26 photos from `tools/wall/photos.json`, copied once, drift at 30 px a second, hover slows, drag and swipe, focus centres, pause off screen and while the viewer is open. The lightbox lists the 26 originals only.
- Fonts: Gabarito and Manrope (see CREDITS.md). Anybody is no longer loaded.
- Unlinked, not deleted (deletion needs the user's OK): `js/tier.js`, `js/three/*`, `js/fx/*`, `js/gallery/wall3d.js`, `js/motion/home.js`, `js/motion/inner.js`, `js/motion/setup.js`, `js/ui/motion-toggle.js`, `vendor/gsap/`, `vendor/three/`. The pages do not load them.
- Not done in this pass (spec section 9 per-page visuals and the cut list): Marketing fan and rows, Web Design browser frame, Social phone on the hero, AI and Careers hero photos (`*-wide`), removal of the dark `contact-postcard` photo, Affiliate stat pops, 404 lilac title, CRM tab slide-in, parallax on pictures, grow-from-thumbnail in the viewer, floating hearts. The Web Design and Social two-column heroes were removed with the v4 rules, so those heroes stack.
- Open: spec section 12 question 2 (photos 16 to 26: names). Photo 17 (CROISSANTERIE) is visible in the first screen of the photo wave.

Tests (2026-12-24, headless Chrome, scratch harness): 14 pages no horizontal overflow at 390 and 1440 (768 on home and photo); no console errors or exceptions on the pages checked; links 564 hrefs, 3 iframes, 0 failures; contrast AA at 390, 768 and 1440 on 7 pages with reveals forced on (545 checks each, 0 failures apart from hidden inactive slogan lines, which are opacity 0 by design); animations run with no WebGL on 3G with save-data; reduced motion gives the calm page; no JS shows all content; viewer opens on the clicked photo and closes; the slogan cycle advances; dark OS setting keeps the page white.

## v5.0.0 round 2: theme and inner-page motion (2026-12-24)

- Theme: the original site's look, white version (spec section 13). Inter everywhere, Playfair Display on the CTA line, both self-hosted in `fonts/` (see CREDITS.md). White page with a faint grid, soft glows and 14 drifting dots (CSS only, static under reduced motion). Floating white header pill, moving gradient buttons, gradient H1, white cards with pale icon tiles, full-width gradient CTA band, gradient footer line.
- Hero: Home stacks below 1024 px (spec 6.1); the desktop hero size is capped so the nowrap lines fit the column with Inter.
- Inner pages (spec 9): Marketing fan on load and bob, services as alternating rows (webdesign-pro, phone feed, gallery-12), gallery photos reveal one by one; Web Design browser frame (three dots, no URL) and icon tiles pop then bob; Social hero shows the phone feed; CRM board on a sky panel and tab panels slide in 40 px; Buldiy AI typing window replaces the dark photo and the static prompt; Careers and Buldiy AI hero photos reveal and breathe, role cards lift; Affiliate stat cards pop; 404 B on every size; CTA panel blobs drift inside.
- Headings: plain H1 and H2 get the word reveal (spec 9); the five character-split H1s use the same word reveal.
- Reveals observe each element directly (an element clipped by its own clip-path still reports as intersecting); a timed fallback shows anything in the first view after 1.8 s.
- Fixes: Social Q&A heading uses the full column; the Home hero no longer clips at 768 to 1100.

## Changelog

- v4.5.0, 2026-12-18: six new pages (Buldiy AI, Careers, Become an Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions) from the live text; GHL forms embedded for Careers, Affiliate sign-up and Contact, with fallback links; photo slots for careers-hero, careers-culture, ai-hero, ai-detail; legal text in `tools/legal/`; relinks to local pages; marketing gallery; polish (calmer tilt, glow, stickers, marquee, gradient rules); scene titles capped at 72 px from 1280 px after a clip failure at 1920 px (the second word's slide pushed it past the column on the non-full tiers, now turned off there); sitemap has 13 URLs; `links` test mode added; all suite modes cover the 14 pages in both schemes.
- v4.4.0 fix round, 2026-12-18: clipped Home scene title and Marketing stack heading fixed; kinetic inner titles capped at 86 px from 1280 px; leftover scroll snap and five empty rules removed; `degrade()` in `js/three/universe.js` follows the theme's shell setting; clip check added to the suite; CREDITS line 3 updated. Details under Testing (part 2, fix round).
- v4.4.0 part 2, 2026-12-18: light and dark (`prefers-color-scheme`, live switch, no toggle); the five -pro photos wired (Home services, the Marketing stack cards, the Web Design and Social heroes); a glass header when scrolled in light; the lightbox stays dark. Dark output is unchanged (see Testing).
  - `SVC_PHOTOS` now points at the -pro slugs with 16:10 files (except marketing-pro, see Photo slots). The stock panels and two Marketing card files are no longer on a page (Unused files).
  - Fixes after the first light screenshots: web hero scrim (top navy layer), the social H1 colour on the photo, the AI status shimmer (background-clip kept).
  - Stylesheet: light tokens and light islands added (+3.9 KB raw), `--b4-cyan-text` added as the readable cyan for text (dark `#3ad1ff`, the same as `--b4-cyan`; light `#006f94`), so the Social Media link stays legible on white.
  - Head: `color-scheme` and `theme-color` for both schemes.
  - `js/three/universe.js`: one `THEMES` table, shader uniforms for the light ink edge, `applyTheme()` with a `matchMedia` listener.
- v4.4.0, 2026-12-18: nothing pinned, nothing snapped, no smooth-scroll library; services in one row; CRM tabs on every tier; first-visit fix; the intro at most 1.5 s.
  - Removed: every ScrollTrigger pin (services track, the three Home scenes, the Home reel strip, the roller, the CRM theatre, the Web and Social heroes, the photo reel); every scroll-snap (services, the strip and reel tracks, the roller); the sticky marketing stack and the sticky FAQ heading; the CRM theatre (the module tabs are used on every tier); the Lenis smooth-scroll library (`vendor/lenis/`, its licence and its row in `vendor/VERSIONS.txt`, `vendor/README.md` and CREDITS).
  - Kept: the sticky site header (a header, not a scroll lock); the horizontal photo reel and the strip, as native scrollers.
  - The camera in the 3D B still follows the page, but it is not held by any scroll position, and the page scrolls past the hero at normal speed.
  - Services: five cards in one row from 1024 px (three across from 768, two from 640, one column below). Each card: photo (4:5, or 16:10 below 640 px), title, live text, link. The services track code and its streak effect are gone.
  - Services photo slots in one dictionary (`SVC_PHOTOS` in `tools/build.py`), ready for `{slug}-800/1600/2400` (4:5) and `{slug}-wide-800/1600` (16:10).
  - Reveals: each reveal runs once, on enter, from a small move (no opacity start longer than 0.4 s). Text is visible without any reveal; if GSAP fails, the page shows everything (`motion-on` is removed).
  - Intro: at most 1.5 s, skippable (button or Esc), and the content underneath is not held back.
  - CRM roller: the five steps stack as normal sections and each turns its colour when it enters.
  - Fixed: first-visit blank page (the `.intro` rule and the `.intro` query matched the root element); the CRM tab row's 1 px overflow; the Home poster cut at the right edge at 768 to 1023 px; full-tier scrims that started at opacity 0.
  - Test suite: the scroll test (every page, 300 px wheel steps, 1440 full, 390 lite and 390 full); the CRM and intro checks follow the new behaviour.
- v4.3.0, 2026-12-18: HD stock photos wired in; share images as JPG. The copy is the live copy; no new facts.
  - Services track (Home): the five cards use the HD panels (`marketing-panel`, `crm-panel-2`, `webdesign-panel-2`, `social-panel`, `photovideo-panel`). `gallery-02` and `gallery-03` are off the track; they stay on their own pages. The "Explore <service>" link labels are unchanged.
  - Other stock slots, each with `srcset` 800 / 1600 / 2400 and a `sizes` value: Home scenes (`webdesign-scene`, `social-scene`), Marketing cards (`marketing-card-webdesign`, `marketing-card-social`), Web hero frame (`webdesign-hero`), Social hero (`social-hero`), Social Q&A (`social-qa`), Contact postcard (`contact-postcard`). Table under Photo slots.
  - Share images: Open Graph and Twitter for Home, CRM, Web Design, Social Media and Contact are 1200 x 630 JPG files in `images/stock-hd/og/` (`og-home`, `og-crm`, `webdesign-hero`, `social-hero`, `contact-postcard`). JPG because share cards prefer JPG or PNG; the 1600 WebP is the source, exported by `tools/make_og.py`. Absolute URLs on the live address.
  - Layout fixes found while wiring the photos: the Web hero photo had zero width beside the shell from 768 to 1023 px on lite, flat and static, so it now stacks from 768 px (the phones were already stacked); from 1024 px on those tiers it is two columns, and the title is capped there. The Social hero stacks the same way from 768 px. The Social Q&A heading had been squeezed into a narrow column (a grid inside a half-width column); it now uses the full column.
  - Fix round (same version): the Social Media hero is two columns from 1024 px on lite, flat and static (its photo had zero width); both heroes stack from 768 px. Services cards: the body keeps its own height and the photo takes the rest of the card (57 to 70 % of the card at 1024 to 1440 px; it was a fixed 66 %), so the "Explore" link is never clipped. The CRM card uses its full live paragraph (two sentences). While pinned the track is not a tab stop (its cards are); the tabindex comes back on cleanup. The card focus listeners are removed with an AbortController when the layout changes, so they do not pile up across the 1024 px switch. `tools/trace-b.html` carries the v4.3.0 header. CREDITS.md brought up to v4.3.0.
  - Checks: see Testing (v4.3.0) for the suites, the network check, the services fit and the social hero.
  - Code: `tools/build.py` (`HD_DIMS`, `hd()`, `SZ_SVC`, `OG_BASE`, the page OG entries); `tools/site.src.css` (hero and Q&A rules); `tools/make_og.py` (new, Pillow).
  - Headers: v4.3.0 on all site code files. `tools/make_poster.py` is not part of the site build and keeps its v4.0.0 header.
  - Not committed.

- v4.2.0, 2026-12-17: services track, gutters, phone heroes and a premium pass. Same copy; every line of text is from the live pages.
  - Home services: one pinned horizontal track from 1024 px (five cards: Marketing, CRM, Web Design & Development, Social Media Management, Photo & Video Production). Each card: a photo (about two thirds of the card), the title, one line of live text (the first sentence of the service page's lead), and one link to the service page. Full adds depth, rotateY and a streak that follows scroll speed, and the camera still flies through the B as the track moves. Lite and flat: the same pinned track without 3D. Static, reduced motion and no-JS: a scroll-snap row (focus a card to scroll to it). Below 1024 px: a vertical stack.
  - Lite now pins the services track from 1024 px (the rest of lite still has no pins).
  - CRM chips sit inside the CRM card's photo, above its own title, so they no longer overlap the Social Media title.
  - Gutters: the services heading now sits on the gutter below 1024 px (it had no shell wrapper). The CRM module tabs bleed to the viewport edge and scroll under the gutter, so the last tab is no longer cut.
  - Web and Social Media heroes on phones: the headline comes up under the header, and the real photo (which was off-screen in a row layout) now sits below the headline, inset to the gutter.
  - Premium pass (no copy or fact changed):
    - Card link colours come from the palette's light tints (violet, blue, red, cyan); the bright brand colours were too dark to read as small text.
    - Card hover and focus: image zoom, title stretch, underline on the link, a stronger glow; focus ring inside the card.
    - Section head spacing is the same on the services block as on the other section heads (32 px pinned, 48 px elsewhere).
    - Reduced motion: the card image zoom is off.
  - Code: `js/motion/home.js` services block rewritten (ScrollTrigger.matchMedia at 1024 px; cleanup on revert); `js/fx/tilt.js` no longer names the old panel class; `tools/build.py` `svc_card` and `SZ_SVC`; the flight and panel CSS removed.
  - Headers: v4.2.0 on all code files; CREDITS.md not changed (held for the photo mapping).

- v4.1.0, 2026-12-17: fix round after the final review ("not wow yet") and the code check. Same pages, same copy.
  - 3D: placement by screen fractions (Home wide, mid and phone; inner heroes wide, mid and phone), with the world position derived from the aspect ratio and the field of view. The Home camera follows the B's upper loop. Ribbon and stem radii, twist, palette, rim and specular retuned. The halo fades with camera distance. Dust grows with scroll speed on full. The B path is calibrated (`B_FIT` in `tools/build.py`; sample-on-logo score 0.94 to 0.97).
  - Poster: `b-poster-600.webp` and `b-poster-1200.webp` are placed to match where the 3D B sits on each breakpoint (set in the CSS; a 1920 px check was not run).
  - Deviations from v4.0.0 and the spec:
    - Bloom pass off (`BLOOM_ON = false`). The composed frame washed to a periwinkle over the whole screen (about #262a5a) in the tests; the direct render keeps the background at #05061a. The spec's bloom values (0.55, 0.4, 0.82) are still in the code, not loaded.
    - Web and Social Media heroes have no 3D (their pages do not start the universe).
    - Theatre: on full at 1024 px and wider, the CRM module tabs are replaced by a pinned five-step theatre (headline words roll, description changes per step). Tabs remain on lite, flat, static and below 1024 px. The board inside the theatre is a non-interactive mock.
  - Motion: flight panels cross from the B's loop with a rotation and offset; the roller floods each step with its own colour (violet, blue, red) behind white words; the intro draws the B and moves the stroke onto the poster (skip = 200 ms fade); the social hero headline slides in on full; the marquee stops off-screen; the cursor appears on the first mouse move; tilt is off while a deal is focused.
  - Controls: the header button is "Pause motion" / "Play motion" with `data-paused` (no `aria-pressed`). Skip intro, Services menu, lightbox and CRM tabs unchanged.
  - Code: each init in `js/main.js` is wrapped (one failing module does not stop the page); tabs no longer throw when a panel is missing; `tools/build.py` regenerates `js/three/b-path.js` from the calibrated path.
  - Verified: see Testing (v4.1.0).

- v4.0.0, 2026-12-17: "Buldiy Universe" rebuild to the v4 spec (`Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v4.md`). Previous commit: `812361d` (v3.1.0).
  - 3D: the logo's ribbon B traced into a path (`B_STROKES`) and drawn with Three.js 0.187. Bloom on full, glow shells on lite, a still poster on flat, static and no-JS. Home flies the camera through the B's upper loop past five service panels.
  - Scroll story: full-screen Web, Social and Photo & Video scenes (pinned on full, stacked on lite); a pinned five-step CRM roller; a pinned photo reel on Photo & Video; a pinned web frame and a pinned social hero; Marketing fan and sticky service cards.
  - Motion layer: GSAP 3.15.1 with ScrollTrigger, Lenis 1.3.31 on full only. Kinetic hero characters, magnetic buttons, tilt cards, a glow cursor (fine pointers), a velocity marquee, the Buldiy AI prompt that types itself, the Home intro.
  - Tiers: full, lite, flat, static, and no-JS (`js/tier.js`). Reduced motion gives static. The Pause motion button stores the choice and reloads at the same scroll position.
  - Pages: Home, Marketing, CRM, Web Design & Development, Social Media Management, Photo & Video Production, Contact, 404 (no 3D on 404). Header: Services, CRM, Buldiy AI, Careers, Login, pause, Contact. Footer as v3.
  - Fonts: Anybody (display) and Manrope (text) from one Google Fonts request. Manrope's Greek subset is present (checked in the CSS response).
  - Photos: Home reel uses 8 own photos; Home Photo & Video scene uses own `gallery-05` (user decision); Photo & Video page shows all 15 own photos. Stock mood photos carry no captions (see CREDITS.md).
  - Deviations from the spec (decided during the build):
    - Home H1 size and position: the spec's sizes overlap the B at 1440. The H1 is `min(fs-hero, 8.2svh)` at width 88 % and the B sits at x 2.2, scale 1.45 (spec 1.9 / 1.6); camera keyframes moved by the same offset, as the spec note allows.
    - Social hero: the headline does not slide in (it stays whole and readable at scroll 0); home social scene slide reduced from 40vw to 18vw.
    - CRM: module tabs on all tiers (the pinned theatre is not built).
    - Pause motion reloads the page (same scroll position) instead of reverting in place.
    - Intro uses the Web Animations API (1.3 s), not GSAP.
    - Home reel has no velocity skew (the marquee has it).
    - Flight panels do not tilt on full (scroll places them).
    - Pause button sits after the nav and before Contact (Login stays in the nav).
    - `?tier=` and `?debug=fps` / `?adapt=0` added for testing (no effect on normal visits).
    - `tools/build.py` no longer writes `.bak` files (the user asked for none; git keeps the history).
  - Removed: `js/site.js` (v3, replaced by the modules).
- v3.1.0, 2026-12-17: fix round after the final review.
  - Header: Careers is back in the header after Buldiy AI, and in the mobile menu. (v3.0.0 had it in the footer only.)
  - Home hero: the aside sits lower (2.2 times the hero size), with more room under the headline, so it clears the third line.
  - Home board: deal view-transition names are set only during a move; a single demo move (deal 1 to In Progress) runs on load, cancellable (see Behaviour). Lanes have a dashed outline at rest.
  - Home services: the Marketing link sits on the right of the heading; the separate link row is removed.
  - Home AI spec: five columns from 1280 px, two from 640 px, with single-column lists inside the five-column layout. The spec lists are two columns from 360 px, with 15 px text below 640 px.
  - Inner heroes (Social, Photo & Video, CRM, Contact): the split head.
  - CRM: the hero has no bottom padding; the rule under the tab strip is removed; the second "View Pricing" button below the tabs is removed.
  - Contact: the email rows are sized so each stays on one line at 1440 px. Wrapping is allowed below that as a fallback.
  - Photo sheet: placeholder colour while photos load; at 1280 px and wider the row height is 272 px, so no row holds a single photo (lines of 4, 5 and 6 at 1152 px).
  - Social page: the photo is `phone-social-4` (a dark studio shot of a phone with an abstract wallpaper; checked for logos, faces and readable text) in place of `phone-social-2`.
  - Pricing toggles span the full width below 480 px.
  - Images: the header logo loads eagerly; the footer, CRM mock-ups, AI window, prompt logo and CRM board load lazily. The GDPR badge is self-hosted (`images/brand/gdpr-badge.webp`) and no longer loaded from another host.
  - Views: cross-page view transitions are enabled at the top level of the stylesheet; with reduced motion they are 1 ms.
  - CRM tabs: the first tab is selected without animation; the tab strip shows a fade when it scrolls.
  - Build: the version header is v3.1.0 everywhere. The CSS and JS sizes are recorded above.
- v3.0.0, 2026-12-17: rebuilt to the approved "white, Archivo and Inter" direction (`Customers/Buldiy Ltd/AGENT/ui-direction-standalone-v3.md`). Previous version: v2.0.0, git commit `0de912b`.
  - Look: white and pale grey sections with ink text and blue links and buttons. Archivo for headings, Inter for text. The Buldiy gradient appears only as the ribbon on the window mock-ups.
  - Home: a live deal board in the hero (three deals with the CRM demo names; they move by click, keyboard or drag), then the services, the CRM summary, the Buldiy AI section and the call to action.
  - CRM: five module tabs with the workflow, product, calendar, sales and financial mock-ups; the Financials mock shows its rows only. Pricing toggles (EUR/USD, monthly/yearly). Each plan keeps its line "Includes €10 / €20 / €30 credit per month" (Starter, Pro, Scale).
  - Marketing, Web Design, Social Media and Photo & Video pages use the approved wording, the same contact call to action and the service menu with the current page marked.
  - Photo & Video: all 15 of Buldiy's own gallery photos, justified rows, lightbox as described above.
  - Contact: the phone and email details from v2, the office line, and the live form link.
  - Header: Services, CRM, Buldiy AI, Contact button, Login. Careers was in the footer only.
  - Removed from v2: the reveal and counter animations, the scroll story, the marquees, the typing effect, the spotlight effect, and the stock photos no page uses any more.
  - Accessibility: skip link; keyboard use of the Services menu, mobile menu, deal board, module tabs, pricing toggles and lightbox; no JavaScript and reduced-motion modes checked.
- v2.0.0, 2026-12-17: "Bold & premium" redesign with dark sections, a scroll story, marquees and a bento layout. Git commit `0de912b`.
- v1.2.0, 2026-12-17: Buldiy's own gallery on `photo-video.html`, with a lightbox.
- v1.1.0, 2026-12-17: review round (photos, contact, CRM, header, service pages, fonts).
- v1.0.0, 2026-12-17: first build. Seven pages plus 404.

