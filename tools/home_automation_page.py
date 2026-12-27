"""Rewrite the body copy, FAQ and head tags of site/smart-home.html for "home automation NYC". Photos stay first. Safe to re-run."""
import json, pathlib, re, html
HERE = pathlib.Path(__file__).resolve().parent
ns = {"__file__": str(HERE / "office_av_pages.py")}
exec((HERE / "office_av_pages.py").read_text().split("\nPAGES = ")[0], ns)
section, faq_html, A, e = ns["section"], ns["faq_html"], ns["A"], html.escape
F = HERE.parent / "site" / "smart-home.html"
TITLE = "Home Automation NYC | Smart Home Installers New York"
DESC = "Home automation in New York: lighting, shades, audio, TVs, cameras and Wi-Fi on one app. Apartments, co-ops and townhouses. Lutron dealer. (212) 540-1199."
H1 = "Home Automation in New York"
LEAD = "We design, install and program home automation for apartments, co-ops, condos and townhouses in New York City. Lights, shades, music, TVs, cameras and Wi-Fi run from one keypad, one app or a schedule."
S = [
 ("What we automate", [f'A smart home works when every part talks to the others. We plan it as one home automation system instead of six apps on your phone. Lighting and shades are where most homes start, and the rest builds on that.', f'See <a href="shading-lighting.html" {A}>lighting control</a>, <a href="window-treatments-nyc.html" {A}>motorized window treatments</a>, <a href="home-audio.html" {A}>home audio</a>, <a href="home-theater.html" {A}>home theaters</a> and <a href="cctv.html" {A}>cameras</a> for each part on its own.'],
  ["Lighting: scenes, dimming and schedules", "Motorized shades and drapery that follow the sun", "Music in every room, indoors and on the terrace", "TVs, projectors and theater rooms on one remote", "Thermostats, cameras, intercom and door access", "Wi-Fi and a wired network that hold it all together"]),
 ("Which home automation system fits", [f'We don\'t push one brand. For lights and shades we use Lutron, and we\'re an <a href="lutron-dealer-nyc.html" {A}>authorized Lutron dealer</a>. When TVs and audio need to join in, we add a control system on top.', f'Not sure between the two smaller Lutron systems? We compare them in <a href="blog/lutron-caseta-vs-radiora-3.html" {A}>Cas&eacute;ta vs RadioRA 3</a>.'],
  ["Lutron Caséta: a few rooms or a rental", "Lutron RadioRA 3: whole apartments and houses, mostly wireless", "Lutron HomeWorks: large homes and full renovations", "URC or Control4: TVs, audio and the house on one remote and app", "Savant and Crestron: we work with both"]),
 ("Home automation in finished apartments", ["Most New York homes are already finished, and nobody wants plaster dust. Wireless dimmers, battery shades and wireless keypads cover a lot without opening a wall.", f'Pre-war brick and plaster are normal for us. We plan the cable paths first and only pull wire where it\'s worth it. More on city buildings on our <a href="smart-home-manhattan.html" {A}>Manhattan smart home page</a>.'],
  ["Wireless dimmers in your existing switch boxes", "Battery shades with no wire to the window", "Keypads that mount with no new wiring", "Add rooms later on the same system"]),
 ("Renovations and new construction", ["If the walls are open, wire it now. Home runs for lighting panels, shade power, speakers, TVs and network cost far less before the drywall goes up. We mark up the plan and work with your architect, designer and electrician."],
  ["Low-voltage plan drawn on your floor plan", "Lighting panels and keypads in place of banks of switches", "Shade pockets and power before the ceiling closes", "One labeled rack for network, audio and control"]),
 ("Fixing a system someone else installed", ["Bought a home with a system nobody can explain? Installer gone? We look at what's there, tell you what still works, and repair, reprogram or replace the parts that don't. If the wiring is still good, we reuse it."],
  ["Lutron, URC and Control4 programming changes", "Dead keypads, remotes and dimmers", "Weak Wi-Fi behind most smart home problems", "Old systems moved to a current app"]),
 ("How the job runs", [f'We visit, look at the panel, windows, walls and network, and ask how you use each room. You get a written, itemized quote. The same team installs, programs and shows you how to use it. We\'ve done this in New York since 2007, on more than 1,000 projects. <a href="reviews.html" {A}>Read the reviews</a>.'],
  ["Site visit and system plan", "Written, itemized quote", "Installation around building rules", "Programming and a walkthrough", "One year on labor and parts"]),
]
Q = [
 ("How much does home automation cost in New York?", "It depends on how many rooms, how many shades and dimmers, and whether the walls are open. A few rooms of lights and shades is a small job. A whole apartment with audio, theater and network is a much larger one. You get a written, itemized quote after a site visit, so you can see what each part costs and do it in stages."),
 ("Can you automate an apartment without opening the walls?", "Often, yes. Wireless dimmers, battery shades and wireless keypads cover most of what people want in a finished apartment."),
 ("Which home automation system is best?", "For lights and shades, Lutron. If you also want TVs and audio on the same remote and app, we add URC or Control4. We pick it based on your home, not a package."),
 ("How long does installation take?", "It depends on the size of the job, and the schedule is in your quote. A few rooms in a finished apartment goes quickly. A whole-home system during a renovation is done in stages: wiring while the walls are open, then equipment and programming near the end."),
 ("Do you work in co-ops and condos?", "Yes. We carry $2M in liability coverage, send the building its certificate of insurance and follow the alteration rules."),
 ("Can you take over a system another company installed?", "Usually. We check what's there first, then repair, reprogram or replace what's needed."),
 ("Does it still work if the internet goes down?", "Lutron keypads, dimmers and shades keep working inside the home without internet. Control from outside the home and voice assistants need the connection."),
 ("Do you support the system after it's installed?", "Yes. Labor and parts carry a one-year warranty, and we offer remote help and service visits after that."),
]
t = F.read_text()
def sub(p, r, s, n=1):
    s2, k = re.subn(p, lambda m: r, s, count=n, flags=re.S); assert k, p; return s2
t = sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", t)
for k in ('name="description"',): t = sub(rf'<meta {k} content="[^"]*">', f'<meta {k} content="{e(DESC)}">', t)
t = sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">', t)
t = sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(DESC)}">', t)
ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in Q]}
t = sub(r'<script type="application/ld\+json" data-faq>.*?</script>', f'<script type="application/ld+json" data-faq>{json.dumps(ld, ensure_ascii=False)}</script>', t)
def ldfix(m):
    d = json.loads(m.group(1))
    if d.get("@type") == "Service": d.update(name=H1, serviceType="Home automation")
    if d.get("@type") == "HomeAndConstructionBusiness": d["description"] = DESC
    if d.get("@type") == "BreadcrumbList": d["itemListElement"][-1]["name"] = "Home Automation"
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
t = re.sub(r'<script type="application/ld\+json">(\{.*?\})</script>', ldfix, t, flags=re.S)
if '"serviceType": "Home automation"' not in t:
    biz = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness".*?)</script>', (HERE.parent / "site" / "lutron-dealer-nyc.html").read_text()).group(1))
    svc = {"@context": "https://schema.org", "@type": "Service", "name": H1, "serviceType": "Home automation", "provider": {"@id": "https://nycshadesandlights.com/#business"}, "areaServed": biz.get("areaServed"), "url": "https://nycshadesandlights.com/smart-home.html"}
    t = t.replace('<script type="application/ld+json" data-faq>', f'<script type="application/ld+json">{json.dumps(svc, ensure_ascii=False)}</script>\n<script type="application/ld+json" data-faq>', 1)
t = sub(r'(?<=color: #f6f1e8">)[^<]*(?=</h1>)', H1, t)
t = sub(r'(?<=max-width: 680px; font-size: 18px; color: #d4ccbf">).*?(?=</p>)', e(LEAD, quote=False), t)
pf = t.index("<section data-pf"); a = t.index("</section>", pf) + len("</section>")
b = t.rfind("<section", 0, t.index(">More Residential<"))
t = t[:a] + "\n" + "\n".join(section(i + 1, h, ps, li, dark=i % 2 == 0) for i, (h, ps, li) in enumerate(S)) + "\n" + faq_html(Q) + "\n  " + t[b:]
F.write_text(t)
print("words", len(re.sub(r"<[^>]+>", " ", t[a:]).split()), "title", len(TITLE), "desc", len(DESC))
