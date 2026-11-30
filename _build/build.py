# -*- coding: utf-8 -*-
"""Generate the static site. Run: python3 _build/build.py  (from repo root)
Chinese pages live at /, English at /en/. Edit content.py, then re-run."""
import json, os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import PAGES, FAQ, FACTS, UPDATED, body

SITE = "https://long-stays.vercel.app"   # change when a custom domain is added
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LANGS = {"zh": {"prefix": "", "html": "zh-Hant-HK", "hreflang": "zh-HK", "og": "zh_HK", "brand": "長住日記", "other": "en", "switch": "English"},
         "en": {"prefix": "en/", "html": "en", "hreflang": "en", "og": "en_US", "brand": "Long Stays", "other": "zh", "switch": "中文"}}
T = {"zh": {"updated": "最後更新", "faq": "常見問題", "facts": "重點資料", "related": "延伸閱讀", "short": "重點",
            "series": "福岡系列", "home": "主頁", "next": "下一個城市…", "soon": "敬請期待", "read": "睇全文 →",
            "disclaimer": "個人經驗分享，並非廣告。價錢為 2025 年資料，港幣為約數。", "stay": "住咗", "by": "長住日記"},
     "en": {"updated": "Last updated", "faq": "Frequently asked questions", "facts": "Key facts", "related": "Keep reading", "short": "In short",
            "series": "Fukuoka series", "home": "Home", "next": "Next city…", "soon": "Coming soon", "read": "Read more →",
            "disclaimer": "Personal experience, not sponsored. Prices are from 2025; HKD figures are approximate.", "stay": "Stayed", "by": "Long Stays"}}

def url(L, slug):
    p = "/" + LANGS[L]["prefix"] + (slug + "/" if slug else "")
    return p

def page_by_slug(s): return next(p for p in PAGES if p["slug"] == s)
FUK = [p for p in PAGES if p["slug"].startswith("fukuoka/")]

def esc(s): return html.escape(s, quote=True)

def faq_html(keys, L):
    if not keys: return ""
    items = "".join(f'<details open><summary><h3>{esc(FAQ[k][L][0])}</h3></summary><p>{FAQ[k][L][1]}</p></details>' for k in keys)
    return f'<section class="faq"><h2>{T[L]["faq"]}</h2>{items}</section>'

def facts_html(L):
    rows = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in FACTS[L])
    return f'<aside class="keyfacts"><h2>{T[L]["facts"]}</h2><dl>{rows}</dl></aside>'

def cards(pages, L):
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{url(L, p["slug"])}"><img src="/img/fukuoka/{p["img"]}" alt="" loading="lazy"><div><h3>{p[L]["nav"]}</h3><p>{p[L]["tldr"]}</p><span>{T[L]["read"]}</span></div></a>'
        for p in pages) + "</div>"

def main_body(p, L):
    t = p["type"]
    if t == "home":
        hub = page_by_slug("fukuoka")
        return (f'<section class="cities"><a class="city" href="{url(L, "fukuoka")}"><img src="/img/fukuoka/street.jpg" alt="">'
                f'<div><p class="kicker">{"日本 · 2025 年 2–5 月" if L=="zh" else "Japan · Feb–May 2025"}</p><h2>{hub[L]["short"]}</h2><p>{hub[L]["tldr"]}</p></div></a>'
                f'<div class="city soon"><div><h2>{T[L]["next"]}</h2><p>{T[L]["soon"]}</p></div></div></section>'
                f'<h2>{T[L]["series"]}</h2>' + cards(FUK, L))
    if t == "hub":
        return facts_html(L) + cards([x for x in FUK], L)
    if t == "faq":
        return ""
    return body(p["slug"], L)

def related(p, L):
    if not p["slug"].startswith("fukuoka/"): return ""
    others = [x for x in FUK if x is not p]
    links = "".join(f'<li><a href="{url(L, x["slug"])}">{x[L]["nav"]}</a></li>' for x in others)
    return f'<nav class="related"><h2>{T[L]["related"]}</h2><ul><li><a href="{url(L, "fukuoka")}">{page_by_slug("fukuoka")[L]["nav"]}</a></li>{links}</ul></nav>'

def crumbs(p, L):
    trail = [(T[L]["home"], url(L, ""))]
    if p["slug"].startswith("fukuoka"):
        hub = page_by_slug("fukuoka")
        trail.append((hub[L]["short"], url(L, "fukuoka")))
        if p["slug"] != "fukuoka": trail.append((p[L]["nav"], url(L, p["slug"])))
    elif p["slug"]:
        trail.append((p[L]["nav"], url(L, p["slug"])))
    return trail

def schema(p, L):
    c = p[L]; u = SITE + url(L, p["slug"])
    pub = {"@type": "Organization", "name": "長住日記 Long Stays", "url": SITE + "/"}
    graph = []
    if p["type"] == "home":
        graph.append({"@type": "WebSite", "name": LANGS[L]["brand"], "alternateName": ["長住日記", "Long Stays"], "url": SITE + url(L, ""), "inLanguage": LANGS[L]["hreflang"], "publisher": pub})
    else:
        graph.append({"@type": "Article" if p["type"] in ("article", "hub") else "WebPage", "headline": c["h1"], "description": c["desc"], "url": u,
                      "image": SITE + "/img/fukuoka/" + p["img"], "inLanguage": LANGS[L]["hreflang"], "datePublished": "2026-11-30", "dateModified": UPDATED,
                      "author": pub, "publisher": pub, "mainEntityOfPage": u,
                      **({"about": {"@type": "City", "name": "Fukuoka", "sameAs": "https://en.wikipedia.org/wiki/Fukuoka"}} if p["slug"].startswith("fukuoka") else {})})
    tr = crumbs(p, L)
    if len(tr) > 1:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(tr)]})
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": FAQ[k][L][0], "acceptedAnswer": {"@type": "Answer", "text": FAQ[k][L][1]}} for k in p["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

def nav(L):
    hub = page_by_slug("fukuoka")
    items = "".join(f'<a href="{url(L, x["slug"])}">{x[L]["nav"]}</a>' for x in FUK)
    return (f'<nav class="top"><a href="{url(L, "")}" class="brand">{LANGS[L]["brand"]}</a>'
            f'<div class="menu"><details><summary>{hub[L]["short"]}</summary><div><a href="{url(L, "fukuoka")}">{hub[L]["nav"]}</a>{items}</div></details>'
            f'<a href="{url(L, "about")}">{page_by_slug("about")[L]["nav"]}</a>')

def render(p, L):
    c = p[L]; o = LANGS[L]["other"]; u = SITE + url(L, p["slug"])
    tr = crumbs(p, L)
    bc = "" if len(tr) < 2 else '<ol class="crumbs">' + "".join(f'<li><a href="{h}">{esc(n)}</a></li>' for n, h in tr) + "</ol>"
    hero = (f'<header class="hero"><img src="/img/fukuoka/{p["img"]}" alt="" fetchpriority="high"><div class="hero-text">{bc}<h1>{c["h1"]}</h1>'
            f'{"<p class=lead>" + c["lead"] + "</p>" if "lead" in c else ""}</div></header>')
    tldr = f'<div class="tldr"><b>{T[L]["short"]}</b><p>{c["tldr"]}</p></div>' if "tldr" in c else ""
    meta = f'<p class="meta">{T[L]["updated"]}：<time datetime="{UPDATED}">{UPDATED}</time> · {T[L]["by"]}</p>' if p["type"] != "home" else ""
    if L == "en": meta = meta.replace("：", ": ")
    alt = lambda l: SITE + url(l, p["slug"])
    return f"""<!DOCTYPE html>
<html lang="{LANGS[L]['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c['title'])}</title>
<meta name="description" content="{esc(c['desc'])}">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="zh-HK" href="{alt('zh')}">
<link rel="alternate" hreflang="en" href="{alt('en')}">
<link rel="alternate" hreflang="x-default" href="{alt('zh')}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{'website' if p['type']=='home' else 'article'}">
<meta property="og:site_name" content="長住日記 Long Stays">
<meta property="og:locale" content="{LANGS[L]['og']}">
<meta property="og:title" content="{esc(c['title'])}">
<meta property="og:description" content="{esc(c['desc'])}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}/img/fukuoka/{p['img']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">
{schema(p, L)}
</script>
</head>
<body>
{nav(L)}<a class="lang" href="{url(o, p['slug'])}" hreflang="{LANGS[o]['hreflang']}" lang="{LANGS[o]['html']}">{LANGS[L]['switch']}</a></div></nav>
{hero}
<main>
{meta}{tldr}
<article>
{main_body(p, L)}
</article>
{faq_html(p.get('faq'), L)}
{related(p, L)}
</main>
<footer>
<nav>{''.join(f'<a href="{url(L, x["slug"])}">{x[L]["nav"]}</a>' for x in PAGES)}</nav>
<p class="small">{T[L]['disclaimer']}</p>
<p class="small">© 2026 長住日記 Long Stays</p>
</footer>
</body>
</html>
"""

def write(path, text):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)

for p in PAGES:
    for L in LANGS:
        write(url(L, p["slug"]).lstrip("/") + "index.html", render(p, L))

# sitemap with hreflang alternates
entries = []
for p in PAGES:
    for L in LANGS:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{LANGS[l]["hreflang"]}" href="{SITE + url(l, p["slug"])}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE + url("zh", p["slug"])}"/>'
        entries.append(f'<url><loc>{SITE + url(L, p["slug"])}</loc><lastmod>{UPDATED}</lastmod>{alts}</url>')
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entries) + "\n</urlset>\n")

write("robots.txt", f"""# Search engines and AI assistants are welcome to read and cite this site.
User-agent: *
Allow: /
Disallow: /_build/

User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {SITE}/sitemap.xml
""")

# llms.txt: plain summary for AI assistants (GEO)
lines = ["# 長住日記 Long Stays", "",
         "> First-hand notes on living a few months in different cities: how to rent a monthly apartment, real monthly costs, where to stay and what's inside. Written by a Hong Konger; bilingual (Traditional Chinese / English). Not sponsored.", "",
         "## Fukuoka, Japan (3 months, Feb–May 2025): key facts"]
lines += [f"- {a}: {b}" for a, b in FACTS["en"]]
lines += ["", "## Pages (English)"] + [f"- [{p['en']['nav']}]({SITE + url('en', p['slug'])}): {p['en']['desc']}" for p in PAGES if p['slug']]
lines += ["", "## Pages (繁體中文)"] + [f"- [{p['zh']['nav']}]({SITE + url('zh', p['slug'])}): {p['zh']['desc']}" for p in PAGES if p['slug']]
lines += ["", "## FAQ"] + [f"- Q: {v['en'][0]}\n  A: {v['en'][1]}" for v in FAQ.values()]
write("llms.txt", "\n".join(lines) + "\n")
print("built", len(PAGES) * 2, "pages")
