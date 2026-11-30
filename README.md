# Milabi Trading PLC website

A plain HTML/CSS/JavaScript site. No build step, no database: upload the folder to any web host.

## Pages

| File | Page |
|---|---|
| `index.html` | Home |
| `machines.html` | All machines, with filter |
| `excavator.html`, `wheel-loader.html`, `dump-truck.html`, `grader.html`, `roller.html`, `pickup.html` | Machine detail pages |
| `how-hiring-works.html` | Steps, wet vs dry, hire terms, service area, FAQ |
| `about.html` | Story, values, licences, team |
| `trading.html` | Trading division (from April 2027) with sign-up form |
| `contact.html` | Contact methods and quote form |

The site files sit at the top of the repository, so Vercel serves them with no settings.
`design-drafts/` holds the early design options and the client questionnaire; `.vercelignore` keeps that folder off the live site.

Shared files: `css/style.css` (all styling and brand colours), `js/main.js` (mobile menu, machine filter, rate tabs, forms), `images/`.

## Before going live

Content comes from the client's questionnaire (November 2026). Still to do:

1. **Forms:** create a free form at formspree.io (or similar) and paste its endpoint into `FORM_ENDPOINT` at the top of `js/main.js`. Until then, forms ask people to call or email.
2. **Email:** `info@milabitrading.com` only works once the domain is bought and the mailbox is set up.
3. **Photos:** for the home page slideshow, put photos in `images/` (about 1920 px wide, JPG, under 400 KB each), list them in `HERO_PHOTOS` at the top of `tools/build.py`, and run the build. They then appear inside the scroll animation (see Animations); with none it shows a drawn construction scene. On other pages the green machine illustrations (`<div class="art">`) stand in for photos. Replace one with
   `<img src="images/excavator-side.jpg" alt="Milabi excavator on site" style="aspect-ratio: 4/3; object-fit: cover; width: 100%">`.
   Resize photos to about 1600 px wide, JPG, around 200–300 KB each.
4. **Amharic check:** have a native speaker read the Amharic pages in `am/` before launch, and fix any wording in `tools/am.py`.
5. **Logo:** `images/logo.png` was taken from the brand PDF and is low resolution. Replace it with the original file (a large PNG) at the same name, then run `python3 tools/make_images.py` to remake the header logo, browser icons and link-preview image (needs Pillow).
6. **Domain:** canonical tags, link previews, `sitemap.xml` and `robots.txt` use `milabitrading.com` (`SITE` at the top of `tools/build.py`). Link previews on WhatsApp and Telegram only show the image once that domain is live.

Machine sizes are typical for each class, as the client asked for general information rather than exact models.

## English and Amharic

Every page exists twice: English at the top level, Amharic in `am/` (for example `am/machines.html`). The **አማርኛ / English** link in the header jumps to the same page in the other language.

The pages are generated, so don't edit the `.html` files by hand. Instead:

1. Change English text, machines or contact details in `tools/build.py`.
2. Change Amharic text in `tools/am.py`. Each line maps the exact English text to its Amharic.
3. Run `python3 tools/build.py .` from the repository folder. It rewrites all English and Amharic pages and the sitemap, and lists any English text that has no Amharic yet.

`tools/` is kept off the live site by `.vercelignore`. Form messages for both languages are at the top of `js/main.js`.

## Design

- Bold industrial headings and hazard stripes on calm off-white pages, with white cards, hairline borders and 6–10 px rounded corners.
- Machines are colour-coded by group everywhere (cards, filter chips, comparison table): green = earthmoving (excavator, loader), gold = road building (grader, roller), outline = transport (dump truck, pickup).
- Amharic pages use Noto Serif Ethiopic for headings and Noto Sans Ethiopic for text.
- All colours are defined once at the top of `css/style.css`.

## Animations

- **Home page scroll hero** (`js/hero.js`, inspired by the Abat Abebe Law Office site): scrolling fades out the headline and excavator while a full-screen golden construction scene fades in with a slow zoom, followed by the caption "Right machines. Expert operators." Once started it plays through on its own; scrolling back up plays it back. When photos are listed in `HERO_PHOTOS` they replace the drawn scene and cross-fade every 5 seconds.
- It runs on screens wider than 700 px. Phones, visitors who have asked for reduced motion, and browsers without JavaScript get the plain hero.
- **Machines at work** (`css/style.css`, moving parts marked `mv` in `tools/build.py`): every machine drawing acts out its job. The excavator digs and dumps, the loader lifts and tips its bucket, the dump truck tips its bed and spills its load, and the grader, roller and pickup drive along with turning wheels (the roller vibrates). Turned off for visitors who ask for reduced motion.
- **Reveal on scroll** (`js/main.js`): cards, steps and section headings rise in as they come into view. The header gains a soft shadow once the page scrolls.

## Preview locally

From the repository folder:

```bash
python3 -m http.server 8080
```

Then open http://localhost:8080.

## Brand colours

Defined at the top of `css/style.css`: green `#0B5D36`, gold `#FDB913`, white `#FFFFFF`, plus darker and lighter tints of them for text, borders and backgrounds.
