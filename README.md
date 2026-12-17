# Buldiy Marketing: standalone website (v3.1.0)

Static HTML, CSS and vanilla JavaScript for GitHub Pages. No framework, no build step in the browser. Built 2026-12-17 from the Buldiy Ltd site content (`Customers/Buldiy Ltd/AGENT/site-content-2026-12-16.md`) and the approved wording of v2.0.0. Domain Management is not a page: its wording sits in Web Design & Development.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

## Pages

| File | Page |
|---|---|
| `index.html` | Home (live deal board in the hero; the board shows one demo move on load) |
| `marketing.html` | Marketing (services hub and FAQ) |
| `crm.html` | CRM: five module tabs, Everything Included, pricing (`#pricing`), mobile app |
| `web-design.html` | Web Design & Development (domain, hosting and email wording) |
| `social-media.html` | Social Media Management |
| `photo-video.html` | Photo & Video Production, with Buldiy's own photo gallery and lightbox |
| `contact.html` | Contact: contact details (the live form is linked, not copied) |
| `404.html` | Not found (uses `/buldiy-website/` paths, as the site is served at that path) |

Also: `sitemap.xml`, `robots.txt`, `.nojekyll`.

## Files

- `tools/build.py`: the generator. Writes every page, `sitemap.xml`, `robots.txt`, `.nojekyll` and `css/site.css`. Copy, prices, gallery list, navigation, footer and photo slots all live here.
- `tools/site.src.css`: the readable stylesheet source (design tokens first). `build.py` minifies it into `css/site.css` and drops any selector whose class name no page or script uses. Edit this file, not `css/site.css`.
- `css/site.css`: generated. Do not edit by hand.
- `js/site.js`: progressive enhancement only (header, Services panel, mobile menu, pricing toggles, live deal board with its demo move, CRM module tabs, photo lightbox). The site works without it. A small inline script in each page's head adds the `js` class.
- `images/brand/`:
  - `logo-buldiy.webp` (400 px master; used for the AI prompt logo) and `logo-buldiy.png` (the favicon).
  - `logo-buldiy-120.webp`: 120 px copy of the master, used for the header, footer and window-bar logos (every use is 48 px or less).
  - `gdpr-badge.webp`: the GDPR badge, self-hosted (246×72, shown at 123×36).
  - `bg-blob-1.webp` and `bg-blob-2.webp`: not used by any page (also unused in v2.0.0 and v3.0.0). Kept.
- `images/photos/`: stock photos. Eight files are used (see `CREDITS.md`); 50 are unused and listed below.
- `images/gallery/`: Buldiy's own photos for the gallery on `photo-video.html`: 15 photos in the live order, each as an 800 px and a 1600 px WebP. Each photo keeps its own shape (no crop). All 30 files are used.
- `CREDITS.md`: sources and licences for every photo used, and for the badge.

## Behaviour

Styles and motion follow the UI direction spec. Motion runs only when the visitor allows it (`prefers-reduced-motion`). Without JavaScript every page still works.

### Header (`js/site.js`)

- The bar gets a border once the page has scrolled. Services opens on click (and on hover with a mouse); Escape or a click outside closes it.
- Mobile menu (below 1024 px): the menu button opens the links and moves focus into the menu. Tab stays inside the open menu; Escape or a link closes it, and Escape returns focus to the button.
- Careers is in the header after Buldiy AI, and in the footer.

### Live deal board (Home hero and CRM module 1)

- Each deal is a button. Click, Enter or Space moves a deal to the next column (New Leads, In Progress, Closed, then back to New). With a mouse, a deal can also be dragged into a column. The status line (`[data-board-status]`) says where the deal went.
- Lanes have a dashed outline at rest; a lane lights up while a deal is dragged over it.
- Home demo: once, about 1.4 s after the hero's load sequence ends (about 2.9 s after the page starts), deal 1 moves to In Progress. The demo does not move focus and does not write to the status line. Any key press, pointer press, wheel or touch before the move cancels it, and so does focus inside the board. It does not run under reduced motion, and the CRM board has no demo.
- The move animates where the browser supports view transitions. The view-transition name is set on the deal only for the length of a move and cleared when the transition finishes.
- Without JavaScript the deals are static cards.

### CRM module tabs

- Left and Right arrow keys move between tabs (wrapping); Home and End jump to the first and last.
- The first tab is selected silently on load: no entrance animation and no sliding indicator.
- When the tab strip is too narrow to show every tab, its right edge fades to hint that it scrolls.
- Without JavaScript all five panels are shown one after another.

### Pricing (CRM page)

- EUR and USD toggles and a monthly and yearly toggle. A status line reads out the selected prices.
- Below 480 px both toggles span the full width.
- Without JavaScript the EUR monthly prices show.

### Photo lightbox (`photo-video.html`)

- Click or Enter opens a photo. Left and Right arrows move between photos; Escape closes and returns focus to the thumbnail. Focus stays inside the viewer while it is open. A swipe moves to the next photo on touch screens.
- Without JavaScript each thumbnail opens its full photo.

## Editing

- Text, prices, navigation, footer, contact details and photo slots: change `tools/build.py`, then run `python tools/build.py` from the repository root. The generator writes all pages and the stylesheet.
- Styles: change `tools/site.src.css`, then run `python tools/build.py`.
- Behaviour: change `js/site.js` directly.
- Business facts: the phone numbers and emails appear in `footer()` and in `body_contact()` in `tools/build.py`. Search the file for the old value and change every match, then rebuild.
- Prices: the `plan(...)` calls in `body_crm()` hold the monthly and yearly values for EUR and USD (`59.50 / 119 / 297.50` monthly EUR, with the USD and yearly values stored beside them).
- Financials mock (CRM page): shows the rows only. The "Total Revenue" figure is not shown (v3.0.0 decision).
- Inner heroes (Social, Photo & Video, CRM, Contact) use the split head: H1 on the left, lead and button on the right from 1024 px, stacked below that. The markup is written in `body_social()`, `body_photo()`, `body_crm()` and `body_contact()` in `tools/build.py`.
- "Get in contact with us" buttons go to `contact.html`. Only `contact.html` links to the live form at https://buldiymarketing.com/contact.
- Login: `LOGIN` at the top of `tools/build.py`.

## Sizes and budgets

Measured on the v3.1.0 build (UI direction spec, section 12):

| File | Bytes | kB (1000) | gzip | Budget | Status |
|---|---|---|---|---|---|
| `css/site.css` | 39,616 | 39.6 | 8.4 kB | ≤ 40 kB (accepted for v3.1.0) | within |
| `js/site.js` | 17,754 | 17.8 | 5.0 kB | ≤ 16 kB | over by about 1.8 kB |

Pages (HTML, bytes): `index.html` 15,808; `marketing.html` 15,426; `crm.html` 29,765; `web-design.html` 12,378; `social-media.html` 10,785; `photo-video.html` 18,402; `contact.html` 11,217; `404.html` 7,632. Each is under the 45 kB limit (`crm.html` under 60 kB).

## Preview on your computer

Open a terminal in the repository root and run:

    python -m http.server 8000

Then open http://localhost:8000/ in a browser. The 404 page links to `/buldiy-website/`, so to check it locally serve the folder's parent under that name.

## Publish (GitHub Pages)

1. Put the contents of this folder at the root of the `buldiy-website` repository (not inside a sub-folder).
2. In the repository settings, open Pages, choose "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Wait for the Pages build, then check https://abdulhadi089.github.io/buldiy-website/.

All links between pages are relative, so the site works under the `/buldiy-website/` path.

## Unused files

These 50 files in `images/photos/` are not used by any page, Open Graph tag or Twitter tag in v3.1.0. They stay on disk for now.

- Stock stems, both sizes (24 stems, 48 files): `abstract-tech-1`, `abstract-tech-2`, `abstract-tech-3`, `agency-2`, `agency-3`, `agency-4`, `camera-studio-1`, `camera-studio-2`, `camera-studio-3`, `creative-team-2`, `creative-team-4`, `cyprus-3`, `design-work-2`, `design-work-3`, `design-work-4`, `hero`, `marketing`, `phone-social-1`, `phone-social-2`, `phone-social-3`, `photo-video`, `social-media`, `web-design`, `workspace-1`.
- Spare sizes of used stems (2 files): `agency-1-800.webp`, `crm-800.webp`.
- `images/brand/bg-blob-1.webp` and `bg-blob-2.webp` are also unused.

`phone-social-2` was used by v3.0.0 and was replaced by `phone-social-4` in v3.1.0. The brief asked for unused photo files to be deleted; the UI direction spec (section 9) asked for them to be kept and listed here. Delete them when the client agrees; the earlier files remain in git history (v2.0.0 at commit `0de912b`).

## Changelog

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

## Open items

- Size budget: `js/site.js` is 1.8 kB over its 16 kB budget. The three v3.1.0 additions (the Home demo, the tab strip hint and the view-transition move) account for most of the growth. Options: trim the code, or raise the budget.
- Gallery (`photo-video.html`): six photos show other businesses' names or logos: `gallery-06`, `gallery-09`, `gallery-11`, `gallery-13`, `gallery-14`, `gallery-15`. Still unconfirmed with the client. If the client says no, remove those entries from `GALLERY_PHOTOS` in `tools/build.py` and their files, then rebuild.
- Marketing FAQ: the answer "Yes, we always 24/7 provide ongoing support for our clients." is site-content wording. The decision that "24/7 Priority Support" and "7-Days Free Trial" appear only on the CRM page is kept; confirm that this FAQ sentence is acceptable.
- Home hero: the full stop after "Marketing." sits only a few pixels above the aside's first line at 1024 to 1440 px. Spacing follows the spec (2.2 times the hero size). A larger value (for example 2.3) would give more air.
- Stock photos are Unsplash and Pexels images, decorative only. `agency-1` and `crm` appear only as share images (Open Graph and Twitter), not on the page. Replace the stock photos with the client's own photos when they are supplied.
- Google Fonts (fonts.googleapis.com and fonts.gstatic.com) load from another host.
- Not built here (linked to the live site): Buldiy AI, Become An Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions, the app-store links, the plan checkouts and the live contact form.
- Lighthouse has not been run on this version.
