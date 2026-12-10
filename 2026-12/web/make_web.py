"""Build the web package (issue.md, issue.html, meta.json) for /newsletter/2026-12/ from build/copy.py (r8).
Copy is r8 verbatim, except the web adaptations listed in WEB_ADAPTATIONS (email-only bits)."""
import importlib.util, json, re, html, pathlib
HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location('cp', HERE.parent / 'build' / 'copy.py'); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
RAW = 'https://raw.githubusercontent.com/ivodraginov-cloud/batchdata-newsletter-assets/main/2026-12/web/images/'
CANON = 'https://batchdata.io/newsletter/2026-12/'
CONTACT = 'https://batchdata.io/contact-us?utm_source=newsletter&utm_medium=web&utm_campaign=bd-newsletter-2026-12&utm_content={}'
PRIVACY = 'https://batchdata.io/privacy-policy'
SUBJECT = 'What we shipped this year (and why it matters to you)'
PREHEADER = 'Parcel Boundaries nationwide, 156M+ permits, Buy Box and Reverse Skip Tracing, plus how our data stacked up in a five-provider test.'
META = {
  "canonical": CANON,
  "slug_requested": "2026-12",
  "title_tag": "December 2026: What we shipped this year | BatchData Newsletter",
  "h1": SUBJECT,
  "meta_description": PREHEADER,
  "og:title": SUBJECT,
  "og:description": PREHEADER,
  "og:type": "article",
  "og:url": CANON,
  "og:image": RAW + "batchdata-hero-parcel-boundaries.jpg",
  "og:image:width": 1200, "og:image:height": 600, "og:image:alt": C.HERO['alt'],
  "twitter:card": "summary_large_image",
  "date_published": "2026-12-14",
  "email_send_date": "2026-12-15",
  "issue_month": "December 2026",
  "archive_hook": PREHEADER,
  "robots": "index, follow",
  "utm_rule": "On-page links: utm_source=newsletter&utm_medium=web&utm_campaign=bd-newsletter-2026-12&utm_content=<same section slug as the email>",
}
def web(u):  # email UTM -> web UTM (spec 1.4: same campaign, utm_medium=web)
    return u.replace('utm_medium=email', 'utm_medium=web')
WEB_ADAPTATIONS = [
  ("Did you know, step 1", C.DYK['steps'][0], C.DYK['steps'][0].replace('Reply to this email', 'Contact us', 1)),
  ("Closing", C.FOOTER['cta'], C.FOOTER['cta'].replace('Reply to this email', 'Contact us', 1)),
]
for _, a, b in WEB_ADAPTATIONS: assert a != b
DYK_STEP1, CLOSE_CTA = WEB_ADAPTATIONS[0][2], WEB_ADAPTATIONS[1][2]
OMITTED = ["Unsubscribe or manage preferences link (email only)",
           "\"" + C.FOOTER['why'] + "\" (email only)",
           "Mailing-address line \"" + C.FOOTER['legal'] + "\" (CAN-SPAM, email only; the site footer already has company details)",
           "Subject line and hidden preheader (used as page title and meta description instead)"]
SIGNUP = {"heading": "Get the BatchData newsletter",
          "body": "Each month, the BatchData team shows what it shipped and what it means for your business.",
          "label": "Work email", "button": "Subscribe",
          "privacy": "We use your email only to send the newsletter. See our privacy policy."}
VIS = C.VIS
def img(fn, w, cls=''):
    src = RAW + fn; base = fn.rsplit('.',1)[0]
    meta = VIS.get(fn) or VIS.get(base + '.png') or (None, None, C.HERO['alt'])
    W, H, alt = (meta[0], meta[1], meta[2]) if len(meta) == 3 else (None, None, meta[-1])
    hh = f' height="{round(w*H/W)}"' if W and H else ''
    return f'<img src="{src}" width="{w}"{hh} alt="{html.escape(alt, quote=True)}" loading="lazy"{cls}>'
def link_cta(text, url, cls='nl-link'):
    return f'<a class="{cls}" href="{html.escape(web(url), quote=True)}">{text} <span aria-hidden="true">&rarr;</span></a>'

# ---------- HTML ----------
H = []
a = H.append
a('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">')
a(f'<title>{html.escape(META["title_tag"])}</title>')
a(f'<meta name="description" content="{html.escape(PREHEADER, quote=True)}">')
a(f'<link rel="canonical" href="{CANON}">\n<meta name="robots" content="index, follow">')
for k in ["og:title","og:description","og:type","og:url","og:image","og:image:width","og:image:height","og:image:alt"]:
    a(f'<meta property="{k}" content="{html.escape(str(META[k]), quote=True)}">')
a('<meta property="og:site_name" content="BatchData">\n<meta name="twitter:card" content="summary_large_image">')
a('<meta property="article:published_time" content="2026-12-14">')
ld = {"@context":"https://schema.org","@type":"Article","headline":SUBJECT,"description":PREHEADER,"datePublished":"2026-12-14",
      "mainEntityOfPage":CANON,"image":META["og:image"],"isPartOf":{"@type":"CollectionPage","name":"The BatchData Newsletter","url":"https://batchdata.io/newsletter"},
      "publisher":{"@type":"Organization","name":"BatchData","url":"https://batchdata.io/"}}
a('<script type="application/ld+json">' + json.dumps(ld) + '</script>')
a('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">')
a('<link rel="stylesheet" href="issue.css">\n</head>\n<body>')
a('<header class="nl-masthead"><div class="nl-wrap"><a class="nl-back" href="https://batchdata.io/newsletter">The BatchData Newsletter</a>'
  '<p class="nl-eyebrow nl-eyebrow--sky">December 2026 · Catch-up</p>'
  f'<h1>{SUBJECT}</h1><p class="nl-date"><time datetime="2026-12-14">December 14, 2026</time></p></div></header>')
a('<main>')
# 1 opening (tint)
a('<section class="nl-band nl-tint" id="opening" aria-labelledby="opening-h"><div class="nl-wrap"><p class="nl-eyebrow" id="opening-h">From the BatchData team</p>')
for p in C.OPENING: a(f'<p>{p}</p>')
a(f'<p class="nl-leadin">{C.OPENING_LEADIN}</p></div></section>')
# 2 hero (white)
h = C.HERO
a(f'<section class="nl-band nl-white" id="hero" aria-labelledby="hero-h"><div class="nl-wrap"><p class="nl-eyebrow">{h["eyebrow"]}</p>'
  f'<figure class="nl-figure">{img("batchdata-hero-parcel-boundaries.jpg", 1200)}</figure>'
  f'<h2 id="hero-h">{h["headline"]}</h2><p>{h["body"]}</p>'
  f'<p><a class="nl-button" href="{html.escape(web(h["url"]), quote=True)}">{h["button"]}</a></p></div></section>')
# 3 featured (tint, white cards)
a('<section class="nl-band nl-tint" id="featured" aria-labelledby="featured-h"><div class="nl-wrap"><h2 id="featured-h">Featured releases</h2>')
for i, f in enumerate(C.FEATURED):
    tile = C.FEATURED_TILES[i]
    stats = ''
    if i in C.FEATURED_STATS:
        stats = '<ul class="nl-stats">' + ''.join(f'<li><strong>{v}</strong> {l}</li>' for v, l in C.FEATURED_STATS[i]) + '</ul>'
    a(f'<article class="nl-card"><div class="nl-card-media">{img(tile, 120)}</div><div class="nl-card-text">'
      f'<p class="nl-eyebrow">{f["eyebrow"]}</p><h3>{f["headline"]}</h3><p>{f["body"]}</p><p>{link_cta(f["link"], f["url"])}</p>{stats}</div></article>')
a('<p class="nl-more"><a class="nl-link" href="https://help.batchdata.io/en/collections/16760800-product-release-notes">See all our releases <span aria-hidden="true">&rarr;</span></a></p></div></section>')
# 4 case study (white)
c = C.CASE
a(f'<section class="nl-band nl-white" id="case-study" aria-labelledby="case-h"><div class="nl-wrap"><p class="nl-eyebrow">{c["eyebrow"]}</p>'
  f'<h2 id="case-h">{c["headline"]}</h2><p>{c["intro"]}</p><figure class="nl-figure">{img("case-study-accuracy-chart.png", 1072)}</figure><ul>'
  + ''.join(f'<li>{b}</li>' for b in c['bullets']) + f'</ul><p>{c["close"]}</p><p>{link_cta(c["link"], c["url"])}</p></div></section>')
# 5 use case (tint)
u = C.USECASE
a(f'<section class="nl-band nl-tint" id="use-case" aria-labelledby="usecase-h"><div class="nl-wrap"><figure class="nl-figure nl-figure--wide">{img("use-case-roofing-solar-banner.jpg", 1200)}</figure>'
  f'<h2 id="usecase-h">{u["headline"]}</h2><p>{u["intro"]}</p><ol>'
  + ''.join(f'<li>{s}</li>' for s in u['steps']) + f'</ol><p>{u["close"]}</p><p>{link_cta(u["link"], u["url"])}</p></div></section>')
# 6 quick hits (white)
a('<section class="nl-band nl-white" id="quick-hits" aria-labelledby="quick-h"><div class="nl-wrap"><p class="nl-eyebrow">Quick hits</p><h2 id="quick-h">Also shipped this year</h2><ul class="nl-quick">')
for (name, text, lbl, url), icon in zip(C.QUICK, C.QUICK_ICONS):
    a(f'<li>{img(icon, 48)}<p><strong>{name}:</strong> {text} <a class="nl-link" href="{html.escape(web(url), quote=True)}">{lbl} <span aria-hidden="true">&rarr;</span></a></p></li>')
a('</ul></div></section>')
# 7 did you know (tint)
d = C.DYK
steps = [DYK_STEP1.replace('Contact us', f'<a class="nl-link" href="{html.escape(CONTACT.format("did-you-know"), quote=True)}">Contact us</a>', 1)] + d['steps'][1:]
a(f'<section class="nl-band nl-tint" id="did-you-know" aria-labelledby="dyk-h"><div class="nl-wrap"><div class="nl-dyk-head">{img("icon-batchrank.png", 48)}<p class="nl-eyebrow">{d["eyebrow"]}</p></div>'
  f'<h2 id="dyk-h">{d["headline"]}</h2><figure class="nl-figure">{img("did-you-know-batchrank-ranking.png", 1072)}</figure><p>{d["intro"]}</p><ol>'
  + ''.join(f'<li>{s}</li>' for s in steps) + f'</ol><p>{link_cta(d["link"], d["url"])}</p></div></section>')
# 8 closing (white)
cta = CLOSE_CTA.replace('Contact us', f'<a class="nl-link" href="{html.escape(CONTACT.format("footer"), quote=True)}">Contact us</a>', 1)
a(f'<section class="nl-band nl-white" id="closing" aria-labelledby="closing-h"><figure class="nl-figure nl-figure--wide nl-wrap">{img("closing-shipped-coming-next-banner.png", 1200)}</figure>'
  f'<div class="nl-wrap"><p class="nl-closing" id="closing-h">{C.CLOSING}</p><p>{cta}</p></div></section>')
# signup (tint)
sg = SIGNUP
a(f'<section class="nl-band nl-tint nl-signup" id="signup" aria-labelledby="signup-h"><div class="nl-wrap"><h2 id="signup-h">{sg["heading"]}</h2><p>{sg["body"]}</p>'
  f'<form class="nl-signup-form" method="post" data-newsletter-signup data-utm-campaign="bd-newsletter-2026-12" data-utm-source="newsletter_archive" data-utm-content="issue-signup">'
  f'<label for="nl-email">{sg["label"]}</label><input id="nl-email" name="email" type="email" autocomplete="email" required>'
  f'<button class="nl-button" type="submit">{sg["button"]}</button></form>'
  f'<p class="nl-fineprint">We use your email only to send the newsletter. See our <a class="nl-link" href="{PRIVACY}">privacy policy</a>.</p>'
  '<p class="nl-more"><a class="nl-link" href="https://batchdata.io/newsletter">See all issues <span aria-hidden="true">&rarr;</span></a></p></div></section>')
a('</main>\n</body>\n</html>')
(HERE/'issue.html').write_text('\n'.join(H) + '\n')

# ---------- CSS (preview only; the site uses its own components) ----------
(HERE/'issue.css').write_text('''/* Preview styles for issue.html, per spec 6.6. The site should map these to its own components. */
:root{--navy:#1e316c;--blue-deep:#1066a5;--sky:#b0cee4;--tint:#f3f9fd;--line:#e2e8f0;--body:#35393b;--muted:#727272;--btn:#bc3c55;--btn-hover:#c21b3d}
*{box-sizing:border-box}body{margin:0;font-family:Roboto,'Helvetica Neue',Helvetica,Arial,sans-serif;font-size:18px;line-height:1.4;color:var(--body);background:#fff}
.nl-wrap{max-width:760px;margin:0 auto;padding:0 24px}
.nl-masthead{background:var(--navy);color:#fff;padding:40px 0 36px}.nl-masthead h1{font-size:40px;line-height:1.2;margin:8px 0 8px;color:#fff}
.nl-back{color:var(--sky);font-weight:700;text-decoration:none;font-size:14px}.nl-date{color:var(--sky);margin:0;font-size:16px}
.nl-band{padding:48px 0}.nl-tint{background:var(--tint)}.nl-white{background:#fff}
h2{color:var(--navy);font-size:30px;line-height:1.25;margin:0 0 16px}h3{color:var(--navy);font-size:22px;line-height:1.3;margin:0 0 10px}
p,li{margin:0 0 16px}ul,ol{padding-left:24px;margin:0 0 16px}
.nl-eyebrow{font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--blue-deep);margin:0 0 8px}.nl-eyebrow--sky{color:var(--sky)}
.nl-leadin{color:var(--navy);font-weight:700}
.nl-link{color:var(--blue-deep);font-weight:700;text-decoration:none}.nl-link:hover{color:var(--navy);text-decoration:underline}
.nl-button{display:inline-block;background:var(--btn);color:#fff;border:0;border-radius:50px;padding:12px 28px;min-height:44px;font:700 14px/20px inherit;font-family:inherit;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;cursor:pointer}.nl-button:hover{background:var(--btn-hover)}
.nl-figure{margin:0 0 20px}.nl-figure img{display:block;width:100%;height:auto;border-radius:12px}.nl-figure--wide img{border-radius:12px}
.nl-card{display:flex;gap:20px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;margin:0 0 16px}.nl-card-media img{display:block;width:120px;height:auto}
.nl-card-text>:last-child{margin-bottom:0}.nl-card-text .nl-stats{margin-top:4px}
.nl-stats{display:flex;list-style:none;padding:0;margin:0 0 16px;border:1px solid var(--line);border-radius:12px}.nl-stats li{flex:1;margin:0;padding:10px 14px;border-left:1px solid var(--line);font-size:14px;line-height:1.35}.nl-stats li:first-child{border-left:0}
.nl-stats strong{display:block;font-size:24px;line-height:1.2;color:var(--navy)}
.nl-quick{list-style:none;padding:0}.nl-quick li{display:flex;gap:16px;align-items:flex-start}.nl-quick img{flex:0 0 48px}
.nl-dyk-head{display:flex;gap:12px;align-items:center;margin-bottom:8px}.nl-dyk-head .nl-eyebrow{margin:0}
.nl-closing{color:var(--navy);font-weight:700;font-size:22px;line-height:1.35}
.nl-signup-form{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin:0 0 12px}.nl-signup-form label{flex-basis:100%;font-weight:700;color:var(--navy);font-size:16px}
.nl-signup-form input{flex:1 1 260px;min-height:44px;border:1px solid var(--sky);border-radius:8px;padding:10px 14px;font:inherit}
.nl-fineprint{font-size:14px;color:var(--muted)}.nl-more{margin-top:8px}
@media (max-width:600px){.nl-masthead h1{font-size:30px}.nl-card{flex-direction:column}.nl-stats{flex-direction:column}.nl-stats li{border-left:0;border-top:1px solid var(--line)}.nl-stats li:first-child{border-top:0}h2{font-size:26px}}
''')

# ---------- Markdown ----------
def md(s):
    s = re.sub(r'</?strong>', '**', s); return html.unescape(s)
M = []; m = M.append
m(f'---\ntitle: "{META["title_tag"]}"\nh1: "{SUBJECT}"\ndescription: "{PREHEADER}"\ncanonical: {CANON}\npublished: 2026-12-14\nemail_send_date: 2026-12-15\nog_image: {META["og:image"]}\nog_image_alt: "{C.HERO["alt"]}"\nissue_month: December 2026\n---\n')
m(f'*December 2026 · Catch-up*\n\n# {SUBJECT}\n\n*December 14, 2026*\n\n## From the BatchData team\n')
for p in C.OPENING: m(md(p) + '\n')
m(f'**{C.OPENING_LEADIN}**\n\n---\n')
m(f'*{h["eyebrow"]}*\n\n![{C.HERO["alt"]}]({RAW}batchdata-hero-parcel-boundaries.jpg)\n\n## {h["headline"]}\n\n{md(h["body"])}\n\n[{h["button"]}]({web(h["url"])})\n\n---\n\n## Featured releases\n')
for i, f in enumerate(C.FEATURED):
    t = C.FEATURED_TILES[i]
    m(f'![{VIS[t][2]}]({RAW}{t})\n\n*{f["eyebrow"]}*\n\n### {f["headline"]}\n\n{md(f["body"])}\n')
    m(f'[{f["link"]} →]({web(f["url"])})\n')
    if i in C.FEATURED_STATS: m(' · '.join(f'**{v}** {l}' for v, l in C.FEATURED_STATS[i]) + '\n')
m('[See all our releases →](https://help.batchdata.io/en/collections/16760800-product-release-notes)\n\n---\n')
m(f'*{c["eyebrow"]}*\n\n## {c["headline"]}\n\n{c["intro"]}\n\n![{VIS["case-study-accuracy-chart.png"][2]}]({RAW}case-study-accuracy-chart.png)\n')
for b in c['bullets']: m(f'- {md(b)}')
m(f'\n{c["close"]}\n\n[{c["link"]} →]({web(c["url"])})\n\n---\n')
m(f'![{VIS["use-case-roofing-solar-banner.png"][2]}]({RAW}use-case-roofing-solar-banner.jpg)\n\n## {u["headline"]}\n\n{u["intro"]}\n')
for n, s in enumerate(u['steps'], 1): m(f'{n}. {md(s)}')
m(f'\n{u["close"]}\n\n[{u["link"]} →]({web(u["url"])})\n\n---\n\n*Quick hits*\n\n## Also shipped this year\n')
for (name, text, lbl, url), icon in zip(C.QUICK, C.QUICK_ICONS): m(f'- ![{VIS[icon][2]}]({RAW}{icon}) **{name}:** {text} [{lbl} →]({web(url)})')
m(f'\n---\n\n![{VIS["icon-batchrank.png"][2]}]({RAW}icon-batchrank.png) *{d["eyebrow"]}*\n\n## {d["headline"]}\n\n![{VIS["did-you-know-batchrank-ranking.png"][2]}]({RAW}did-you-know-batchrank-ranking.png)\n\n{md(d["intro"])}\n')
m(f'1. {DYK_STEP1.replace("Contact us", "[Contact us](" + CONTACT.format("did-you-know") + ")", 1)}')
for n, s in enumerate(d['steps'][1:], 2): m(f'{n}. {md(s)}')
m(f'\n[{d["link"]} →]({web(d["url"])})\n\n---\n\n![{VIS["closing-shipped-coming-next-banner.png"][2]}]({RAW}closing-shipped-coming-next-banner.png)\n\n**{C.CLOSING}**\n')
m(CLOSE_CTA.replace('Contact us', '[Contact us](' + CONTACT.format('footer') + ')', 1) + '\n\n---\n')
m(f'## {sg["heading"]}\n\n{sg["body"]}\n\n<!-- Signup form: one "{sg["label"]}" field and a "{sg["button"]}" button. Form spec in README.md. -->\n\nWe use your email only to send the newsletter. See our [privacy policy]({PRIVACY}).\n\n[See all issues →](https://batchdata.io/newsletter)\n')
(HERE/'issue.md').write_text('\n'.join(M) + '\n')
META["web_adaptations"] = [{"where": w, "email": e, "web": x} for w, e, x in WEB_ADAPTATIONS]
META["omitted_email_only"] = OMITTED
META["signup_module"] = SIGNUP
(HERE/'meta.json').write_text(json.dumps(META, indent=2, ensure_ascii=False) + '\n')
print('ok')
