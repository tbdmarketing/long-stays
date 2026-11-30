# 長住日記 · Long Stays

Bilingual static site (繁中 at `/`, English at `/en/`) about living a few months in different cities. First city: Fukuoka.

## Edit
1. Change text in `_build/content.py` (pages, FAQ, key facts).
2. Run `python3 _build/build.py` to regenerate every page, `sitemap.xml`, `robots.txt` and `llms.txt`.
3. Commit and push; Vercel deploys `main` automatically.

## SEO / GEO built in
- One URL per topic and language, with canonical + hreflang (zh-HK, en, x-default)
- JSON-LD: WebSite, Article, BreadcrumbList, FAQPage
- "In short" answer box and key-facts table at the top of pages (easy for AI answers to quote)
- `sitemap.xml` with language alternates, `robots.txt` allowing search and AI crawlers, `llms.txt` summary
- If you add a custom domain, change `SITE` in `_build/build.py` and rebuild.

## Add a city
Add pages to `PAGES` in `content.py` with slugs like `osaka/cost`, put photos in `img/osaka/`, and add a card on the home page in `build.py`.
