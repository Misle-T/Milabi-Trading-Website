"""Rebuilds every page of the Milabi site from the client's questionnaire answers.
Run from the repo folder: python3 tools/build.py .
Writes the English pages at the top level and the Amharic pages in am/ (text from tools/am.py)."""
import sys, os, json
os.chdir(sys.argv[1])

# ------------------------------------------------------------------ company facts
# The live address. Canonical tags, link previews and the sitemap use it.
SITE = 'https://milabitrading.com'
TAGLINE = 'Right machines. Expert operators. Building the future.'
AMHARIC = 'ሚልአቢ ትሬዲንግ ኃ.የተ.የግ.ማ'
EMAIL = 'info@milabitrading.com'
PHONES = [('+251 997 292 929', '+251997292929'), ('+251 911 101 007', '+251911101007'), ('+251 911 222 085', '+251911222085')]
WHATSAPP = [('+251 911 101 007', '251911101007'), ('+251 911 222 085', '251911222085')]
ADDRESS_1 = 'Etete Grand Apartment, 4th floor, M403'
ADDRESS_2 = 'Bole, Atlas, Addis Ababa, Ethiopia'
HOURS = [('Monday–Friday', '8:30–17:00'), ('Saturday', '8:30–12:30')]
MAPS = 'https://www.google.com/maps/search/?api=1&amp;query=Etete+Grand+Apartment+Bole+Atlas+Addis+Ababa'

# ------------------------------------------------------------------ home page photos
# Add the client's photos to images/ and list them here (file, short description).
# With at least one photo, the home page hero becomes a full-screen slideshow.
HERO_PHOTOS = [
    # ('images/hero-excavator.jpg', 'Milabi excavator digging on a road project'),
]

# ------------------------------------------------------------------ illustrations
G = '#FDB913'
SOIL = '#9A6B3A'   # earth being dug and loaded
# Machine drawings. Moving parts are groups with class "mv"; css/style.css animates them doing their jobs.
def wheel(cx, cy, r, spin='cw'):
    """A wheel with a spoke cross, so turning is visible."""
    t = 4 if r > 19 else 3
    return (f'<g class="mv spin-{spin}" style="transform-origin:{cx}px {cy}px"><circle cx="{cx}" cy="{cy}" r="{r}"/>'
            f'<rect class="win" x="{cx - t / 2}" y="{cy - r + 5}" width="{t}" height="{2 * r - 10}"/>'
            f'<rect class="win" x="{cx - r + 5}" y="{cy - t / 2}" width="{2 * r - 10}" height="{t}"/></g>')

def road(direction):
    """Dashes on the ground that slide past, so a machine looks like it is driving."""
    dashes = ''.join(f'<rect x="{x}" y="145" width="18" height="3"/>' for x in range(-40, 300, 40))
    return f'<g class="mv road-{direction}" opacity=".35">{dashes}</g>'

SVG = {
 # Excavator (backhoe): the bucket opens toward the cab. Reach out, teeth into the ground, drag the bucket
 # back toward the machine, curl it closed, lift, swing out over the spoil pile and open it to dump.
 # Joint angles in css/style.css come from tools/excavator_ik.py (solved from wrist and teeth positions).
 'exc': (f'<g fill="currentColor"><path d="M172 142h40l-4 5h-32z" fill="{SOIL}" opacity=".55"/>'
         f'<path class="mv dig-pile" d="M214 148 Q240 100 272 148Z" fill="{SOIL}" style="transform-origin:240px 148px"/>'
         f'<rect x="16" y="118" width="138" height="24" rx="12"/>'
         f'<circle class="win" cx="34" cy="130" r="5"/><circle class="win" cx="85" cy="130" r="5"/><circle class="win" cx="136" cy="130" r="5"/>'
         f'<rect x="34" y="106" width="102" height="14"/><path d="M24 64h90v44H24z"/><path d="M84 36h34v32H84z"/><rect class="win" x="90" y="42" width="22" height="18"/>'
         f'<g class="mv dig-boom" style="transform-origin:112px 84px"><line x1="112" y1="84" x2="160" y2="30" stroke="currentColor" stroke-width="15" stroke-linecap="round"/>'
         f'<g class="mv dig-stick" style="transform-origin:160px 30px"><line x1="160" y1="30" x2="212" y2="72" stroke="currentColor" stroke-width="11" stroke-linecap="round"/>'
         f'<g class="mv dig-bucket" style="transform-origin:212px 72px">'
         f'<path class="mv dig-load" d="M213 80 Q198 93 213 106 Q220 93 213 80Z" fill="{SOIL}"/>'
         f'<path d="M212 68 L232 74 Q243 99 218 114 L206 117 L213 106 Q217 89 212 78 Z" fill="{G}"/>'
         f'<path d="M210 113 l-7 3 5-6zM214 109 l-7 3 5-6z" fill="{G}"/><circle class="win" cx="212" cy="72" r="3.5"/></g>'
         f'<circle class="win" cx="160" cy="30" r="3.5"/></g><circle class="win" cx="112" cy="84" r="4"/></g>'
         f'<g class="mv dig-drop" fill="{SOIL}"><circle cx="230" cy="78" r="4"/><circle cx="237" cy="84" r="3.5"/><circle cx="226" cy="88" r="3"/><circle cx="234" cy="94" r="2.5"/></g></g>'),
 # Wheel loader: rolls up, lifts the arm and tips the bucket to dump. The wheels sit in front of the body.
 'ldr': (f'<g fill="currentColor"><path class="mv load-pile" d="M200 148 Q232 100 266 148Z" fill="{SOIL}" style="transform-origin:233px 148px"/><g class="mv load-drive">'
         f'<path d="M30 70h118v36H30z"/><path d="M146 80h30v26h-30z"/><path d="M90 28h48v44H90z"/><rect class="win" x="97" y="35" width="34" height="22"/>'
         f'<rect x="20" y="64" width="16" height="10"/>'
         f'<g class="mv load-arm" style="transform-origin:172px 84px"><line x1="172" y1="84" x2="218" y2="102" stroke="currentColor" stroke-width="12" stroke-linecap="round"/>'
         f'<g class="mv load-bucket" style="transform-origin:218px 102px"><path class="mv load-load" d="M223 89 Q240 82 247 100 Q254 109 252 114 L225 114 Z" fill="{SOIL}" style="transform-origin:225px 114px"/><path d="M213 80 L232 79 L232 84 L223 87 L225 114 L252 114 L258 120 L215 120 Q211 100 213 80 Z" fill="{G}"/><circle class="win" cx="218" cy="102" r="3.5"/></g><circle class="win" cx="172" cy="84" r="3.5"/></g>'
         f'{wheel(64, 118, 22, "none")}{wheel(160, 118, 22, "none")}</g>'
         f'<g class="mv load-drop" fill="{SOIL}"><circle cx="236" cy="90" r="4.5"/><circle cx="243" cy="96" r="3.5"/><circle cx="232" cy="98" r="3.5"/><circle cx="240" cy="104" r="3"/><circle cx="246" cy="88" r="3"/></g></g>'),
 # Dump truck: the bed tips up at the back and the load slides out
 'dmp': (f'<g fill="currentColor">{wheel(58, 122, 20, "none")}{wheel(168, 122, 20, "none")}{wheel(212, 122, 20, "none")}'
         f'<path d="M22 60h52v52H22z"/><rect class="win" x="30" y="68" width="30" height="18"/>'
         f'<g class="mv tip-bed" style="transform-origin:240px 106px"><path d="M84 48h160l-12 64H84z" fill="{G}"/></g>'
         f'<g class="mv tip-soil" fill="{G}"><circle cx="246" cy="98" r="5"/><circle cx="252" cy="108" r="4"/><circle cx="242" cy="112" r="3.5"/><circle cx="250" cy="120" r="3"/></g>'
         f'<rect x="22" y="104" width="222" height="10"/></g>'),
 # Motor grader: drives along, the blade working the ground
 'grd': (f'<g fill="currentColor">{road("right")}{wheel(40, 122, 18, "ccw")}{wheel(180, 122, 18, "ccw")}{wheel(222, 122, 18, "ccw")}'
         f'<path d="M22 84h34v26H22z"/><path d="M30 90h132v12H30z"/><path d="M150 46h42v58h-42z"/><rect class="win" x="158" y="54" width="26" height="22"/>'
         f'<path d="M190 72h52v34h-52z"/><rect x="158" y="102" width="84" height="8"/><path d="M110 102h8v8h-8z"/>'
         f'<g class="mv grade-blade" style="transform-origin:117px 117px"><path d="M84 108h66l-8 18H92z" fill="{G}"/></g>'
         f'<g class="mv grade-soil" fill="{G}" opacity=".7"><circle cx="152" cy="128" r="3"/><circle cx="160" cy="131" r="2.5"/><circle cx="146" cy="133" r="2"/></g></g>'),
 # Vibratory roller: drives along, the drum turning and vibrating
 'rol': (f'<g fill="currentColor">{road("right")}<g class="mv roll-shake">'
         f'<g class="mv spin-ccw" style="transform-origin:62px 110px"><circle cx="62" cy="110" r="32" fill="{G}"/>'
         f'<rect class="win" x="60" y="82" width="4" height="56"/><rect class="win" x="34" y="108" width="56" height="4"/></g>'
         f'<path d="M22 70h82v12H22z"/><path d="M22 70h10v42H22z"/><path d="M94 70h10v42H94z"/><path d="M104 78h110v38H104z"/>'
         f'{wheel(184, 120, 22, "ccw")}<path d="M132 36h46v44h-46z"/><rect class="win" x="140" y="44" width="30" height="18"/><rect x="126" y="30" width="58" height="8"/></g></g>'),
 # Pickup: drives along, bouncing a little on the road
 'pck': (f'<g fill="currentColor">{road("right")}<g class="mv drive-bounce"><path d="M16 90h228v24H16z"/><path d="M20 74h58v18H20z"/>'
         f'<path d="M70 92 L94 52 H164 V92Z"/><path class="win" d="M98 60 L82 86 H124 V60Z"/><rect class="win" x="130" y="60" width="28" height="26"/>'
         f'<path d="M164 70h80v22h-80z" fill="{G}"/></g>{wheel(62, 118, 20, "ccw")}{wheel(200, 118, 20, "ccw")}</g>'),
}
def svg(k, cls=None, label=None):
    a = f' class="{cls}"' if cls else ''
    r = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg{a} viewBox="0 0 260 150"{r}>{SVG[k]}</svg>'

# ------------------------------------------------------------------ machines
M = [
 dict(k='exc', page='excavator.html', name='Excavators', one='Excavator', q='Excavator', cls='Crawler excavator',
      short='Trenches, foundations, canals and bulk digging.',
      intro='For trenching, foundations, canals, culverts and bulk excavation on road, building, water and irrigation projects.',
      spec=[('Type', 'Crawler (tracked)'), ('Operating weight', '20–30 t'), ('Bucket capacity', '1.0–1.6 m³'), ('Max dig depth', '≈ 6.5 m')],
      size='20–30 t · 1.0–1.6 m³', best='Digging, trenching',
      good=['Trenches for water, sewer and cable lines', 'Building foundations and basements', 'Irrigation canals and drainage', 'Road cuts and culverts', 'Loading dump trucks']),
 dict(k='ldr', page='wheel-loader.html', name='Loaders', one='Loader', q='Wheel loader', cls='Wheel loader',
      short='Loading trucks, aggregate and stockpiles.',
      intro='For loading trucks, moving sand and aggregate, backfilling, and keeping stockpiles and yards in order.',
      spec=[('Type', 'Wheel loader'), ('Operating weight', '≈ 15–20 t'), ('Bucket capacity', '≈ 3 m³'), ('Dump height', '≈ 3 m')],
      size='15–20 t · ≈ 3 m³', best='Loading, stockpiles',
      good=['Loading dump trucks quickly', 'Moving sand, gravel and aggregate', 'Building and managing stockpiles', 'Backfilling trenches and foundations', 'Site and yard clean-up']),
 dict(k='dmp', page='dump-truck.html', name='Dump trucks', one='Dump truck', q='Dump truck', cls='Tipper truck',
      short='Hauling soil, fill, sand and aggregate.',
      intro='For hauling excavated soil, fill, sand, aggregate and debris. Pair them with an excavator or loader so the job keeps moving.',
      spec=[('Type', 'Rear-tipping truck'), ('Configuration', '6×4'), ('Body volume', '≈ 16–20 m³'), ('Payload', '≈ 25 t')],
      size='16–20 m³ · ≈ 25 t', best='Haulage',
      good=['Taking away excavated soil', 'Bringing in fill, sand and gravel', 'Aggregate for roads and slabs', 'Removing debris from site', 'Working with an excavator or loader']),
 dict(k='grd', page='grader.html', name='Graders', one='Grader', q='Grader', cls='Motor grader',
      short='Levelling, road shaping and drainage.',
      intro='For shaping and levelling road beds, spreading base material, cutting side drains and finishing large platforms.',
      spec=[('Type', 'Motor grader'), ('Operating weight', '≈ 14–18 t'), ('Blade width', '≈ 3.7 m'), ('Drive', '6 wheels, tandem rear')],
      size='14–18 t · 3.7 m blade', best='Road shaping, levelling',
      good=['Shaping and levelling road beds', 'Spreading sub-base and base course', 'Cutting and cleaning side drains', 'Maintaining gravel roads', 'Finishing building platforms']),
 dict(k='rol', page='roller.html', name='Rollers', one='Roller', q='Roller', cls='Vibratory roller',
      short='Compacting soil, base and fill.',
      intro='For compacting soil, sub-base and fill in layers on roads, platforms, embankments and foundations.',
      spec=[('Type', 'Single-drum vibratory roller'), ('Operating weight', '≈ 10–12 t'), ('Drum width', '≈ 2.1 m'), ('Use', 'Soil and base compaction')],
      size='10–12 t · 2.1 m drum', best='Compaction',
      good=['Compacting road sub-base and base', 'Embankments and fill layers', 'Building platforms and yards', 'Backfill around structures', 'Working behind a grader']),
 dict(k='pck', page='pickup.html', name='Pickups', one='Pickup', q='Pickup', cls='Pickup truck',
      short='Site transport for people and tools.',
      intro='For moving site staff, tools and small loads between the office, the yard and the site. The only vehicle we rent with or without a driver.',
      spec=[('Type', 'Pickup truck'), ('Cab', 'Double cab'), ('Drive', '4×4'), ('Payload', '≈ 1 t')],
      size='Double cab · 4×4', best='Site transport',
      good=['Moving site engineers and staff', 'Carrying tools and spare parts', 'Daily runs between office and site', 'Site supervision on long projects', 'Rough and unpaved roads']),
]
GROUPS = {'earth': 'Earthmoving', 'road': 'Road building', 'move': 'Transport'}
for m in M:
    m['grp'] = {'exc': 'earth', 'ldr': 'earth', 'grd': 'road', 'rol': 'road', 'dmp': 'move', 'pck': 'move'}[m['k']]
def grp_badge(g):
    return f'<span class="grp {g}">{GROUPS[g]}</span>'
for m in M:
    m['op'] = 'With or without a driver' if m['k'] == 'pck' else 'With our operator'

# ------------------------------------------------------------------ shared parts
NAV = [('machines.html', 'Machines'), ('how-hiring-works.html', 'How hiring works'), ('about.html', 'About'), ('trading.html', 'Trading'), ('contact.html', 'Contact')]

def head(title, desc, extra='', fname=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{fname}">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<meta name="theme-color" content="#0B5D36">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Milabi Trading PLC">
<meta property="og:url" content="{SITE}/{fname}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/images/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=IBM+Plex+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="css/style.css">
<script src="js/main.js" defer></script>
<link rel="alternate" hreflang="en" href="{SITE}/{fname}">
<link rel="alternate" hreflang="am" href="{SITE}/am/{fname}">{extra}
</head>'''

def header(active, active_file):
    links = '\n'.join(
        f'      <a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="index.html"><img src="images/logo-header.png" alt="Milabi Trading PLC" width="95" height="60"></a>
    <nav id="nav" class="nav" aria-label="Main">
{links}
      <a class="btn gold nav-cta" href="contact.html">Get a quote</a>
    </nav>
    <div class="header-tools">
      <a class="lang-switch" href="am/{active_file}" lang="am" hreflang="am">አማርኛ</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
      <a class="btn gold header-cta" href="contact.html">Get a quote</a>
    </div>
  </div>
</header>
'''

def phones_html(sep='<br>'):
    return sep.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)

FOOTER = f'''<footer class="site-footer">
  <div class="wrap foot-grid">
    <div><span class="foot-name">Milabi Trading PLC</span><span lang="am">{AMHARIC}</span><span>Construction machinery rental with expert operators, all over Ethiopia</span><span class="foot-tag">{TAGLINE}</span></div>
    <div><b>Machines</b>{''.join(f'<a href="{m["page"]}">{m["name"]}</a>' for m in M)}</div>
    <div><b>Company</b><a href="how-hiring-works.html">How hiring works</a><a href="about.html">About</a><a href="trading.html">Trading</a><a href="contact.html">Contact</a></div>
    <div><b>Contact</b>{''.join(f'<a href="tel:{t}">{d}</a>' for d, t in PHONES)}<a href="mailto:{EMAIL}">{EMAIL}</a><span>{ADDRESS_1}, {ADDRESS_2}</span>{''.join(f'<span>{d}: {h}</span>' for d, h in HOURS)}</div>
  </div>
  <div class="wrap foot-base">© 2026 Milabi Trading PLC</div>
</footer>
</body>
</html>
'''

def page(fname, title, desc, body, extra=''):
    html = head(title, desc, extra, fname.replace('index.html', '')) + '\n' + header(fname if fname in dict(NAV) else ('machines.html' if fname in [m['page'] for m in M] else ''), fname) + '\n<main id="main">\n' + body.strip() + '\n</main>\n\n' + FOOTER
    open(fname, 'w', encoding='utf-8').write(html)

def sec_head(h2, intro, more=None):
    link = f'<a class="more" href="{more[0]}">{more[1]}</a>' if more else ''
    return f'<div class="sec-head"><h2>{h2}</h2><p>{intro}</p>{link}</div>'

def page_head(crumb, h1, lead, color='bg-green'):
    return f'''<section class="page-head {color}">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
<div class="stripe thin" aria-hidden="true"></div>
'''

def cta(h, p, b1=('contact.html', 'Get a quote'), b2=('machines.html', 'See the machines'), top=True):
    style = '' if top else ' style="padding-top: 0"'
    return f'''<section class="section"{style}>
  <div class="wrap">
    <div class="cta-box">
      <div><h2>{h}</h2><p>{p}</p></div>
      <div class="btns"><a class="btn gold" href="{b1[0]}">{b1[1]}</a><a class="btn" href="{b2[0]}">{b2[1]}</a></div>
    </div>
  </div>
</section>'''

# ------------------------------------------------------------------ home
HERO_SVG = '<svg class="hero-art" viewBox="0 0 260 150" role="img" aria-label="Excavator illustration">' + SVG['exc'].replace(G, '#FFFFFF') + '</svg>'
cards = '\n'.join(f'''      <article class="card" data-grp="{m["grp"]}">
        {svg(m["k"])}
        <div>{grp_badge(m["grp"])}</div>
        <div><div class="label">{m["cls"]}</div><h3>{m["name"]}</h3></div>
        <p class="muted">{m["short"]}</p>
        <a class="more" href="{m["page"]}">View details →</a>
      </article>''' for m in M)

LD = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Milabi Trading PLC", "alternateName": AMHARIC,
      "description": "Construction machinery rental with operators: excavators, loaders, dump trucks, graders, rollers and pickups, all over Ethiopia.",
      "telephone": PHONES[0][1], "email": EMAIL, "url": SITE + "/", "logo": SITE + "/images/logo.png",
      "address": {"@type": "PostalAddress", "streetAddress": f"{ADDRESS_1}, Bole, Atlas", "addressLocality": "Addis Ababa", "addressCountry": "ET"},
      "areaServed": "Ethiopia", "openingHours": ["Mo-Fr 08:30-17:00", "Sa 08:30-12:30"]}

# The scene revealed by the scroll animation until real photos are listed in HERO_PHOTOS
def scene_svg():
    """A wide construction scene at golden hour: cream-to-gold sky, the six machines in green on the ground."""
    spots = [('dmp', 70), ('exc', 330), ('ldr', 600), ('grd', 860), ('rol', 1110), ('pck', 1340)]
    machines = ''.join(f'<g transform="translate({x} 540) scale(0.95)">{SVG[k].replace(G, "#FFFFFF")}</g>' for k, x in spots)
    return ('<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6DD"/><stop offset=".55" stop-color="#FFE08A"/><stop offset="1" stop-color="#FDB913"/></linearGradient>'
            '<pattern id="haz" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="20" height="40" fill="#FDB913"/><rect x="20" width="20" height="40" fill="#073D24"/></pattern></defs>'
            '<rect width="1600" height="900" fill="url(#sky)"/>'
            '<circle cx="1220" cy="300" r="150" fill="#FFFFFF" opacity=".35"/><circle cx="1220" cy="300" r="90" fill="#FFFFFF" opacity=".55"/>'
            '<g fill="#E9A916" opacity=".55"><rect x="120" y="330" width="120" height="370"/><rect x="270" y="250" width="90" height="450"/><rect x="390" y="380" width="150" height="320"/>'
            '<rect x="980" y="350" width="110" height="350"/><rect x="1110" y="280" width="80" height="420"/><rect x="1440" y="400" width="120" height="300"/></g>'
            '<path d="M0 700 Q800 610 1600 700 V900 H0Z" fill="#0B5D36"/>'
            '<rect y="700" width="1600" height="18" fill="url(#haz)"/>'
            '<rect y="718" width="1600" height="182" fill="#073D24"/>'
            f'<g color="#0B5D36">{machines}</g></svg>')

if HERO_PHOTOS:
    HERO_SLIDES = ''.join(f'<img class="slide{" on" if i == 0 else ""}" src="{f}" alt="" {"" if i == 0 else "loading=\"lazy\" "}decoding="async">' for i, (f, a) in enumerate(HERO_PHOTOS))
else:
    HERO_SLIDES = scene_svg()

page('index.html', 'Milabi Trading PLC · Construction machinery rental with operators, Ethiopia',
 'Rent excavators, loaders, dump trucks, graders, rollers and pickups from Milabi Trading PLC, Addis Ababa. Expert operators, insured machines, all over Ethiopia.',
 f'''<section class="hero zoom-stage static bg-green" id="zoomStage">
  <div class="zoom-sticky" id="zoomSticky">
    <div class="slides" id="slides" aria-hidden="true">{HERO_SLIDES}</div>
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <div class="eyebrow zoom-fade">{TAGLINE}</div>
        <h1 class="zoom-fade">Move earth.<br><span>On schedule.</span></h1>
        <p class="lead zoom-fade">Excavators, loaders, dump trucks, graders, rollers and pickups for road, building, water and irrigation projects all over Ethiopia. Every machine comes with an expert operator.</p>
        <div class="btns zoom-fade"><a class="btn gold" href="contact.html">Request a machine</a><a class="btn ghost" href="machines.html">See the machines</a></div>
      </div>
      <div class="hero-side zoom-fade">{HERO_SVG}</div>
    </div>
    <div class="zoom-caption" id="zoomCaption" aria-hidden="true"><div class="wrap"><p>Right machines.<br><span>Expert operators.</span></p></div></div>
  </div>
  <div class="zoom-runway"></div>
</section>
<div class="stripe" aria-hidden="true"></div>

<div class="wrap">
  <div class="facts">
    <div><b>10+ years</b><span class="label">Operator experience</span></div>
    <div><b>Grade 1</b><span class="label">Rental licence</span></div>
    <div><b>2008 E.C.</b><span class="label">Founded</span></div>
  </div>
</div>

<section class="section bg-soft">
  <div class="wrap">
    {sec_head("Our machines", "Six machines in three groups: earthmoving, road building and transport. Every one comes with an expert operator.", ("machines.html", "See all machines →"))}
    <div class="grid-3 hair">
{cards}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="stack">
      <h2>Machines with operators</h2>
      <p class="lead muted">Every machine comes with a skilled, disciplined operator. Pickups are the one exception: rent them with or without a driver.</p>
      <a class="more" href="how-hiring-works.html">How hiring works →</a>
    </div>
    <div class="grid-2">
      <article class="pill-card featured"><div class="label">Billing</div><h3>Hour, day or trip</h3><p class="muted">Charged per hour, per day or per trip, depending on the machine and the job.</p></article>
      <article class="pill-card"><div class="label">Your contract</div><h3>Agreed in writing</h3><p class="muted">Working hours, fuel, transport and payment are set in a contract for each project.</p></article>
    </div>
  </div>
</section>

<section class="section bg-deep">
  <div class="wrap">
    {sec_head("Why contractors call Milabi", "What our customers on road, building, water and irrigation projects count on.")}
    <div class="values">
      <div><h3>Right machines</h3><p>Insured machines for every stage of earthworks and road building, from digging and hauling to grading and compaction.</p></div>
      <div><h3>Expert operators</h3><p>Skilled, disciplined operators with more than 10 years of experience, ready to work long hours, including at night.</p></div>
      <div><h3>Building the future</h3><p>Zero tolerance for downtime: a machine that breaks down is repaired immediately or replaced.</p></div>
    </div>
    <p class="pull">“We understand our clients pay us when their clients pay them. So we work together to deliver.”</p>
  </div>
</section>

<section class="bg-gold">
  <div class="wrap split section tight">
    <div><h2>Milabi Trading</h2></div>
    <div class="stack"><p class="lead">Machinery and spare-parts sales are coming to Milabi. Rental customers hear first.</p><div><a class="btn" href="trading.html">Find out more</a></div></div>
  </div>
</section>

{cta("Need a machine on site?", f"Call {PHONES[1][0]} or send a quote request with the machine, the site and the dates.", ("contact.html", "Get a quote"), (f"tel:{PHONES[1][1]}", "Call us"))}''',
 extra='\n<script src="js/hero.js" defer></script>\n<script type="application/ld+json">\n' + json.dumps(LD, ensure_ascii=False) + '\n</script>')

# ------------------------------------------------------------------ machines
chips = '\n'.join([f'      <button class="chip" type="button" data-filter="all" aria-pressed="true">All machines</button>'] +
                  [f'      <button class="chip" type="button" data-filter="{g}" data-grp="{g}" aria-pressed="false">{n}</button>' for g, n in GROUPS.items()])
arts = '\n'.join(f'''      <article class="machine" data-kind="{m["grp"]}" data-grp="{m["grp"]}">
        <div class="machine-art">{svg(m["k"])}</div>
        <div class="machine-body">
          <div class="machine-top">{grp_badge(m["grp"])}<span class="label">{m["cls"]} · {m["op"].lower()}</span></div><h2>{m["name"]}</h2>
          <p class="muted">{m["intro"]}</p>
          <dl class="spec">{''.join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in m["spec"][1:])}</dl>
          <div class="btns"><a class="btn" href="{m["page"]}">View details</a><a class="btn line" href="contact.html?machine={m["q"].replace(" ", "%20")}">Get a quote</a></div>
        </div>
      </article>''' for m in M)
rows = '\n'.join(f'          <tr><td>{m["one"]}</td><td>{grp_badge(m["grp"])}</td><td>{m["size"]}</td><td>{m["best"]}</td><td>{m["op"]}</td></tr>' for m in M)
page('machines.html', 'Machines for hire · Milabi Trading PLC',
 'Excavators, loaders, dump trucks, graders, rollers and pickups for hire with expert operators, all over Ethiopia.',
 page_head('Machines', 'Our machines', 'Six types of machine for earthworks, roads and building sites. All insured, all with expert operators. Hire one machine or a matched set for the whole job.') + f'''
<section class="section tight">
  <div class="wrap">
    <div class="chips" role="group" aria-label="Filter machines">
{chips}
    </div>
    <div class="stack" style="gap: 24px">
{arts}
    </div>
    <p class="note">Sizes are typical for each class of machine. Ask us for the exact machine available for your job.</p>
  </div>
</section>

<section class="section tight bg-soft">
  <div class="wrap">
    {sec_head("Compare at a glance", "Typical sizes for each class of machine. Ask us for the exact machine available for your job.")}
    <div class="table-box">
      <table class="data">
        <thead><tr><th>Machine</th><th>Group</th><th>Typical size</th><th>Best for</th><th>Operator</th></tr></thead>
        <tbody>
{rows}
        </tbody>
      </table>
    </div>
  </div>
</section>

{cta("Not sure which machine you need?", "Tell us the job and the site. We will suggest the right machine, or a set of machines, and send a quote.", ("contact.html", "Describe your job"), ("how-hiring-works.html", "How hiring works"))}''')

# ------------------------------------------------------------------ machine detail pages
RELATED = {'exc': ['dmp', 'ldr'], 'ldr': ['dmp', 'exc'], 'dmp': ['exc', 'ldr'], 'grd': ['rol', 'dmp'], 'rol': ['grd', 'dmp'], 'pck': ['exc', 'grd']}
REL_TXT = {'exc': 'Dig trenches, foundations and canals.', 'ldr': 'Load trucks and move stockpiles faster.', 'dmp': 'Haul away what the machines dig.',
           'grd': 'Shape and level the road bed.', 'rol': 'Compact each layer behind the grader.', 'pck': 'Move staff and tools around site.'}
BY = {m['k']: m for m in M}
for m in M:
    pck = m['k'] == 'pck'
    billing = 'Per day or per month' if pck else ('Per trip or per day' if m['k'] == 'dmp' else 'Per hour or per day')
    terms = [('Operator', 'With or without a driver' if pck else 'Included, 10+ years of experience'),
             ('Billing', billing),
             ('Fuel and transport', 'Agreed in your contract'),
             ('Insurance', 'All machines insured'),
             ('Breakdowns', 'Repaired immediately, or the machine is replaced')]
    if pck:
        terms[1] = ('Billing', 'Agreed in your contract')
    included = (['Driver, if you want one', 'Insured vehicle', 'Replacement if it breaks down', 'Terms set in your contract'] if pck else
                ['Expert operator with 10+ years of experience', 'Insured machine', 'Immediate repair or a replacement machine', 'Long hours, including night work', 'Terms set in your contract'])
    rel = ''.join(f'<a class="related" data-grp="{BY[r]["grp"]}" href="{BY[r]["page"]}">{svg(r)}<span><b>{BY[r]["name"]}</b><span class="muted">{REL_TXT[r]}</span></span></a>' for r in RELATED[m['k']])
    page(m['page'], f'{m["one"]} hire with operator · Milabi Trading PLC' if not pck else 'Pickup hire · Milabi Trading PLC',
     ('Hire a pickup truck from Milabi Trading PLC, with or without a driver, for moving site staff, tools and small loads.' if pck else f'Hire a {m["cls"].lower()} from Milabi Trading PLC. {m["intro"]}'),
     f'''<section class="section tight" style="padding-top: 32px">
  <div class="wrap">
    <div class="crumbs-dark"><a href="index.html">Home</a> / <a href="machines.html">Machines</a> / {m["one"]}</div>
    <div class="detail">
      <div class="art" data-grp="{m["grp"]}">{svg(m["k"])}</div>
      <div class="stack" style="gap: 22px">
        <div><div class="machine-top">{grp_badge(m["grp"])}<span class="label">{m["cls"]} · {m["op"].lower()}</span></div><h1 style="font-size: clamp(52px, 6vw, 84px); margin-top: 12px">{m["one"]} hire</h1></div>
        <p class="muted" style="font-size: 17px">{m["intro"]}</p>
        <div class="rate-box">
          <table class="kv"><tbody>{''.join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in terms)}</tbody></table>
          <p class="muted" style="font-size: 13px">Every hire is quoted for your project and confirmed in a written contract.</p>
          <div class="btns"><a class="btn gold" href="contact.html?machine={m["q"].replace(" ", "%20")}" style="flex: 1 1 200px">Request {"a pickup" if pck else "this machine"}</a><a class="btn line" href="tel:{PHONES[1][1]}" style="flex: 1 1 160px">Call {PHONES[1][0]}</a></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section tight bg-soft">
  <div class="wrap grid-3 lists">
    <div><h2>Typical size</h2><table class="kv"><tbody>{''.join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in m["spec"])}</tbody></table></div>
    <div><h2>Good for</h2><ul>{''.join(f"<li>{g}</li>" for g in m["good"])}</ul></div>
    <div><h2>Included</h2><ul>{''.join(f"<li>{g}</li>" for g in included)}</ul></div>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <h2 style="margin-bottom: 28px">Often hired together</h2>
    <div class="grid-2">{rel}</div>
  </div>
</section>''')

# ------------------------------------------------------------------ how hiring works
page('how-hiring-works.html', 'How hiring works · Milabi Trading PLC',
 'How to hire construction machinery with an operator from Milabi Trading PLC: request, contract, delivery and work, all over Ethiopia.',
 page_head('How hiring works', 'How hiring works', 'From your first call to the machine working on site: what happens and what is included.') + f'''
<section class="section">
  <div class="wrap">
    {sec_head("Four steps", "From your first call to the machine working on your site.")}
    <ol class="steps">
      <li><h3>Request</h3><p>Call us or send the quote form with the machine, the site location and how long you need it.</p></li>
      <li><h3>Contract</h3><p>We agree the rate, working hours, fuel, transport and payment, and put them in a written contract.</p></li>
      <li><h3>Mobilise</h3><p>The machine and its operator travel to your site, anywhere in Ethiopia.</p></li>
      <li><h3>Work</h3><p>Our operator works to your schedule. If a machine breaks down, it is repaired immediately or replaced.</p></li>
    </ol>
  </div>
</section>

<section class="section tight bg-soft">
  <div class="wrap">
    {sec_head("What every hire includes", "Machines always come with an operator. Pickups can come with or without a driver.")}
    <div class="table-box">
      <table class="data">
        <thead><tr><th>Item</th><th>Machines</th><th>Pickups</th></tr></thead>
        <tbody>
          <tr><td>Operator or driver</td><td>Always included</td><td>With or without a driver</td></tr>
          <tr><td>Insurance</td><td>Yes, all machines</td><td>Yes</td></tr>
          <tr><td>Breakdowns</td><td>Repaired immediately or replaced</td><td>Repaired immediately or replaced</td></tr>
          <tr><td>Billing</td><td>Per hour, per day or per trip</td><td>Agreed in your contract</td></tr>
          <tr><td>Fuel, transport and working hours</td><td>Agreed in your contract</td><td>Agreed in your contract</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {sec_head("How we work", "The standards every Milabi operator and machine works to.")}
    <div class="grid-3">
      <div class="tile"><div class="label">Operators</div><p>Skilled and disciplined, with more than 10 years of experience</p></div>
      <div class="tile"><div class="label">Working hours</div><p>Long hours, including night work, when your project needs it</p></div>
      <div class="tile"><div class="label">Downtime</div><p>Zero tolerance: repaired immediately, otherwise replaced</p></div>
      <div class="tile"><div class="label">Billing</div><p>Per hour, per day or per trip, depending on the machine</p></div>
      <div class="tile"><div class="label">Contract</div><p>Fuel, transport, payment and site needs agreed for each project</p></div>
      <div class="tile"><div class="label">Insurance</div><p>Every machine we rent out is insured</p></div>
    </div>
  </div>
</section>

<section class="section bg-deep">
  <div class="wrap split" style="align-items: start">
    <div class="stack"><h2>Where we work</h2></div>
    <div class="stack" style="gap: 14px"><p style="font-size: 17px; color: var(--on-dark)">All over Ethiopia. Our machines and operators have worked for contractors, road authorities and water and irrigation projects across the country.</p><p style="font-size: 17px; color: var(--on-dark)">What your site needs to provide depends on the project and its location. We agree it with you before the machine leaves.</p></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {sec_head("Questions before you book", "Short answers to what customers ask us most often.")}
    <div class="faq">
      <details><summary>Can I rent a machine without an operator?</summary><p>No. Every machine comes with one of our operators, so it is run and looked after properly. Pickups are the exception: you can rent them with or without a driver.</p></details>
      <details><summary>How do you charge?</summary><p>Per hour, per day or per trip, depending on the machine and the job. The rate, fuel, transport and working hours are agreed in a written contract.</p></details>
      <details><summary>What happens if a machine breaks down?</summary><p>It is repaired immediately. If it cannot be fixed quickly, we replace it with another machine.</p></details>
      <details><summary>Are the machines insured?</summary><p>Yes. All our machines are insured.</p></details>
      <details><summary>Can operators work long hours or at night?</summary><p>Yes. Our operators are ready to work long hours, including night shifts, when the project needs it. Agree the hours in your contract.</p></details>
      <details><summary>Where can you send machines?</summary><p>Anywhere in Ethiopia.</p></details>
      <details><summary>What licences do you hold?</summary><p>Milabi holds a Grade 1 construction machinery rental licence.</p></details>
    </div>
  </div>
</section>

{cta("Ready to book?", f"Call {PHONES[0][0]} or send the machine, site and dates through the quote form.", ("contact.html", "Get a quote"), ("machines.html", "See the machines"), top=False)}''')

# ------------------------------------------------------------------ about
page('about.html', 'About Milabi Trading PLC · Construction machinery rental',
 'Milabi Trading PLC rents construction machinery with expert operators all over Ethiopia. Grade 1 rental licence.',
 page_head('About', 'About Milabi', 'Milabi Trading PLC rents construction machinery with expert operators to contractors all over Ethiopia. Soon we will also trade in machinery and spare parts.') + f'''
<section class="section">
  <div class="wrap split">
    <div class="stack" style="gap: 18px">
      <h2>Our story</h2>
      <p style="font-size: 17px">Construction is the backbone of infrastructure development. Milabi Trading PLC was founded in 2008 E.C. to give the people building Ethiopia's roads, water systems and buildings the machines and operators they need.</p>
      <p style="font-size: 17px">Our customers include private and state-owned construction companies, road authorities, water and irrigation contractors and private individuals, on projects all over Ethiopia.</p>
      <p style="font-size: 17px">We understand our clients pay us when their clients pay them. So we work together with them to deliver.</p>
    </div>
    <div class="art" data-grp="earth">{svg("exc")}</div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    {sec_head("What makes us different", "Three things our customers tell us they value most.")}
    <div class="grid-3">
      <div class="card plain"><h3 style="color: var(--accent)">Expert operators</h3><p class="muted">Skilled, disciplined operators and mechanics with more than 10 years of experience.</p></div>
      <div class="card plain"><h3 style="color: var(--accent)">Zero downtime</h3><p class="muted">Zero tolerance for downtime. A machine that breaks down is repaired immediately or replaced.</p></div>
      <div class="card plain"><h3 style="color: var(--accent)">Always ready</h3><p class="muted">Ready to deliver and perform at all times, working long hours, including at night.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split" style="align-items: start">
    <div class="stack"><h2>Licences</h2><p class="muted" style="font-size: 17px">Copies are available to customers on request.</p></div>
    <div class="stack" style="gap: 14px">
      <div class="licence main"><div><b>Rental licence · Grade 1</b><span class="label">Construction machinery rental</span></div><span class="badge gold">Grade 1</span></div>
    </div>
  </div>
</section>

{cta("Work with Milabi", "Tell us about your project and we will match the machines and operators to the job.")}''')

# ------------------------------------------------------------------ trading
t = open('trading.html', encoding='utf-8').read()
body = t[t.index('<main id="main">') + len('<main id="main">'):t.index('</main>')]
body = body.replace('<p>Rental is open now. Excavators, wheel loaders and dump trucks by the day, week or month.</p>',
                    '<p>Rental is open now: excavators, loaders, dump trucks, graders, rollers and pickups, with expert operators.</p>')
body = body.replace('New and used excavators, loaders and trucks, including ex-rental units we have serviced ourselves.',
                    'New and used excavators, loaders, trucks and road machines, including ex-rental units we have serviced ourselves.')
body = body.replace(' style="background: #ffffff; color: #14231B; padding: 28px" novalidate>', ' novalidate>').replace('<form class="form" data-form="Trading sign-up"', '<form class="form signup-form" data-form="Trading sign-up"')
body = body.replace(' / Trading · Opening after April 2027</div>', ' / Trading</div>')
body = body.replace('<h2 style="margin-bottom: 36px">What we will offer</h2>', sec_head("What we will offer", "Machinery and parts from a company that runs and services them every day."))
page('trading.html', 'Milabi Trading · Machinery and spare parts',
 'Milabi Trading PLC is opening a construction machinery and spare-parts trading division. Sign up to hear first.', body)

# ------------------------------------------------------------------ contact
opts = ''.join(f'<option value="{m["q"]}">{m["q"]}</option>' for m in M) + '<option value="More than one machine">More than one machine</option><option value="Not sure yet">Not sure yet</option>'
page('contact.html', 'Get a quote · Milabi Trading PLC',
 'Request a quote for machinery hire from Milabi Trading PLC. Call, WhatsApp, email or send the form. Office in Bole, Addis Ababa.',
 page_head('Contact', 'Get a quote', 'Call us, message us on WhatsApp, or send the machine, site and dates with the form below.') + f'''
<section class="section tight" style="padding-bottom: 32px">
  <div class="wrap grid-4">
    <div class="method"><div class="label">Phone</div><p>{phones_html()}</p></div>
    <div class="method"><div class="label">WhatsApp</div><p>{"<br>".join(f'<a href="https://wa.me/{n}" target="_blank" rel="noopener">{d}</a>' for d, n in WHATSAPP)}</p></div>
    <div class="method"><div class="label">Email</div><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div class="method"><div class="label">Office</div><p style="font-size: 16px">{ADDRESS_1}<br>{ADDRESS_2}</p></div>
  </div>
</section>

<section class="section tight" style="padding-top: 24px">
  <div class="wrap detail contact-layout">
    <form class="form quote-form" data-form="Quote request" data-ok="Thank you. Your request has been sent. We will contact you within one working day." novalidate>
      <h2 style="font-size: 44px">Quote request</h2>
      <div class="row">
        <label for="q-name">Name<input id="q-name" name="name" required autocomplete="name"></label>
        <label for="q-company">Company<input id="q-company" name="company" autocomplete="organization"></label>
        <label for="q-phone">Phone<input id="q-phone" name="phone" type="tel" required autocomplete="tel" placeholder="0911 234 567"></label>
        <label for="q-email">Email<input id="q-email" name="email" type="email" autocomplete="email" placeholder="you@company.com"></label>
        <label for="q-machine">Machine<select id="q-machine" name="machine">{opts}</select></label>
        <label for="q-qty">How many<input id="q-qty" name="quantity" type="number" min="1" value="1"></label>
        <label for="q-site">Site location<input id="q-site" name="site" placeholder="Town or region"></label>
        <label for="q-start">Start date<input id="q-start" name="start_date" placeholder="e.g. 24 December or ታኅሣሥ 15"></label>
        <label for="q-dur">How long<input id="q-dur" name="duration" placeholder="3 weeks"></label>
        <label for="q-bill">Billing<select id="q-bill" name="billing"><option value="Not sure yet">Not sure yet</option><option value="Per hour">Per hour</option><option value="Per day">Per day</option><option value="Per trip">Per trip</option></select></label>
      </div>
      <label for="q-notes">About the job<textarea id="q-notes" name="details" placeholder="Type of work, working hours, site access. For pickups, say if you need a driver."></textarea></label>
      <div class="btns" style="align-items: center"><button class="btn gold" type="submit">Send quote request</button><span class="muted" style="font-size: 13px">We reply within one working day.</span></div>
      <p class="form-msg" role="status" hidden></p>
    </form>

    <aside class="stack" style="gap: 20px">
      <div class="info-box">
        <h3>Office</h3>
        <div><div class="k">Address</div><p>{ADDRESS_1}<br>{ADDRESS_2}</p></div>
        <div><div class="k">Opening hours</div><p>{"<br>".join(f"{d}: {h}" for d, h in HOURS)}<br><span style="color: #9FC4AF; font-size: 14px">2:30–11:00 and 2:30–6:30 Ethiopian time</span></p></div>
        <div><div class="k">Phone</div><p>{phones_html()}</p></div>
        <a class="btn gold" href="{MAPS}" target="_blank" rel="noopener">Open in Google Maps</a>
      </div>
    </aside>
  </div>
</section>

<section class="section tight bg-soft">
  <div class="wrap grid-3">
    <div><h3 style="font-size: 26px; color: var(--accent); margin-bottom: 6px">What happens next</h3><p class="muted">We contact you to confirm the details, then agree the rate and terms in a written contract.</p></div>
    <div><h3 style="font-size: 26px; color: var(--accent); margin-bottom: 6px">Not sure what you need?</h3><p class="muted">Pick "Not sure yet" and describe the job. We will suggest the right machines.</p></div>
    <div><h3 style="font-size: 26px; color: var(--accent); margin-bottom: 6px">How hiring works</h3><p class="muted">Operators, billing, insurance and breakdowns are explained on <a href="how-hiring-works.html">How hiring works</a>.</p></div>
  </div>
</section>''')

# ------------------------------------------------------------------ sitemap
urls = ['', 'machines.html'] + [m['page'] for m in M] + ['how-hiring-works.html', 'about.html', 'trading.html', 'contact.html']
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}/{u}</loc></url>\n' for u in urls) + '</urlset>\n')

# ------------------------------------------------------------------ css additions
css = open('css/style.css', encoding='utf-8').read()
add = '''
/* Illustration window colour follows the panel behind it */
.win { fill: var(--win, #FFFFFF); }
.art { --win: var(--green); }
.machine-art { --win: var(--soft); }
.pull { margin-top: 48px; max-width: 760px; font-family: var(--display); font-stretch: 80%; font-size: clamp(22px, 2.6vw, 30px); font-weight: 700; line-height: 1.25; color: var(--gold); }
'''
if '.win {' not in css:
    css += add
open('css/style.css', 'w', encoding='utf-8').write(css)
print('built', len(urls), 'pages')

# ------------------------------------------------------------------ Amharic pages (am/)
import re, html as H
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from am import AM

AM_FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Ethiopic:wght@400..900&family=Noto+Serif+Ethiopic:wght@600..800&display=swap">'
missing = set()

def tr(text):
    """Translate one text node or attribute value, keeping its surrounding spaces."""
    raw = H.unescape(text)
    key = ' '.join(raw.split())
    if not key:
        return text
    if key in AM:
        lead = raw[:len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return lead + H.escape(AM[key], quote=False) + trail
    if re.fullmatch(r'[\s\d+·/–—\-:.,%()&;@×≈³m]*|\+251.*|.*@.*|[\u1200-\u137F].*|https?:.*', key):
        return text
    missing.add(key)
    return text

def to_am(src):
    out = []
    # leave scripts and styles alone
    for part in re.split(r'(<script.*?</script>|<style.*?</style>)', src, flags=re.S):
        if part.startswith('<script') or part.startswith('<style'):
            out.append(part); continue
        part = re.sub(r'>([^<]+)<', lambda m: '>' + tr(m.group(1)) + '<', part)
        part = re.sub(r'\b(alt|aria-label|placeholder|data-ok|title)="([^"]*)"',
                      lambda m: f'{m.group(1)}="{H.escape(H.unescape(tr(m.group(2))), quote=True)}"', part)
        part = re.sub(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)"',
                      lambda m: m.group(1) + H.escape(H.unescape(tr(m.group(2))), quote=True) + '"', part)
        out.append(part)
    s = ''.join(out)
    s = s.replace('<html lang="en">', '<html lang="am">')
    s = re.sub(r'(<link rel="canonical" href="|<meta property="og:url" content=")' + re.escape(SITE) + '/', r'\1' + SITE + '/am/', s)
    s = re.sub(r'\b(href|src|content)="((?:css|js|images)/[^"]*)"', r'\1="../\2"', s)
    s = s.replace('<link rel="stylesheet" href="../css/style.css">', AM_FONT + '\n<link rel="stylesheet" href="../css/style.css">')
    s = re.sub(r'<a class="lang-switch" href="am/([^"]*)" lang="am" hreflang="am">[^<]*</a>',
               r'<a class="lang-switch" href="../\1" lang="en" hreflang="en">English</a>', s)
    return s

os.makedirs('am', exist_ok=True)
for f in sorted(os.listdir('.')):
    if f.endswith('.html') and f != '404.html':
        open(os.path.join('am', f), 'w', encoding='utf-8').write(to_am(open(f, encoding='utf-8').read()))
if missing:
    print('MISSING AMHARIC for', len(missing), 'strings:')
    for m in sorted(missing): print('  ', repr(m))
else:
    print('Amharic pages written to am/')

# sitemap with both languages
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}/{p}{u}</loc></url>\n' for p in ('', 'am/') for u in urls) + '</urlset>\n')

# ------------------------------------------------------------------ 404 page (English and Amharic on one page)
page('404.html', 'Page not found · Milabi Trading PLC', 'This page does not exist on the Milabi Trading PLC website.', f'''<section class="page-head bg-green">
  <div class="wrap">
    <div class="crumbs">404</div>
    <h1>Page not found</h1>
    <p class="lead">The page you are looking for does not exist or has moved.</p>
    <p class="lead" lang="am" style="font-family: 'Noto Sans Ethiopic', 'Nyala', sans-serif">የሚፈልጉት ገጽ የለም ወይም ተዛውሯል።</p>
    <div class="btns" style="margin-top: 24px"><a class="btn gold" href="index.html">Home page</a><a class="btn ghost" href="machines.html">See the machines</a><a class="btn ghost" href="am/index.html" lang="am">ወደ መነሻ ገጽ</a></div>
  </div>
</section>
<div class="stripe thin" aria-hidden="true"></div>
{cta("Need a machine on site?", f"Call {PHONES[1][0]} or send a quote request.", ("contact.html", "Get a quote"), (f"tel:{PHONES[1][1]}", "Call us"))}''')
nf = open('404.html', encoding='utf-8').read()
nf = re.sub(r'\b(href|src)="(?!https?:|tel:|mailto:|#|/)([^"]+)"', r'\1="/\2"', nf)
nf = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', '', nf)
nf = nf.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"')
nf = nf.replace('<link rel="stylesheet" href="/css/style.css">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Ethiopic:wght@400..700&display=swap">\n<link rel="stylesheet" href="/css/style.css">')
nf = re.sub(r'\s*<a class="lang-switch"[^>]*>[^<]*</a>', '', nf)
open('404.html', 'w', encoding='utf-8').write(nf)
print('404 page written')
