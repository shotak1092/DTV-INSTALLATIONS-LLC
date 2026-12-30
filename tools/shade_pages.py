#!/usr/bin/env python3
"""Generate the shade topic pages for nycshadesandlights.com from the shading-lighting.html template."""
import json, re, html, pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://nycshadesandlights.com"
src = (SITE / "shading-lighting.html").read_text()
lines = src.split("\n")

head_end = next(i for i, l in enumerate(lines) if l.startswith('<script type="application/ld+json">'))
HEAD = "\n".join(lines[:head_end])
hdr_s = next(i for i, l in enumerate(lines) if l.strip().startswith("<header"))
hdr_e = next(i for i, l in enumerate(lines) if l.strip() == "</header>")
HEADER = "\n".join(lines[hdr_s:hdr_e + 1])
ft_s = next(i for i, l in enumerate(lines) if l.strip().startswith("<footer"))
FOOTER = "\n".join(lines[ft_s:])

H2 = "margin: 0; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(30px, 3.4vw, 46px); line-height: 1.1; color: #f6f1e8"
EYE = "font-size: 12px; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55"
P = "margin: 0 0 16px; font-size: 17px; color: #c9c1b4; max-width: 760px"
H3 = "margin: 28px 0 10px; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: 26px; color: #f6f1e8"
CHIP = "display: inline-flex; align-items: center; min-height: 44px; padding: 0 18px; border: 1px solid rgba(236,230,220,0.22); color: #ece6dc; font-size: 13px; letter-spacing: 0.06em"

def esc(s): return html.escape(s, quote=True)

def inline(t):
    """[text](url) -> link, **b** -> strong. Text is trusted (written here)."""
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m.group(2)}" style="text-decoration: underline">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r'<strong style="color: #f6f1e8">\1</strong>', t)
    return t

def body_html(blocks):
    out = []
    for b in blocks:
        if isinstance(b, tuple) and b[0] == "h3":
            out.append(f'<h3 style="{H3}">{inline(b[1])}</h3>')
        elif isinstance(b, tuple) and b[0] == "ul":
            items = "".join(f'<li style="padding: 8px 0; border-top: 1px solid rgba(236,230,220,0.12); font-size: 16px; color: #d4ccbf">{inline(x)}</li>' for x in b[1])
            out.append(f'<ul style="list-style: none; margin: 0 0 20px; padding: 0; max-width: 760px; border-bottom: 1px solid rgba(236,230,220,0.12)">{items}</ul>')
        elif isinstance(b, tuple) and b[0] == "table":
            hd, rows = b[1], b[2]
            th = "".join(f'<th style="text-align: left; padding: 12px 14px; border-bottom: 1px solid rgba(212,175,85,0.5); color: #D4AF55; font-size: 13px; letter-spacing: 0.08em; text-transform: uppercase">{esc(x)}</th>' for x in hd)
            trs = "".join("<tr>" + "".join(f'<td style="padding: 12px 14px; border-bottom: 1px solid rgba(236,230,220,0.12); font-size: 15px; color: #d4ccbf; vertical-align: top">{inline(c)}</td>' for c in r) + "</tr>" for r in rows)
            out.append(f'<div style="overflow-x: auto; margin: 8px 0 24px"><table style="border-collapse: collapse; width: 100%; max-width: 900px"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
        else:
            out.append(f'<p style="{P}">{inline(b)}</p>')
    return "\n".join(out)

def section(i, title, blocks, alt):
    bg = "#12100e" if alt else "#0d0b0a"
    return f'''  <section style="background: {bg}; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1000px; margin: 0 auto; padding: 80px 32px">
      <div style="{EYE}; margin-bottom: 14px">{i:02d}</div>
      <h2 style="{H2}; margin-bottom: 24px">{esc(title)}</h2>
{body_html(blocks)}
    </div>
  </section>'''

def photos(items):
    figs = "".join(f'<figure style="margin: 0; position: relative; overflow: hidden; background: #12100e; aspect-ratio: 4 / 3"><img src="assets/work/{f}" alt="{esc(a)}" loading="lazy" decoding="async" style="width: 100%; height: 100%; object-fit: cover"><figcaption style="position: absolute; left: 0; right: 0; bottom: 0; padding: 28px 16px 12px; background: linear-gradient(0deg, rgba(13,11,10,0.9), rgba(13,11,10,0)); font-size: 13px; line-height: 1.4; color: #ece6dc">{esc(a)}</figcaption></figure>' for f, a in items)
    return f'''  <section aria-label="Project photos" style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)"><div style="max-width: 1320px; margin: 0 auto; padding: 72px 32px; display: flex; flex-direction: column; gap: 30px"><div style="{EYE}">Installed by NYC Shades &amp; Lights</div><div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 14px">{figs}</div></div></section>'''

def faq_html(faq):
    det = "".join(f'<details style="border-top: 1px solid rgba(236,230,220,0.14); padding: 22px 0"><summary style="cursor: pointer; font-family: \'Bodoni Moda\', serif; font-size: 22px; color: #f6f1e8">{esc(q)}</summary><p style="margin: 14px 0 0; max-width: 820px; font-size: 16px; color: #c9c1b4">{inline(a)}</p></details>' for q, a in faq)
    return f'''  <section style="background: #12100e; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1000px; margin: 0 auto; padding: 96px 32px">
      <div style="display: flex; flex-direction: column; gap: 14px; margin-bottom: 36px"><div style="{EYE}">Questions</div>
        <h2 style="{H2}">Frequently asked.</h2></div>
      <div style="border-bottom: 1px solid rgba(236,230,220,0.14)">{det}</div>
    </div>
  </section>'''

RELATED = [("shading-lighting.html", "Shades &amp; Lighting"), ("lutron-shades.html", "Lutron Shades"),
           ("roller-blackout-solar-shades.html", "Roller, Blackout &amp; Solar"), ("motorized-shades-cost.html", "Shade Cost Guide"),
           ("motorized-shades-nyc.html", "Motorized Shades NYC"), ("motorized-shades-manhattan.html", "Shades in Manhattan"), ("motorized-shades-brooklyn.html", "Shades in Brooklyn"),
           ("smart-home.html", "Smart Home"), ("contact.html", "Request a Quote")]

def related(slug):
    chips = "".join(f'<a href="{h}" style="{CHIP}">{t}</a>' for h, t in RELATED if h != slug)
    return f'''  <section style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1320px; margin: 0 auto; padding: 64px 32px; display: flex; flex-direction: column; gap: 22px">
      <div style="{EYE}">More on shades &amp; lighting</div>
      <div style="display: flex; flex-wrap: wrap; gap: 10px">{chips}</div>
    </div>
  </section>'''

def cta():
    return f'''  <section style="background: #12100e; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1000px; margin: 0 auto; padding: 80px 32px; display: flex; flex-direction: column; gap: 18px">
      <h2 style="{H2}">Tell us about the windows.</h2>
      <p style="{P}">Send a few photos and rough window sizes, or book a site visit. We measure, recommend fabrics and controls, and give you a written quote.</p>
      <div style="display: flex; flex-wrap: wrap; gap: 14px"><a href="contact.html" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; background: #D4AF55; color: #15110d; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase">Request a Quote</a><a href="tel:2125401199" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; border: 1px solid rgba(236,230,220,0.5); color: #ece6dc; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase">Call (212) 540-1199</a></div>
    </div>
  </section>'''

def build(p):
    slug = p["slug"]
    url = f"{DOMAIN}/{slug}"
    head = HEAD
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(p['title'])}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(p["title"]), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + f"{DOMAIN}/assets/work/{p['hero']}", head)
    strip = lambda s: re.sub(r"<[^>]+>|\*\*|\[([^\]]+)\]\([^)]+\)", lambda m: m.group(1) or "", s)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": p["h1"], "serviceType": p.get("service", "Motorized shade installation"), "url": url,
         "areaServed": p.get("area", ["Manhattan", "Brooklyn", "Queens", "Staten Island", "The Bronx", "Long Island", "Westchester", "New Jersey", "Connecticut"]),
         "provider": {"@type": "HomeAndConstructionBusiness", "name": "NYC Shades & Lights", "parentOrganization": {"@type": "Organization", "name": "DTV Installations LLC"},
                      "telephone": "+1-212-540-1199", "url": DOMAIN + "/", "address": {"@type": "PostalAddress", "streetAddress": "2205 Avenue Z, Office 2B", "addressLocality": "Brooklyn", "addressRegion": "NY", "postalCode": "11235", "addressCountry": "US"}}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Shades & Lighting", "item": DOMAIN + "/shading-lighting.html"},
            {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]}]}
    hero = f'''  <section style="position: relative; overflow: hidden; min-height: 600px; display: flex; align-items: flex-end; background: #0d0b0a">
    <img src="assets/work/{p['hero']}" alt="" aria-hidden="true" fetchpriority="high" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
    <div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(90deg, rgba(13,11,10,0.8) 0%, rgba(13,11,10,0.5) 55%, rgba(13,11,10,0.15) 100%), linear-gradient(0deg, rgba(13,11,10,0.88) 0%, rgba(13,11,10,0) 50%)"></div>
    <div style="position: relative; width: 100%; max-width: 1320px; margin: 0 auto; padding: 140px 32px 80px; box-sizing: border-box; display: flex; flex-direction: column; gap: 22px; text-shadow: 0 2px 18px rgba(0,0,0,0.8)">
      <div style="display: flex; align-items: center; gap: 14px; font-size: 12px; font-weight: 700; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55"><span aria-hidden="true" style="width: 36px; height: 2px; background: #D4AF55"></span><a href="shading-lighting.html" style="color: #D4AF55">Shades &amp; Lighting</a></div>
      <h1 style="margin: 0; max-width: 960px; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(38px, 4.8vw, 68px); line-height: 1.05; color: #f6f1e8">{esc(p['h1'])}</h1>
      <p style="margin: 0; max-width: 720px; font-size: 18px; color: #d4ccbf">{inline(p['lead'])}</p>
      <div style="display: flex; flex-wrap: wrap; gap: 14px; padding-top: 6px">
        <a href="contact.html" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; background: #D4AF55; color: #15110d; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase">Request a Quote</a>
        <a href="tel:2125401199" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; border: 1px solid rgba(236,230,220,0.5); color: #ece6dc; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase">Call (212) 540-1199</a>
      </div>
    </div>
  </section>'''
    secs = "\n".join(section(i + 1, t, b, i % 2 == 1) for i, (t, b) in enumerate(p["sections"]))
    page = (head + "\n" + f'<script type="application/ld+json">{json.dumps(ld)}</script>\n</head>\n<body>\n'
            '<div style="background: #0d0b0a; color: #ece6dc; font-family: Manrope, system-ui, sans-serif; font-size: 16px; line-height: 1.6">\n'
            + HEADER + "\n" + hero + "\n" + secs + "\n" + photos(p["photos"]) + "\n" + faq_html(p["faq"]) + "\n" + cta() + "\n" + related(slug) + "\n" + FOOTER)
    # every page here sits under Residential in the nav; keep the Residential tab highlighted as on shading-lighting.html
    (SITE / slug).write_text(page)
    return slug

if __name__ == "__main__":
    from shade_content import PAGES
    for p in PAGES:
        print("built", build(p))
