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
4. **Amharic:** the client wants English and Amharic. Only the company name is in Amharic so far.
5. **Logo:** `images/logo.png` was taken from the brand PDF and is low resolution. Replace it with the original file at the same name.
6. **Domain:** `sitemap.xml` and `robots.txt` assume `milabitrading.com`.

Machine sizes are typical for each class, as the client asked for general information rather than exact models.

## Preview locally

From the repository folder:

```bash
python3 -m http.server 8080
```

Then open http://localhost:8080.

## Brand colours

Defined at the top of `css/style.css`: green `#0B5D36`, gold `#FDB913`, white `#FFFFFF`, plus darker and lighter tints of them for text, borders and backgrounds.
