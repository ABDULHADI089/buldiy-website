# Buldiy Marketing: standalone website (v1.2.0)

Static HTML, CSS and JavaScript for GitHub Pages. No framework, no build step.
Built 2026-12-17 from the live Buldiy Ltd site (buldiymarketing.com) and the client's approved wording. Domain Management is not a page: its wording sits in Web Design & Development.

Live address once published: https://abdulhadi089.github.io/buldiy-website/

## Pages

| File | Page |
|---|---|
| `index.html` | Home |
| `marketing.html` | Marketing (services hub and FAQ) |
| `crm.html` | CRM: features, Everything Included, pricing (`#pricing`), mobile app |
| `web-design.html` | Web Design & Development |
| `social-media.html` | Social Media Management |
| `photo-video.html` | Photo & Video Production, with Buldiy's own photo gallery and lightbox |
| `contact.html` | Contact: contact details (the live form is linked, not copied) |
| `404.html` | Not found (uses `/buldiy-website/` paths, as GitHub Pages serves it at any depth) |

Also: `sitemap.xml`, `robots.txt`, `.nojekyll`.

## Files

- `css/site.css`: design tokens (custom properties from the Buldiy UI direction) and all components.
- `js/site.js`: progressive enhancement only. Mobile menu, Services dropdown, pricing toggles and live pricing status, reveal on scroll, the photo lightbox on `photo-video.html`. The site works without it. A small inline script in each page's head adds the `js` class before the stylesheet loads.
- `images/brand/`: logo (webp and png, the png is the favicon) and the two background blobs (`bg-blob-1.webp` 101,308 bytes, `bg-blob-2.webp` 41,298 bytes).
- `images/photos/`: one hero photo per page, each as 800 px and 1600 px WebP (six pages). Credits and alt text: `CREDITS.md`.
- `images/gallery/`: Buldiy's own photos for the gallery on `photo-video.html`: 15 photos in the live order, each as 800 px and 1600 px WebP (30 files). Each photo keeps its own shape (no crop). Sources and sizes: `CREDITS.md`.

## Preview on your computer

Open a terminal in this folder and run:

    python -m http.server 8000

Then open http://localhost:8000/ in a browser. The 404 page links to `/buldiy-website/`, so to check it locally serve the folder's parent under that name.

## Publish (GitHub Pages)

1. Put the contents of this folder at the root of the `buldiy-website` repository (not inside a sub-folder).
2. In the repository settings, open Pages, choose "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Wait for the Pages build, then check https://abdulhadi089.github.io/buldiy-website/.

All links between pages are relative, so the site works under the `/buldiy-website/` path.

## Editing

- The navigation and footer are repeated in every page (there is no build step). A change to the menu, footer or contact details must be made in each page.
- Every "Get in contact with us" button on the site (home hero, CTA band, service intros) goes to `contact.html`. Only `contact.html` keeps a button to the live form at https://buldiymarketing.com/contact.
- Prices live in `crm.html`, in the `plan` blocks (`data-eur-m`, `data-usd-m`, `data-eur-y`, `data-usd-y`).

## Changelog

- v1.2.0, 2026-12-17: Buldiy's own gallery on `photo-video.html`.
  - Section "Professional Photos, Lasting Impressions" restored under the hero, with the live text. Fifteen photos from the live /marketing gallery, in the live order. Two columns below 768 px, three from 768 px; gaps 12 px and 20 px. Thumbnails link to the 1600 px file; the 800 px file is the default image (`srcset`, lazy loading).
  - Lightbox (`js/site.js`, progressive): opens on click or Enter. Prev and Next buttons, the ←/→ keys, optional swipe. Esc or the Close button closes it. Focus stays inside the viewer and returns to the thumbnail. Page scroll is locked while it is open. Without JavaScript the thumbnails open the large files.
  - Only `photo-video.html` changed on the pages. Its header line says v1.2.0; the other pages keep v1.1.0.
- v1.1.0, 2026-12-17: review round.
  - Photos: the `contact` and `team` images were removed (people, stock; not used). `photo-video` shows its studio photo only; the gallery heading and text were removed. Hero images carry `fetchpriority="high"` and a shared `sizes` value.
  - Contact: no hero photo. One column (56 rem): the "We're Here to Help" text, then the Contact Info card.
  - CRM: the hero has "View Pricing". Features, Everything Included, pricing, then the mobile app. One "View Pricing" button under the feature grid (the per-card links were removed). Pricing is three columns from 1024 px. The yearly note sits under the toggles. A visually hidden live region announces the plan prices after each change.
  - Header: Login added as the last item (black pill). Mobile: full width at the bottom of the panel.
  - Service pages (Web Design, Social Media): one narrow column with the intro card and the Q&A card, 24 px apart. The intro button sits at the left.
  - Home hero: "Get in contact with us" button. The "Marketing" link is centred.
  - Below 768 px, cards, pills, chips, the pricing toggles and the footer use a solid white background without blur (the header and the CTA card keep blur).
  - Fonts: Playfair Display loads only on pages with the CTA band.
  - Other: no-JS dropdown shows Marketing; footer packs rows densely below 700 px; reveal marks visible items at once; 404 lists the three services.
- v1.0.0, 2026-12-17: first build. Seven pages plus 404. Copy taken only from the client's live wording. Pricing as found in the live CRM pricing source (EUR monthly 59.50 / 119 / 297.50, with USD and yearly values as stored there).

## Open items

- Gallery (`photo-video.html`): six photos show other businesses' names or logos: `gallery-06`, `gallery-09`, `gallery-11`, `gallery-13`, `gallery-14`, `gallery-15`. The image inventory says to get the client's confirmation before publishing. If the client says no, remove those items from the page and from `GALLERY_PHOTOS` in `tools/build.py`, then rebuild.
- Gallery: not used: `marketing-04` (a second copy of the chicken sign) and `marketing-extra-01` (a face photo; written consent needed).
- The hero photos in `images/photos/` are free stock images (Pexels and Unsplash), not the client's own photos. Replace them before launch. The index hero (four colleagues) and the web-design photo (a designer) still show people. The gallery photos are Buldiy's own.
- The footer's Instagram icon and GDPR badge are loaded from the live site's storage. Save copies into `images/brand/` if the client wants them hosted here.
- CRM integrations (logo wall) is not included: the logos were not supplied.
- Not built here (linked to the live site): Buldiy AI, Careers, Become An Affiliate, Affiliate Legal Terms, Privacy Policy, Terms & Conditions.
