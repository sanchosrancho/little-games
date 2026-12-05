#!/usr/bin/env python3
"""Build PinWhim's nine static pages. Python 3 standard library only."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://sanchosrancho.github.io'
BASE = '/little-games/stash/'
ASSETS = BASE + 'assets/'
EULA = 'https://www.apple.com/legal/internet-services/itunes/dev/stdeula/'
DATA = json.loads((Path(__file__).with_name('stash-content.json')).read_text())

def e(text):
    return html.escape(str(text), quote=True)

def url(lang, kind=''):
    return BASE + (lang + '/' if lang != 'en' else '') + (kind + '/' if kind else '')

def icon(kind):
    paths = {
        'save': '<path d="M8 3h8a1 1 0 0 1 1 1v17l-5-3-5 3V4a1 1 0 0 1 1-1Z"/>',
        'find': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
        'use': '<path d="m5 12 4 4L20 5"/>',
        'arrow': '<path d="M5 12h14m-6-6 6 6-6 6"/>',
        'mail': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m3 7 9 6 9-6"/>',
    }
    return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' + paths[kind] + '</svg>'

def frame(lang, kind, body):
    t = DATA[lang]
    title = t['title'] if not kind else t[kind + '_title'] + ' · PinWhim'
    desc = t['description'] if not kind else t[kind + '_description']
    canonical = ORIGIN + url(lang, kind)
    alternates = ''.join(f'<link rel="alternate" hreflang="{DATA[l]["locale"]}" href="{ORIGIN + url(l, kind)}">' for l in DATA)
    languages = ''.join(f'<a href="{url(l, kind)}" lang="{l}" hreflang="{DATA[l]["locale"]}" aria-label="{e(DATA[l]["language"])}"' + (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>' for l in DATA)
    nav = ''.join(f'<a href="{url(lang, k)}"' + (' aria-current="page"' if kind == k else '') + f'>{e(t[k + "_nav"])}</a>' for k in ['support', 'privacy'])
    structured = json.dumps({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'PinWhim', 'url': ORIGIN + url(lang), 'inLanguage': t['locale']}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#faf9fc">
  <title>{e(title)}</title>
  <link rel="canonical" href="{canonical}">
  {alternates}<link rel="alternate" hreflang="x-default" href="{ORIGIN + url('en', kind)}">
  <meta property="og:type" content="website"><meta property="og:site_name" content="PinWhim">
  <meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{canonical}"><meta property="og:locale" content="{t['og_locale']}">
  <meta property="og:image" content="{ORIGIN + ASSETS}collage.jpg?v=20261204-2"><meta property="og:image:alt" content="{e(t['collage_alt'])}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{ASSETS}icon.png"><link rel="apple-touch-icon" href="{ASSETS}icon.png">
  <link rel="stylesheet" href="{BASE}style.css?v=20261204">
  <script type="application/ld+json">{structured}</script>
</head>
<body>
  <a class="skip" href="#main">{e(t['skip'])}</a>
  <header class="wrap site-header" id="top">
    <a class="brand" href="{url(lang)}" aria-label="{e(t['home'])}"><img src="{ASSETS}icon.png" width="38" height="38" alt=""><span>PinWhim</span></a>
    <nav aria-label="{e(t['navigation'])}">{nav}<span class="languages" aria-label="{e(t['language_label'])}">{languages}</span></nav>
  </header>
  <main id="main">{body}</main>
  <footer class="wrap site-footer">
    <div><a class="wordmark" href="{url(lang)}">PinWhim</a><p>© 2026 Aleksandr Shevliakov</p></div>
    <nav aria-label="{e(t['footer_label'])}"><a href="{url(lang, 'support')}">{e(t['support_nav'])}</a><a href="{url(lang, 'privacy')}">{e(t['privacy_nav'])}</a><a href="{EULA}">{e(t["license_nav"])}</a><a href="mailto:littlegamesios@gmail.com">littlegamesios@gmail.com</a></nav>
  </footer>
</body>
</html>
'''

def landing(lang):
    t = DATA[lang]
    features = ''.join(f'<article class="feature"><span class="feature-icon {k}">{icon(k)}</span><h3>{e(heading)}</h3><p>{e(text)}</p></article>' for k, heading, text in t['features'])
    screens = ''.join(f'''<figure class="screen"><div class="phone"><img src="{ASSETS}{lang}-{name}.jpg?v=20261204-2" width="720" height="1565" alt="{e(alt)}" loading="lazy" decoding="async"></div><figcaption><span class="step">0{i}</span><h3>{e(title)}</h3><p>{e(text)}</p></figcaption></figure>''' for i, (name, title, text, alt) in enumerate(t['screens'], 1))
    return frame(lang, '', f'''
    <section class="wrap hero" aria-labelledby="hero-title">
      <div class="hero-copy"><div><p class="eyebrow">{e(t['eyebrow'])}</p><h1 id="hero-title">{e(t['headline'][0])}<br><span class="gradient">{e(t['headline'][1])}</span></h1></div>
      <div class="hero-intro"><p class="lead">{e(t['description'])}</p><a class="button primary" href="#app">{e(t['explore'])}{icon('arrow')}</a><p class="availability"><span aria-hidden="true"></span>{e(t['availability'])}</p></div></div>
      <figure class="hero-art"><img src="{ASSETS}collage.jpg?v=20261204-2" width="1920" height="823" alt="{e(t['collage_alt'])}" fetchpriority="high"><figcaption>{e(t['collage_caption'])}</figcaption></figure>
    </section>
    <section class="wrap section" id="how-it-works" aria-labelledby="features-title"><p class="eyebrow">{e(t['how'])}</p><h2 id="features-title">{e(t['feature_heading'])}</h2><div class="features">{features}</div></section>
    <section class="app-section section" id="app" aria-labelledby="app-title"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">{e(t['inside'])}</p><h2 id="app-title">{e(t['app_heading'])}</h2></div><p>{e(t['app_intro'])}</p></div><p class="swipe-hint">{e(t['swipe'])} →</p><div class="screens">{screens}</div><p class="demo-note">{e(t['demo'])}</p></div></section>
    <section class="wrap section" aria-labelledby="simple-title"><div class="simple"><div><p class="eyebrow">{e(t['simple'])}</p><h2 id="simple-title">{e(t['simple_heading'])}</h2><p>{e(t['pricing'])}</p><a class="text-link" href="{url(lang, 'support')}">{e(t['questions'])}{icon('arrow')}</a></div><aside class="privacy-note">{icon('save')}<h3>{e(t['local_title'])}</h3><p>{e(t['local_text'])}</p><a href="{url(lang, 'privacy')}">{e(t['privacy_nav'])} ↗</a></aside></div></section>
    <section class="wrap end-section"><div class="end-card"><h2>{e(t['end_title'])}</h2><p>{e(t['availability'])}</p><a class="button secondary" href="{url(lang, 'support')}">{e(t['support_nav'])}{icon('arrow')}</a></div></section>
    ''')

def document(lang, kind):
    t = DATA[lang]
    title = t[kind + '_title']
    intro = t[kind + '_intro']
    if kind == 'support':
        content = '<div class="faq">' + ''.join(f'<details><summary>{e(h)}<span aria-hidden="true">+</span></summary><div class="answer"><p>{e(p)}</p></div></details>' for h, p in t['support_sections']) + '</div>'
        content += f'<p class="policy-links"><a href="{EULA}">{e(t["license_nav"])} ↗</a> · <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com ↗</a></p>'
        content += f'<section class="contact-card">{icon("mail")}<h2>{e(t["contact_title"])}</h2><p>{e(t["contact_text"])}</p><a class="email-link" href="mailto:littlegamesios@gmail.com?subject=PinWhim%20support">littlegamesios@gmail.com</a><p class="small">{e(t["contact_note"])}</p></section>'
    else:
        content = ''.join(f'<section><h2>{e(h)}</h2><p>{e(p)}</p></section>' for h, p in t['privacy_sections'])
        content += '<section class="policy-links"><h2>' + e(t['services']) + '</h2><ul><li><a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy ↗</a></li><li><a href="https://www.apple.com/legal/privacy/data/en/apple-maps/">Apple Maps &amp; Privacy ↗</a></li><li><a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement ↗</a></li></ul></section>'
    return frame(lang, kind, f'<div class="wrap document {kind}"><a class="back-link" href="{url(lang)}">← {e(t["back"])}</a><header class="document-heading"><p class="eyebrow">PinWhim · {e(t["updated"])}</p><h1>{e(title)}</h1><p class="lead">{e(intro)}</p></header>{content}</div>')

for lang in DATA:
    for kind in ['', 'support', 'privacy']:
        dest = ROOT / 'stash' / (lang if lang != 'en' else '') / kind / 'index.html'
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(landing(lang) if not kind else document(lang, kind))
print('Built 9 PinWhim pages: en, ru, es')
