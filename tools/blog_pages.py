#!/usr/bin/env python3
"""Build /blog/ for nycshadesandlights.com from the site's own header/footer."""
import json, re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import shade_pages as sp
from blog_content import POSTS

SITE = sp.SITE
DOMAIN = sp.DOMAIN
OUT = SITE / "blog"
OUT.mkdir(exist_ok=True)

def rebase(s):
    """Prefix relative href/src with ../ so pages in /blog/ resolve."""
    def fix(m):
        attr, q, v = m.group(1), m.group(2), m.group(3)
        if re.match(r"^(https?:|mailto:|tel:|#|//|/|data:|\.\./)", v):
            return m.group(0)
        return f'{attr}={q}../{v}{q}'
    return re.sub(r'\b(href|src)=(["\'])([^"\']+)\2', fix, s)

def head_for(title, desc, url, img):
    h = sp.HEAD
    h = re.sub(r"<title>.*?</title>", f"<title>{sp.esc(title)}</title>", h)
    for prop, val in [('name="description"', desc), ('property="og:title"', title), ('property="og:description"', desc)]:
        h = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + sp.esc(val), h)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, h)
    h = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + img, h)
    h = h.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    return rebase(h)

def shell(head, ld, body):
    return (head + "\n" + f'<script type="application/ld+json">{json.dumps(ld)}</script>\n</head>\n<body>\n'
            '<div style="background: #0d0b0a; color: #ece6dc; font-family: Manrope, system-ui, sans-serif; font-size: 16px; line-height: 1.6">\n'
            + rebase(sp.HEADER) + "\n" + body + "\n" + rebase(sp.FOOTER))

def fmt_date(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def post_page(p):
    url = f"{DOMAIN}/blog/{p['slug']}.html"
    img = f"{DOMAIN}/assets/work/{p['hero']}"
    body_blocks = []
    for title, blocks in p["sections"]:
        body_blocks.append(f'<h2 style="margin: 44px 0 16px; font-family: \'Bodoni Moda\', serif; font-weight: 400; font-size: clamp(26px, 3vw, 38px); line-height: 1.15; color: #f6f1e8">{sp.esc(title)}</h2>')
        body_blocks.append(sp.body_html(blocks))
    faq = p.get("faq", [])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p["h1"], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
         "image": img, "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "NYC Shades & Lights"},
         "publisher": {"@type": "Organization", "name": "NYC Shades & Lights", "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/img/nycsl-logo.png"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": DOMAIN + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]}]}
    if faq:
        strip = lambda s: re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s).replace("**", "")
        ld["@graph"].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]})
    hero = f'''  <section style="position: relative; overflow: hidden; min-height: 520px; display: flex; align-items: flex-end; background: #0d0b0a">
    <img src="../assets/work/{p['hero']}" alt="" aria-hidden="true" fetchpriority="high" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
    <div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(90deg, rgba(13,11,10,0.82) 0%, rgba(13,11,10,0.5) 60%, rgba(13,11,10,0.2) 100%), linear-gradient(0deg, rgba(13,11,10,0.9) 0%, rgba(13,11,10,0) 50%)"></div>
    <div style="position: relative; width: 100%; max-width: 1000px; margin: 0 auto; padding: 130px 32px 64px; box-sizing: border-box; display: flex; flex-direction: column; gap: 18px; text-shadow: 0 2px 18px rgba(0,0,0,0.8)">
      <div style="font-size: 12px; font-weight: 700; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55"><a href="index.html" style="color: #D4AF55">Blog</a> · {fmt_date(p['date'])}</div>
      <h1 style="margin: 0; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(34px, 4.4vw, 60px); line-height: 1.06; color: #f6f1e8">{sp.esc(p['h1'])}</h1>
    </div>
  </section>'''
    article = f'''  <article style="background: #0d0b0a"><div style="max-width: 820px; margin: 0 auto; padding: 56px 32px 80px">
<p style="margin: 0 0 20px; font-size: 20px; color: #e3dbcf; line-height: 1.55">{sp.inline(p['lead'])}</p>
{"".join(body_blocks)}
  </div></article>'''
    faq_html = sp.faq_html(faq) if faq else ""
    rel = [x for x in POSTS if x["slug"] != p["slug"]]
    more = "".join(f'<a href="{x["slug"]}.html" style="{sp.CHIP}">{sp.esc(x["h1"])}</a>' for x in rel)
    more += "".join(f'<a href="../{h}" style="{sp.CHIP}">{t}</a>' for h, t in [("shading-lighting.html", "Shades &amp; Lighting"), ("lutron-shades.html", "Lutron Shades"), ("motorized-shades-cost.html", "Shade Cost Guide")])
    tail = f'''  <section style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)"><div style="max-width: 1320px; margin: 0 auto; padding: 56px 32px; display: flex; flex-direction: column; gap: 22px"><div style="{sp.EYE}">Keep reading</div><div style="display: flex; flex-wrap: wrap; gap: 10px">{more}</div></div></section>'''
    body = hero + "\n" + article + "\n" + faq_html + "\n" + rebase(sp.cta()) + "\n" + tail
    (OUT / f"{p['slug']}.html").write_text(shell(head_for(p["title"], p["desc"], url, img), ld, body))

def index_page():
    url = DOMAIN + "/blog/"
    cards = "".join(f'''<a href="{p['slug']}.html" style="display: flex; flex-direction: column; background: #12100e; border: 1px solid rgba(236,230,220,0.1); color: #ece6dc"><div style="aspect-ratio: 16 / 10; overflow: hidden"><img src="../assets/work/{p['hero']}" alt="{sp.esc(p['alt'])}" loading="lazy" style="width: 100%; height: 100%; object-fit: cover"></div><div style="padding: 22px 22px 26px; display: flex; flex-direction: column; gap: 10px"><span style="font-size: 12px; letter-spacing: 0.2em; text-transform: uppercase; color: #D4AF55">{fmt_date(p['date'])}</span><span style="font-family: 'Bodoni Moda', serif; font-size: 24px; line-height: 1.2; color: #f6f1e8">{sp.esc(p['h1'])}</span><span style="font-size: 15px; color: #c9c1b4">{sp.esc(p['desc'])}</span></div></a>''' for p in sorted(POSTS, key=lambda x: x["date"], reverse=True))
    body = f'''  <section style="background: #0d0b0a"><div style="max-width: 1320px; margin: 0 auto; padding: 120px 32px 96px; display: flex; flex-direction: column; gap: 40px">
    <div style="display: flex; flex-direction: column; gap: 16px; max-width: 760px"><div style="{sp.EYE}">Blog</div><h1 style="margin: 0; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(38px, 4.8vw, 64px); line-height: 1.05; color: #f6f1e8">Shades, lighting and smart homes in NYC.</h1><p style="margin: 0; font-size: 18px; color: #c9c1b4">Straight answers from the crew that measures, installs and programs Lutron shades and lighting across New York.</p></div>
    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 340px), 1fr)); gap: 20px">{cards}</div>
  </div></section>'''
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "NYC Shades & Lights Blog", "url": url,
          "blogPost": [{"@type": "BlogPosting", "headline": p["h1"], "url": f"{DOMAIN}/blog/{p['slug']}.html", "datePublished": p["date"]} for p in POSTS]}
    (OUT / "index.html").write_text(shell(head_for("Blog | Motorized Shades & Lighting in NYC | NYC Shades & Lights",
        "Plain answers on motorized shades, Lutron lighting control and smart homes in New York, from the NYC Shades & Lights install team.", url,
        DOMAIN + "/assets/work/" + POSTS[0]["hero"]), ld, body))

if __name__ == "__main__":
    for p in POSTS:
        post_page(p); print("post", p["slug"])
    index_page(); print("index")
