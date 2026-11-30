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

# ------------------------------------------------------------------ illustrations
G = '#FDB913'
SVG = {
 'exc': f'<g fill="currentColor"><rect x="18" y="118" width="134" height="24" rx="12"/><rect x="34" y="108" width="102" height="12"/><path d="M26 66h84v42H26z"/><path d="M86 40h30v34H86z"/><rect class="win" x="92" y="46" width="18" height="16"/><path d="M104 78 L152 24 L166 32 L118 88Z"/><path d="M152 24 L214 62 L206 74 L148 38Z"/><path d="M206 64 L234 84 L220 114 L196 102Z" fill="{G}"/></g>',
 'ldr': f'<g fill="currentColor"><circle cx="66" cy="118" r="24"/><circle cx="170" cy="118" r="24"/><path d="M40 70h150v40H40z"/><path d="M110 30h46v44h-46z"/><rect class="win" x="118" y="38" width="30" height="20"/><path d="M186 76 L226 60 L232 70 L192 88Z"/><path d="M220 52 L254 52 L250 100 L222 100Z" fill="{G}"/></g>',
 'dmp': f'<g fill="currentColor"><circle cx="58" cy="122" r="20"/><circle cx="168" cy="122" r="20"/><circle cx="212" cy="122" r="20"/><path d="M22 60h52v52H22z"/><rect class="win" x="30" y="68" width="30" height="18"/><path d="M84 48h160l-12 64H84z" fill="{G}"/><rect x="22" y="104" width="222" height="10"/></g>',
 'grd': f'<g fill="currentColor"><circle cx="40" cy="122" r="18"/><circle cx="180" cy="122" r="18"/><circle cx="222" cy="122" r="18"/><path d="M22 84h34v26H22z"/><path d="M30 90h132v12H30z"/><path d="M150 46h42v58h-42z"/><rect class="win" x="158" y="54" width="26" height="22"/><path d="M190 72h52v34h-52z"/><rect x="158" y="102" width="84" height="8"/><path d="M110 102h8v8h-8z"/><path d="M84 108h66l-8 18H92z" fill="{G}"/></g>',
 'rol': f'<g fill="currentColor"><circle cx="62" cy="110" r="32" fill="{G}"/><path d="M22 70h82v12H22z"/><path d="M22 70h10v42H22z"/><path d="M94 70h10v42H94z"/><path d="M104 78h110v38H104z"/><circle cx="184" cy="120" r="22"/><circle class="win" cx="184" cy="120" r="8"/><path d="M132 36h46v44h-46z"/><rect class="win" x="140" y="44" width="30" height="18"/><rect x="126" y="30" width="58" height="8"/></g>',
 'pck': f'<g fill="currentColor"><path d="M16 90h228v24H16z"/><path d="M20 74h58v18H20z"/><path d="M70 92 L94 52 H164 V92Z"/><path class="win" d="M98 60 L82 86 H124 V60Z"/><rect class="win" x="130" y="60" width="28" height="26"/><path d="M164 70h80v22h-80z" fill="{G}"/><circle cx="62" cy="118" r="20"/><circle class="win" cx="62" cy="118" r="7"/><circle cx="200" cy="118" r="20"/><circle class="win" cx="200" cy="118" r="7"/></g>',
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
cards = '\n'.join(f'''      <article class="card">
        {svg(m["k"])}
        <div><div class="label">{m["cls"]}</div><h3>{m["name"]}</h3></div>
        <p class="muted">{m["short"]}</p>
        <a class="more" href="{m["page"]}">View details →</a>
      </article>''' for m in M)

LD = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Milabi Trading PLC", "alternateName": AMHARIC,
      "description": "Construction machinery rental with operators: excavators, loaders, dump trucks, graders, rollers and pickups, all over Ethiopia.",
      "telephone": PHONES[0][1], "email": EMAIL, "url": SITE + "/", "logo": SITE + "/images/logo.png",
      "address": {"@type": "PostalAddress", "streetAddress": f"{ADDRESS_1}, Bole, Atlas", "addressLocality": "Addis Ababa", "addressCountry": "ET"},
      "areaServed": "Ethiopia", "openingHours": ["Mo-Fr 08:30-17:00", "Sa 08:30-12:30"]}

page('index.html', 'Milabi Trading PLC · Construction machinery rental with operators, Ethiopia',
 'Rent excavators, loaders, dump trucks, graders, rollers and pickups from Milabi Trading PLC, Addis Ababa. Expert operators, insured machines, all over Ethiopia.',
 f'''<section class="hero bg-green">
  <div class="wrap split">
    <div class="hero-copy">
      <div class="eyebrow">{TAGLINE}</div>
      <h1>Move earth.<br><span>On schedule.</span></h1>
      <p class="lead">Excavators, loaders, dump trucks, graders, rollers and pickups for road, building, water and irrigation projects all over Ethiopia. Every machine comes with an expert operator.</p>
      <div class="btns"><a class="btn gold" href="contact.html">Request a machine</a><a class="btn ghost" href="machines.html">See the machines</a></div>
    </div>
    <svg class="hero-art" viewBox="0 0 260 150" role="img" aria-label="Excavator illustration"><g fill="currentColor"><rect x="18" y="118" width="134" height="24" rx="12"/><rect x="34" y="108" width="102" height="12"/><path d="M26 66h84v42H26z"/><path d="M86 40h30v34H86z" opacity=".85"/><rect x="92" y="46" width="18" height="16" fill="#0B5D36"/><g class="arm"><path d="M104 78 L152 24 L166 32 L118 88Z"/><path d="M152 24 L214 62 L206 74 L148 38Z"/><path d="M206 64 L234 84 L220 114 L196 102Z"/></g></g></svg>
  </div>
</section>
<div class="stripe" aria-hidden="true"></div>

<div class="wrap">
  <div class="facts">
    <div><b>10+ years</b><span class="label">Operator experience</span></div>
    <div><b>Grade 1</b><span class="label">Rental licence</span></div>
    <div><b>Grade 5</b><span class="label">Construction licence</span></div>
    <div><b>2008 E.C.</b><span class="label">Founded</span></div>
  </div>
</div>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><h2>Our machines</h2><a class="more" href="machines.html">See all machines →</a></div>
    <div class="grid-3">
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
    <h2 style="margin-bottom: 40px">Why contractors call Milabi</h2>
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
    <div><div class="label" style="color: #14231B">Coming after April 2027</div><h2>Milabi Trading</h2></div>
    <div class="stack"><p class="lead">Machinery and spare-parts sales are coming to Milabi. Rental customers hear first.</p><div><a class="btn" href="trading.html">Find out more</a></div></div>
  </div>
</section>

{cta("Need a machine on site?", f"Call {PHONES[1][0]} or send a quote request with the machine, the site and the dates.", ("contact.html", "Get a quote"), (f"tel:{PHONES[1][1]}", "Call us"))}''',
 extra='\n<script type="application/ld+json">\n' + json.dumps(LD, ensure_ascii=False) + '\n</script>')

# ------------------------------------------------------------------ machines
chips = '\n'.join([f'      <button class="chip" type="button" data-filter="all" aria-pressed="true">All machines</button>'] +
                  [f'      <button class="chip" type="button" data-filter="{m["k"]}" aria-pressed="false">{m["name"]}</button>' for m in M])
arts = '\n'.join(f'''      <article class="machine" data-kind="{m["k"]}">
        <div class="machine-art">{svg(m["k"])}</div>
        <div class="machine-body">
          <div><div class="label">{m["cls"]} · {m["op"].lower()}</div><h2>{m["name"]}</h2></div>
          <p class="muted">{m["intro"]}</p>
          <dl class="spec">{''.join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in m["spec"][1:])}</dl>
          <div class="btns"><a class="btn" href="{m["page"]}">View details</a><a class="btn line" href="contact.html?machine={m["q"].replace(" ", "%20")}">Get a quote</a></div>
        </div>
      </article>''' for m in M)
rows = '\n'.join(f'          <tr><td>{m["one"]}</td><td>{m["size"]}</td><td>{m["best"]}</td><td>{m["op"]}</td></tr>' for m in M)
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
    <h2 style="margin-bottom: 28px">Compare at a glance</h2>
    <div class="table-box">
      <table class="data">
        <thead><tr><th>Machine</th><th>Typical size</th><th>Best for</th><th>Operator</th></tr></thead>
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
    rel = ''.join(f'<a class="related" href="{BY[r]["page"]}">{svg(r)}<span><b>{BY[r]["name"]}</b><span class="muted">{REL_TXT[r]}</span></span></a>' for r in RELATED[m['k']])
    page(m['page'], f'{m["one"]} hire with operator · Milabi Trading PLC' if not pck else 'Pickup hire · Milabi Trading PLC',
     ('Hire a pickup truck from Milabi Trading PLC, with or without a driver, for moving site staff, tools and small loads.' if pck else f'Hire a {m["cls"].lower()} from Milabi Trading PLC. {m["intro"]}'),
     f'''<section class="section tight" style="padding-top: 32px">
  <div class="wrap">
    <div class="crumbs-dark"><a href="index.html">Home</a> / <a href="machines.html">Machines</a> / {m["one"]}</div>
    <div class="detail">
      <div class="art">{svg(m["k"])}</div>
      <div class="stack" style="gap: 22px">
        <div><div class="label">{m["cls"]} · {m["op"].lower()}</div><h1 style="color: #0B5D36; font-size: clamp(52px, 6vw, 84px); margin-top: 8px">{m["one"]} hire</h1></div>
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
    <h2 style="margin-bottom: 36px">Four steps</h2>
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
    <h2 style="margin-bottom: 28px">What every hire includes</h2>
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
    <h2 style="margin-bottom: 28px">How we work</h2>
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
    <div class="stack" style="gap: 14px"><p style="font-size: 17px; color: #D6E7DD">All over Ethiopia. Our machines and operators have worked for contractors, road authorities and water and irrigation projects across the country.</p><p style="font-size: 17px; color: #D6E7DD">What your site needs to provide depends on the project and its location. We agree it with you before the machine leaves.</p></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2 style="margin-bottom: 24px">Questions before you book</h2>
    <div class="faq">
      <details><summary>Can I rent a machine without an operator?</summary><p>No. Every machine comes with one of our operators, so it is run and looked after properly. Pickups are the exception: you can rent them with or without a driver.</p></details>
      <details><summary>How do you charge?</summary><p>Per hour, per day or per trip, depending on the machine and the job. The rate, fuel, transport and working hours are agreed in a written contract.</p></details>
      <details><summary>What happens if a machine breaks down?</summary><p>It is repaired immediately. If it cannot be fixed quickly, we replace it with another machine.</p></details>
      <details><summary>Are the machines insured?</summary><p>Yes. All our machines are insured.</p></details>
      <details><summary>Can operators work long hours or at night?</summary><p>Yes. Our operators are ready to work long hours, including night shifts, when the project needs it. Agree the hours in your contract.</p></details>
      <details><summary>Where can you send machines?</summary><p>Anywhere in Ethiopia.</p></details>
      <details><summary>What licences do you hold?</summary><p>Milabi holds a Grade 1 rental licence and a Grade 5 construction licence.</p></details>
    </div>
  </div>
</section>

{cta("Ready to book?", f"Call {PHONES[0][0]} or send the machine, site and dates through the quote form.", ("contact.html", "Get a quote"), ("machines.html", "See the machines"), top=False)}''')

# ------------------------------------------------------------------ about
page('about.html', 'About Milabi Trading PLC · Construction machinery rental',
 'Milabi Trading PLC rents construction machinery with expert operators all over Ethiopia. Grade 1 rental licence and Grade 5 construction licence.',
 page_head('About', 'About Milabi', 'Milabi Trading PLC rents construction machinery with expert operators to contractors all over Ethiopia. From 2027 we will also trade in machinery and spare parts.') + f'''
<section class="section">
  <div class="wrap split">
    <div class="stack" style="gap: 18px">
      <h2>Our story</h2>
      <p style="font-size: 17px">Construction is the backbone of infrastructure development. Milabi Trading PLC was founded in 2008 E.C. to give the people building Ethiopia's roads, water systems and buildings the machines and operators they need.</p>
      <p style="font-size: 17px">Our customers include private and state-owned construction companies, road authorities, water and irrigation contractors and private individuals, on projects all over Ethiopia.</p>
      <p style="font-size: 17px">We understand our clients pay us when their clients pay them. So we work together with them to deliver.</p>
    </div>
    <div class="art">{svg("exc")}</div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <h2 style="margin-bottom: 36px">What makes us different</h2>
    <div class="grid-3">
      <div class="card plain" style="border-top: 4px solid #FDB913"><h3 style="color: #0B5D36">Expert operators</h3><p class="muted">Skilled, disciplined operators and mechanics with more than 10 years of experience.</p></div>
      <div class="card plain" style="border-top: 4px solid #FDB913"><h3 style="color: #0B5D36">Zero downtime</h3><p class="muted">Zero tolerance for downtime. A machine that breaks down is repaired immediately or replaced.</p></div>
      <div class="card plain" style="border-top: 4px solid #FDB913"><h3 style="color: #0B5D36">Always ready</h3><p class="muted">Ready to deliver and perform at all times, working long hours, including at night.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split" style="align-items: start">
    <div class="stack"><h2>Licences</h2><p class="muted" style="font-size: 17px">Copies are available to customers on request.</p></div>
    <div class="stack" style="gap: 14px">
      <div class="licence main"><div><b>Rental licence · Grade 1</b><span class="label">Construction machinery rental</span></div><span class="badge gold">Grade 1</span></div>
      <div class="licence"><div><b>Construction licence · Grade 5</b><span class="label">Construction contractor</span></div><span class="badge">Grade 5</span></div>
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
page('trading.html', 'Milabi Trading · Machinery and spare parts from 2027',
 'Milabi Trading PLC is opening a construction machinery and spare-parts trading division after April 2027. Sign up to hear first.', body)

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
    <div><h3 style="font-size: 26px; color: #0B5D36; margin-bottom: 6px">What happens next</h3><p class="muted">We contact you to confirm the details, then agree the rate and terms in a written contract.</p></div>
    <div><h3 style="font-size: 26px; color: #0B5D36; margin-bottom: 6px">Not sure what you need?</h3><p class="muted">Pick "Not sure yet" and describe the job. We will suggest the right machines.</p></div>
    <div><h3 style="font-size: 26px; color: #0B5D36; margin-bottom: 6px">How hiring works</h3><p class="muted">Operators, billing, insurance and breakdowns are explained on <a href="how-hiring-works.html">How hiring works</a>.</p></div>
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

AM_FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Ethiopic:wght@400..900&display=swap">'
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
