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
3. **Photos:** the green machine illustrations (`<div class="art">`) stand in for photos. Replace one with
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

## Preview locally

From the repository folder:

```bash
python3 -m http.server 8080
```

Then open http://localhost:8080.

## Brand colours

Defined at the top of `css/style.css`: green `#0B5D36`, gold `#FDB913`, white `#FFFFFF`, plus darker and lighter tints of them for text, borders and backgrounds.
