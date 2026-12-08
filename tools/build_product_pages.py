#!/usr/bin/env python3
"""Generate SEO-friendly static product pages and sitemap after editing products.json."""
import json, pathlib, html
root = pathlib.Path(__file__).resolve().parents[1]
products = json.loads((root / 'data/products.json').read_text(encoding='utf-8'))
settings = json.loads((root / 'data/settings.json').read_text(encoding='utf-8'))
base = settings.get('site_url', 'https://YOUR-GITHUB-USERNAME.github.io/YOUR-REPOSITORY').rstrip('/')
product_dir = root / 'products'
product_dir.mkdir(exist_ok=True)
for p in products:
    slug = p['slug']
    title = html.escape(p['name'] + ' | خرید از MiddleMist')
    desc = html.escape(p.get('description') or 'مشاهده مشخصات و ثبت سفارش ' + p['name'] + ' از فروشگاه MiddleMist')
    image = html.escape(base + '/' + p['main_image'])
    header = '''<div class="petal-field" aria-hidden="true"></div><div class="sadaf-flower-cursor" aria-hidden="true"><span>✿</span></div><header class="site-header"><a class="brand" href="index.html"><span class="brand-mark">✿</span><span>MiddleMist<small>FLOWERS &amp; MOMENTS</small></span></a><nav class="site-navigation"><a href="index.html">خانه</a><a href="index.html#products">محصولات</a><a href="favorites.html">موردعلاقه‌ها <span id="favorites-count">0</span></a><a href="cart.html">سبد خرید <span class="cart-count">0</span></a><button class="theme-toggle" type="button">◐ <span>تغییر تم</span></button></nav></header>'''
    page = f'''<!doctype html><html lang="fa" dir="rtl" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="../"><meta name="description" content="{desc}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{base}/products/{slug}.html"><meta property="og:site_name" content="MiddleMist"><meta property="og:type" content="product"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{image}"><meta name="twitter:card" content="summary_large_image"><title>{title}</title><link rel="stylesheet" href="assets/style.css"><link rel="stylesheet" href="assets/static-overrides.css"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"Product","name":{json.dumps(p['name'],ensure_ascii=False)},"description":{json.dumps(p.get('description') or desc,ensure_ascii=False)},"image":{json.dumps(image)},"sku":{json.dumps(str(p.get('code','')))},"brand":{{"@type":"Brand","name":"MiddleMist"}},"offers":{{"@type":"Offer","priceCurrency":"IRR","price":{json.dumps(str(int(p['price'])*10))},"availability":"https://schema.org/InStock"}}}}</script></head><body class="sadaf-storefront">{header}<main class="container"><section class="cart-heading"><span class="eyebrow">MIDDLEMIST PRODUCT</span><h1>{title}</h1><p>{desc}</p></section><div id="product-detail" data-product-slug="{html.escape(slug)}"></div></main><footer class="site-footer"><a href="index.html">MiddleMist · بازگشت به فروشگاه</a></footer><script src="assets/static-app.js" defer></script></body></html>'''
    (product_dir / f'{slug}.html').write_text(page, encoding='utf-8')
urls = [base + '/', base + '/index.html', base + '/cart.html', base + '/favorites.html', base + '/checkout.html'] + [base + '/products/' + p['slug'] + '.html' for p in products]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>' + html.escape(u) + '</loc></url>' for u in urls) + '</urlset>'
(root / 'sitemap.xml').write_text(xml, encoding='utf-8')
(root / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + base + '/sitemap.xml\n', encoding='utf-8')
