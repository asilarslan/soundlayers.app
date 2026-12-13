#!/usr/bin/env python3
"""Static site generator for soundlayers.app (GitHub Pages).

    python3 build.py         # build all pages from content/ and content/app.json
    python3 build.py --ping  # after deploying: tell IndexNow (Bing, Yandex, ...) about all URLs

content/app.json holds Google Play data (version, rating). Ratings are shown only with MIN_RATINGS or more.
content/home_<lang>.py = UI strings + tools, content/pages_<lang>.py = tool (k1) / use case (k2) / guide (k3) pages.
content/legal.py holds the privacy policy and terms (served at /privacy-policy/ and /terms-of-use/).
"""
import datetime
import hashlib
import html
import importlib
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

SITE = "https://soundlayers.app"
PKG = "com.asilarslan.soundlayers"
APP_NAME = "SoundLayers: AI Audio Editor"
BRAND = "SoundLayers"
CATEGORY = "MultimediaApplication"
MIN_RATINGS = 10
INDEXNOW_KEY = "8e1b4d7a2c9f45e0b6a3d8c1f7e2b594"
TODAY = datetime.date.today().isoformat()
LANGS = ["en", "de", "es", "fr"]
THUMBS = ["voice-cleanup", "speakers", "music", "detection", "presets", "export", "waveform"]
SHOTS = 6               # assets/img/screen-1..6.webp (real Google Play screenshots, 640x1138)
SHOT_W, SHOT_H = 640, 1138
HERO_SHOTS = (1, 2)
PRIVACY_PATH, TERMS_PATH = "/privacy-policy/", "/terms-of-use/"
esc = html.escape


def mod(name, attr):
    try:
        return getattr(importlib.import_module(f"content.{name}"), attr)
    except ModuleNotFoundError:
        return None
    except SyntaxError as e:  # a language file still being written
        print(f"skip content.{name}: {e}", file=sys.stderr)
        return None


LANGS = [l for l in LANGS if mod(f"home_{l}", "HOME") and mod(f"pages_{l}", "PAGES")
         and (l == "en" or len(mod(f"pages_{l}", "PAGES")) == len(mod("pages_en", "PAGES")))]
HOME = {l: mod(f"home_{l}", "HOME") for l in LANGS}
PAGES = {l: mod(f"pages_{l}", "PAGES") for l in LANGS}
BY = {l: {p["key"]: p for p in PAGES[l]} for l in LANGS}
KINDS = ("k1", "k2", "k3")


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def version(path):
    return hashlib.sha1(read(path).encode()).hexdigest()[:8]


def store_url(campaign, lang="en"):
    ref = urllib.parse.quote(f"utm_source=website&utm_medium=web&utm_campaign={campaign}", safe="")
    return f"https://play.google.com/store/apps/details?id={PKG}&hl={lang}&referrer={ref}"


def badge(lang, campaign, h=54):
    return (f'<a class="badge" href="{store_url(campaign, lang)}" rel="noopener">'
            f'<img src="/assets/img/google-play-{HOME[lang]["badge"]}.png" alt="{esc(HOME[lang]["badge_alt"])}" '
            f'width="{round(h * 600 / 190)}" height="{h}" style="height:{h}px;width:auto"></a>')


def app_link(lang, campaign, cls, inner):
    return f'<a class="{cls}" href="{store_url(campaign, lang)}" rel="noopener">{inner}</a>'


def home_path(lang):
    return "/" if lang == "en" else f"/{lang}/"


def hub(lang, kind):
    return HOME[lang]["hubs"][kind]


def slug(path):
    return path.strip("/").replace("/", "-").replace(".html", "") or "home"


def qr(text, cls="qr", size=84):
    return (f'<div class="{cls}"><img src="/assets/img/qr-google-play.svg" alt="QR code" width="{size}" height="{size}" '
            f'loading="lazy"><span>{esc(text)}</span></div>')


def pg(lang, key):
    return BY[lang].get(key) or BY["en"][key]


def thumb(p):
    return "thumb-" + (p.get("img") if p.get("img") in THUMBS else THUMBS[0])


def ucards(lang, keys):
    out = []
    for k in keys:
        p = pg(lang, k)
        out.append(f'<a href="{p["path"]}"><img src="/assets/img/{thumb(p)}.webp" alt="" width="56" height="56" loading="lazy">'
                   f'<span>{esc(p["h1"])}<span>{esc(p["desc"][:80].rsplit(" ", 1)[0])}…</span></span></a>')
    return f'<div class="ucards">{"".join(out)}</div>'


def gallery(lang):
    out = []
    for img, label, key in HOME[lang]["gallery"]:
        inner = f'<img src="/assets/img/thumb-{img}.webp" alt="{esc(label)}" width="400" height="400" loading="lazy"><span>{esc(label)}</span>'
        out.append(f'<a class="tcard" href="{pg(lang, key)["path"]}">{inner}</a>' if key and key in BY["en"] else f'<figure class="tcard">{inner}</figure>')
    return f'<div class="tgrid">{"".join(out)}</div>'


def of_kind(lang, kind):
    return [p["key"] for p in PAGES[lang] if p["kind"] == kind]


def header(lang, alts):
    n = HOME[lang]["nav"]
    opts = "".join(f'<option value="{alts.get(l, home_path(l))}"{" selected" if l == lang else ""}>{HOME[l]["name"]}</option>'
                   for l in LANGS)
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="{home_path(lang)}"><img src="/assets/img/icon-64.png" alt="" width="32" height="32">{BRAND}</a>
<nav><a class="hide-sm" href="{hub(lang, 'k1')}">{n['k1']}</a>
<a class="hide-sm" href="{hub(lang, 'k2')}">{n['k2']}</a>
<a class="hide-sm" href="{hub(lang, 'k3')}">{n['k3']}</a>
<a class="hide-sm" href="{hub(lang, 't1')}">{n['t1']}</a>
<select class="lang" aria-label="Language">{opts}</select>
{app_link(lang, 'web-nav-' + lang, 'get', n['get'])}
</nav></div></header>"""


def footer(lang):
    t = HOME[lang]
    li = lambda keys: "".join(f'<li><a href="{pg(lang, k)["path"]}">{esc(pg(lang, k)["h1"])}</a></li>' for k in keys)
    langs = "".join(f'<li><a href="{home_path(l)}" hreflang="{l}">{HOME[l]["name"]}</a></li>' for l in LANGS)
    return f"""<footer><div class="wrap cols">
<div><div class="h">{t['footer_app']}</div><ul>
<li><a href="{store_url('web-footer-' + lang, lang)}" rel="noopener">Google Play</a></li>
<li><a href="{hub(lang, 't1')}">{esc(t['t1']['h1'])}</a></li>
<li><a href="{hub(lang, 't2')}">{esc(t['t2']['h1'])}</a></li>
</ul>
<div class="h" style="margin-top:14px">{t['lang_label']}</div><ul>{langs}</ul></div>
<div><div class="h">{t['footer_k1']}</div><ul>{li(of_kind(lang, 'k1'))}</ul></div>
<div><div class="h">{t['footer_more']}</div><ul>{li(of_kind(lang, 'k2') + of_kind(lang, 'k3'))}</ul></div>
<div><div class="h">{t['footer_legal']}</div><ul>
<li><a href="{PRIVACY_PATH}">{t['privacy']}</a></li>
<li><a href="{TERMS_PATH}">{t['terms']}</a></li>
<li><a href="mailto:support@asilarslan.com">{t['support']}</a></li></ul>
<p style="margin-top:12px">© {datetime.date.today().year} {t['copyright']}</p>
<p style="margin-top:8px;max-width:260px;font-size:.82rem">{esc(t['disclaimer'])}</p></div>
</div></footer>"""


def sticky(lang, where):
    return f'<div class="sticky-cta">{app_link(lang, "web-sticky-" + where, "btn btn-primary", esc(HOME[lang]["sticky"]))}</div>'


def cta_band(lang, where, extra=""):
    t = HOME[lang]
    return f"""<section><div class="wrap"><div class="cta-band">
<h2>{esc(t['cta_h2'])}</h2><p>{esc(t['cta_p'])}</p>
<div class="ctas">{badge(lang, 'web-bottom-' + where)}{extra}</div>
</div></div></section>"""


def faq_html(title, rows):
    body = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in rows)
    return f'<h2>{esc(title)}</h2><div class="faq">{body}</div>'


def faq_ld(rows):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in rows]}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def page(lang, title, desc, path, body, *, alternates=None, jsonld=(), preload="", scripts=(), og_type="website",
         robots="index, follow, max-image-preview:large", image=None):
    t = HOME[lang]
    url = SITE + path
    alt = ""
    if alternates and len(alternates) > 1:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alternates.items())
        if "en" in alternates:
            alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alternates["en"]}">'
    js = "".join(f'<script src="/assets/{s}?v={version("assets/" + s)}" defer></script>' for s in ("site.js", *scripts))
    img = image or f"{SITE}/assets/img/og.jpg"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}
<meta name="robots" content="{robots}">
<meta name="theme-color" content="{THEME_COLOR}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="/assets/img/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="manifest" href="/manifest.json">
{preload}
<style>{CSS}</style>
{''.join(ld(j) for j in jsonld)}
</head>
<body>
{body}
{js}
</body>
</html>
"""


THEME_COLOR = "#0b0c10"
CSS = read("assets/theme.css") + read("assets/base.css")


def crumbs(lang, trail):
    t = HOME[lang]
    parts = [f'<a href="{home_path(lang)}">{t["home"]}</a>'] + [f'<a href="{p}">{esc(n)}</a>' if p else esc(n) for n, p in trail]
    items = [{"@type": "ListItem", "position": 1, "name": t["home"], "item": SITE + home_path(lang)}]
    items += [{"@type": "ListItem", "position": i, "name": n, **({"item": SITE + p} if p else {})}
              for i, (n, p) in enumerate(trail, 2)]
    return (f'<nav class="crumbs">{" › ".join(parts)}</nav>',
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})


def article_ld(lang, title, desc, path, image=None):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "inLanguage": lang, "dateModified": TODAY, "mainEntityOfPage": SITE + path,
            "image": image or f"{SITE}/assets/img/og.jpg",
            "author": {"@type": "Organization", "name": BRAND, "url": SITE + "/"},
            "publisher": {"@type": "Organization", "name": BRAND,
                          "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/img/icon-512.png"}}}


def app_ld(app, lang):
    d = {"@context": "https://schema.org", "@type": "MobileApplication", "name": APP_NAME,
         "operatingSystem": "Android", "applicationCategory": CATEGORY,
         "url": SITE + home_path(lang), "downloadUrl": f"https://play.google.com/store/apps/details?id={PKG}",
         "installUrl": f"https://play.google.com/store/apps/details?id={PKG}",
         "image": f"{SITE}/assets/img/icon-512.png",
         "screenshot": [f"{SITE}/assets/img/screen-{i}.webp" for i in range(1, SHOTS + 1)],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    if app.get("version"):
        d["softwareVersion"] = app["version"]
    if app.get("count", 0) >= MIN_RATINGS:
        d["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": str(app["rating"]),
                                "ratingCount": str(app["count"]), "bestRating": "5", "worstRating": "1"}
    return d


def build_home(lang, app):
    t = HOME[lang]
    steps = "".join(f'<div class="card"><div class="num">{i}</div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>'
                    for i, (a, b) in enumerate(t["steps"], 1))
    feats = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["features"])
    shots = "".join(f'<img src="/assets/img/screen-{i}.webp" alt="{esc(a)}" width="{SHOT_W}" height="{SHOT_H}" loading="lazy">'
                    for i, a in enumerate(t["shots_alt"], 1))
    privacy = "".join(f"<li>{esc(x)}</li>" for x in t["privacy_points"])
    alts = {l: home_path(l) for l in LANGS}
    guides = [p for p in PAGES[lang] if p["kind"] == "k3"]
    a, b = HERO_SHOTS
    body = f"""{header(lang, alts)}
<main>
<section class="hero" data-hero><div class="wrap">
<div>
<span class="eyebrow">{t['emoji']} {esc(t['eyebrow'])}</span>
<h1>{esc(t['h1'])}</h1>
<p class="sub">{esc(t['sub'])}</p>
<div class="ctas">{badge(lang, 'web-hero-' + lang)}<a class="btn btn-ghost" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<p class="compat">{esc(t['compat'])}</p>
{qr(t['qr'])}
</div>
<div class="media"><div class="phones">
<img class="p1" src="/assets/img/screen-{a}.webp" alt="{esc(t['shots_alt'][a - 1])}" width="{SHOT_W}" height="{SHOT_H}" fetchpriority="high">
<img class="p2" src="/assets/img/screen-{b}.webp" alt="{esc(t['shots_alt'][b - 1])}" width="{SHOT_W}" height="{SHOT_H}">
</div></div>
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['gallery_h2'])}</h2><p class="lead">{esc(t['gallery_lead'])}</p>
{gallery(lang)}
<div class="ctas" style="justify-content:center">{app_link(lang, 'web-gallery-' + lang, 'btn btn-primary', esc(t['sticky']))}</div>
</div></section>

<section><div class="wrap">
<h2>{esc(t['k1_h2'])}</h2><p class="lead">{esc(t['k1_lead'])}</p>
{ucards(lang, of_kind(lang, 'k1'))}
</div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['k2_h2'])}</h2><p class="lead">{esc(t['k2_lead'])}</p>
{ucards(lang, of_kind(lang, 'k2'))}
</div></section>

<section><div class="wrap">
<h2>{esc(t['tools_h2'])}</h2>
<div class="grid2" style="margin-top:20px">
<div class="quiz-band"><div><h2>{esc(t['t1_h2'])}</h2><p>{esc(t['t1_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't1')}">{esc(t['t1_btn'])}</a></div>
<div class="quiz-band b2"><div><h2>{esc(t['t2_h2'])}</h2><p>{esc(t['t2_p'])}</p></div><a class="btn btn-primary" href="{hub(lang, 't2')}">{esc(t['t2_btn'])}</a></div>
</div></div></section>

<section class="alt"><div class="wrap">
<h2>{esc(t['k3_h2'])}</h2>
<div class="brands" style="margin-top:20px">{''.join(f'<a href="{p["path"]}">{esc(p["h1"])}<span>{esc(p["desc"][:90].rsplit(" ", 1)[0])}…</span></a>' for p in guides)}</div>
</div></section>

<section id="how"><div class="wrap">
<h2>{esc(t['how_h2'])}</h2>
<div class="grid3" style="margin-top:24px">{steps}</div>
<h2 style="margin-top:56px">{esc(t['features_h2'])}</h2>
<div class="grid3" style="margin-top:24px">{feats}</div>
<h2 style="margin-top:56px" class="center">{esc(t['shots_h2'])}</h2>
<div class="shots">{shots}</div>
</div></section>

<section class="alt"><div class="wrap"><div class="privacy-band">
<div><h2>{esc(t['privacy_h2'])}</h2><p style="color:var(--muted)">{esc(t['privacy_p'])}</p></div>
<ul>{privacy}</ul>
</div></div></section>

<section id="faq"><div class="wrap narrow">{faq_html(t['faq_h2'], t['faq'])}</div></section>
{cta_band(lang, lang)}
</main>
{footer(lang)}
{sticky(lang, lang)}"""
    jsonld = [app_ld(app, lang), faq_ld(t["faq"]),
              {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND,
               "url": SITE + home_path(lang), "inLanguage": lang}]
    write("index.html" if lang == "en" else f"{lang}/index.html",
          page(lang, t["title"], t["desc"], home_path(lang), body, alternates=alts, jsonld=jsonld,
               preload=f'<link rel="preload" as="image" href="/assets/img/screen-{a}.webp" fetchpriority="high">'))


def article_page(lang, *, path, title, desc, h1, intro, top, body_html, faq, alts, trail, related_html="",
                 related_title="", scripts=(), extra_ld=(), kind="article", hero_img=None):
    t = HOME[lang]
    where = slug(path)
    cr, cr_ld = crumbs(lang, trail + [(h1, None)])
    inline = (f'<div class="inline-cta"><p>{esc(t["inline_cta"])}</p>'
              f'{app_link(lang, "web-inline-" + where, "btn btn-primary", esc(t["sticky"]))}</div>')
    hero = (f'<figure style="margin:0"><img class="art-hero" src="/assets/img/{hero_img}" alt="{esc(t["example"])}" width="400" height="400">'
            f'<figcaption style="font-size:.75rem;color:var(--muted);margin-top:6px;max-width:200px">{esc(t["example"])}</figcaption></figure>') if hero_img else ""
    updated = f'<p style="font-size:.85rem;color:var(--muted);margin-top:10px">{t["updated"]}: {TODAY}</p>' if kind == "article" else ""
    rel = (f'<section class="alt"><div class="wrap"><h2>{esc(related_title or t["related"])}</h2>'
           f'<div style="margin-top:20px">{related_html}</div></div></section>') if related_html else ""
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap narrow{' with-hero' if hero else ''}">
<div>{cr}
<h1>{esc(h1)}</h1>
<p class="intro">{esc(intro)}</p>
{updated}</div>{hero}
</div></section>
{top}
<section style="padding-top:24px"><div class="wrap narrow prose">
{body_html}
{inline}
<p class="note-box">{esc(t['disclaimer'])}</p>
<div id="faq">{faq_html(t['faq_h2'], faq) if faq else ''}</div>
</div></section>
{rel}
{cta_band(lang, where, f'<a class="btn btn-ghost" href="{home_path(lang)}">{esc(t["back"])}</a>')}
</main>
{footer(lang)}
{sticky(lang, where)}"""
    img = f"{SITE}/assets/img/{hero_img}" if hero_img else None
    jsonld = [cr_ld, *extra_ld]
    if faq:
        jsonld.append(faq_ld(faq))
    if kind == "article":
        jsonld.append(article_ld(lang, title, desc, path, img))
    write(path.strip("/") + "/index.html",
          page(lang, title, desc, path, body, alternates=alts, jsonld=jsonld, scripts=scripts,
               og_type="article" if kind == "article" else "website"))


def build_page(p):
    lang, t = p["lang"], HOME[p["lang"]]
    alts = {l: BY[l][p["key"]]["path"] for l in LANGS if p["key"] in BY[l]}
    top = ""
    if p["kind"] == "k1":
        top = f'<section class="alt" style="padding:22px 0"><div class="wrap">{gallery(lang)}</div></section>'
    rel = ucards(lang, [k for k in p["related"] if k in BY["en"]])
    article_page(lang, path=p["path"], title=p["title"], desc=p["desc"], h1=p["h1"], intro=p["intro"], top=top,
                 body_html=p["body"], faq=p["faq"], alts=alts, trail=[(t["nav"][p["kind"]], hub(lang, p["kind"]))],
                 related_html=rel, hero_img=thumb(p) + ".webp")


def tool_ld(lang, name, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "url": SITE + path,
            "applicationCategory": CATEGORY, "operatingSystem": "Any (web browser)", "isAccessibleForFree": True,
            "inLanguage": lang, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def upsell(lang, where, text):
    t = HOME[lang]
    return (f'<div class="upsell"><strong>{esc(text)}</strong>'
            f'{app_link(lang, "web-" + where + "-" + lang, "btn btn-primary", esc(t["sticky"]))}{qr(t["qr"], "qr-mini", 72)}</div>')


def tool_page(lang, kind, top):
    t = HOME[lang]
    c = t[kind]
    article_page(lang, path=hub(lang, kind), title=c["title"], desc=c["desc"], h1=c["h1"], intro=c["intro"], top=top,
                 body_html=c["body"], faq=c["faq"], alts={l: hub(l, kind) for l in LANGS}, trail=[],
                 related_html=ucards(lang, of_kind(lang, "k1")[:6] + of_kind(lang, "k3")[:3]), related_title=t["related"],
                 scripts=("tools.js",), extra_ld=[tool_ld(lang, c["h1"], hub(lang, kind))], kind="tool")


def build_t1(lang):
    """Free online vocal remover: classic center-channel cancellation with the Web Audio API, nothing is uploaded."""
    c = HOME[lang]["t1"]
    modes = "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in c["modes"].items())
    strings = {k: c[k] for k in ("working", "mono", "error", "ready")}
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool" data-tool data-vocal>
<script type="application/json" class="tool-data">{json.dumps(strings, ensure_ascii=False)}</script>
<div class="row"><label class="btn btn-primary filebtn">{esc(c['pick'])}<input type="file" accept="audio/*,video/*" data-file></label></div>
<div class="row">
<label class="f">{esc(c['mode'])}<select data-mode>{modes}</select></label>
<label class="f">{esc(c['bass'])}<input type="range" min="0" max="300" value="120" data-bass></label>
</div>
<div class="stage" data-stage style="min-height:140px"><canvas class="wave" width="1200" height="240" data-canvas></canvas><div class="empty" data-empty>{esc(c['empty'])}</div></div>
<div class="meta" data-meta></div>
<div class="row"><button type="button" class="btn btn-ghost" data-play disabled>{esc(c['play'])}</button>
<button type="button" class="btn btn-ghost" data-ab disabled>{esc(c['compare'])}</button>
<button type="button" class="btn btn-primary" data-dl disabled>{esc(c['download'])}</button></div>
<p class="msg" data-msg aria-live="polite"></p>
<p class="hint">{esc(c['note'])}</p>
{upsell(lang, 't1', c['upsell'])}
</div></div></section>"""
    tool_page(lang, "t1", top)


def build_t2(lang):
    """Free online audio trimmer: trim, fade and normalize in the browser, export WAV."""
    c = HOME[lang]["t2"]
    strings = {k: c[k] for k in ("working", "error", "selection")}
    top = f"""<section class="alt" style="padding:32px 0"><div class="wrap narrow"><div class="tool" data-tool data-trim>
<script type="application/json" class="tool-data">{json.dumps(strings, ensure_ascii=False)}</script>
<div class="row"><label class="btn btn-primary filebtn">{esc(c['pick'])}<input type="file" accept="audio/*,video/*" data-file></label></div>
<div class="stage" data-stage style="min-height:140px"><canvas class="wave" width="1200" height="240" data-canvas></canvas><div class="empty" data-empty>{esc(c['empty'])}</div></div>
<div class="row">
<label class="f">{esc(c['start'])} <span data-start-v>0:00.0</span><input type="range" min="0" max="1000" value="0" data-start disabled></label>
<label class="f">{esc(c['end'])} <span data-end-v>0:00.0</span><input type="range" min="0" max="1000" value="1000" data-end disabled></label>
</div>
<div class="row">
<label class="f">{esc(c['fade_in'])}<select data-fin><option value="0">0 s</option><option value="0.5">0.5 s</option><option value="1">1 s</option><option value="2">2 s</option><option value="3">3 s</option></select></label>
<label class="f">{esc(c['fade_out'])}<select data-fout><option value="0">0 s</option><option value="0.5">0.5 s</option><option value="1">1 s</option><option value="2">2 s</option><option value="3">3 s</option></select></label>
<label class="f">{esc(c['normalize'])}<select data-norm><option value="0">{esc(c['off'])}</option><option value="-1" selected>-1 dBFS</option><option value="-3">-3 dBFS</option></select></label>
</div>
<div class="meta" data-meta></div>
<div class="row"><button type="button" class="btn btn-ghost" data-play disabled>{esc(c['play'])}</button>
<button type="button" class="btn btn-primary" data-dl disabled>{esc(c['download'])}</button></div>
<p class="msg" data-msg aria-live="polite"></p>
<p class="hint">{esc(c['note'])}</p>
{upsell(lang, 't2', c['upsell'])}
</div></div></section>"""
    tool_page(lang, "t2", top)


def build_hub(lang, kind):
    t = HOME[lang]
    title, desc, h1, intro = t["hub"][kind]
    path = hub(lang, kind)
    keys = of_kind(lang, kind)
    alts = {l: hub(l, kind) for l in LANGS}
    cr, cr_ld = crumbs(lang, [(h1, None)])
    body = f"""{header(lang, alts)}
<main>
<section class="article" data-hero><div class="wrap">
{cr}
<h1>{esc(h1)}</h1><p class="intro">{esc(intro)}</p>
<div style="margin-top:28px;display:grid;gap:20px">{ucards(lang, keys)}</div>
</div></section>
{cta_band(lang, slug(path))}
</main>
{footer(lang)}
{sticky(lang, slug(path))}"""
    il = {"@context": "https://schema.org", "@type": "ItemList",
          "itemListElement": [{"@type": "ListItem", "position": n, "url": SITE + pg(lang, k)["path"], "name": pg(lang, k)["h1"]}
                              for n, k in enumerate(keys, 1)]}
    write(path.strip("/") + "/index.html", page(lang, title, desc, path, body, alternates=alts, jsonld=[cr_ld, il]))


def build_legal():
    from content.legal import LEGAL
    for path, (title, desc, inner) in LEGAL.items():
        body = f"""{header('en', {})}
<main><section class="article"><div class="wrap narrow legal">
{inner}
</div></section></main>
{footer('en')}"""
        out = path.lstrip("/")
        write(out if out.endswith(".html") else out.rstrip("/") + "/index.html",
              page("en", title, desc, path, body))


def build_get():
    url = store_url("web-qr")
    write("get/index.html", f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Get {BRAND}</title><meta name="robots" content="noindex">
<script>location.replace({json.dumps(url)});</script>
</head><body style="font-family:-apple-system,sans-serif;text-align:center;padding:40px">
<p><a href="{esc(url)}">{BRAND} on Google Play</a></p></body></html>
""")


def build_404():
    t = HOME["en"]
    h, p = t["not_found"]
    body = f"""{header('en', {})}
<main><section class="article"><div class="wrap narrow">
<h1>{esc(h)}</h1>
<p class="intro">{esc(p)}</p>
<div class="ctas"><a class="btn btn-primary" href="{hub('en', 't1')}">{esc(t['t1']['h1'])}</a><a class="btn btn-ghost" href="{hub('en', 'k3')}">{esc(t['nav']['k3'])}</a></div>
</div></section></main>
{footer('en')}"""
    write("404.html", page("en", f"{h} | {BRAND}", p, "/404.html", body, robots="noindex"))


def all_urls():
    e = [(home_path(l), "1.0" if l == "en" else "0.9", {x: home_path(x) for x in LANGS}) for l in LANGS]
    for kind, prio in (("t1", "0.9"), ("t2", "0.8"), ("k1", "0.7"), ("k2", "0.7"), ("k3", "0.7")):
        e += [(hub(l, kind), prio, {x: hub(x, kind) for x in LANGS}) for l in LANGS]
    for l in LANGS:
        for p in PAGES[l]:
            e.append((p["path"], "0.8", {x: BY[x][p["key"]]["path"] for x in LANGS if p["key"] in BY[x]}))
    e += [(PRIVACY_PATH, "0.2", {}), (TERMS_PATH, "0.2", {})]
    return e


def build_meta():
    rows = []
    for path, prio, alts in all_urls():
        x = ""
        if len(alts) > 1:
            x = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alts.items())
            if "en" in alts:
                x += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}"/>'
        rows.append(f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>{x}\n  </url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    write("manifest.json", json.dumps({
        "name": BRAND, "short_name": BRAND,
        "description": HOME["en"]["manifest_desc"],
        "start_url": "/", "display": "browser", "background_color": "#0b0c10", "theme_color": THEME_COLOR,
        "icons": [{"src": "/assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}],
        "related_applications": [{"platform": "play", "id": PKG,
                                  "url": f"https://play.google.com/store/apps/details?id={PKG}"}],
    }, indent=2) + "\n")


def ping_indexnow():
    body = json.dumps({"host": urllib.parse.urlparse(SITE).netloc, "key": INDEXNOW_KEY,
                       "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt",
                       "urlList": [SITE + p for p, _, _ in all_urls()]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    print("IndexNow:", urllib.request.urlopen(req, timeout=20).status)


def main():
    if "--ping" in sys.argv:
        return ping_indexnow()
    with open(os.path.join(ROOT, "content", "app.json")) as f:
        app = json.load(f)
    for lang in LANGS:
        build_home(lang, app)
        build_t1(lang)
        build_t2(lang)
        for kind in KINDS:
            build_hub(lang, kind)
        for p in PAGES[lang]:
            build_page(p)
    build_legal()
    build_get()
    build_404()
    build_meta()
    print(f"Built {len(LANGS)} languages ({', '.join(LANGS)}) · {sum(len(v) for v in PAGES.values())} content pages · {len(all_urls())} URLs")


if __name__ == "__main__":
    main()
