"""Build projects.html and one page per real job. Photos first. Only facts visible in the photos or given by Shota. Safe to re-run.
To add a neighborhood: change place/title/h1 for that project and re-run, then nav_menus.py."""
import json, pathlib, re, html
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "office_av_pages.py").read_text()
a, rest = src.split("\nPAGES = ", 1)
ns = {"__file__": str(HERE / "office_av_pages.py")}
exec(a + "\nPAGES = []\n" + rest[rest.index("\ndef build(p):"):rest.index("\nimport sys")], ns)
A, H2, e, SITE, BASE = ns["A"], ns["H2"], html.escape, ns["SITE"], ns["BASE"]
W = "dtv-installations-"
CSS = "<style>.pj{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:12px}.pj figure{margin:0;position:relative;overflow:hidden;background:#12100e;aspect-ratio:4/5}.pj.w figure{aspect-ratio:4/3}.pj img{width:100%;height:100%;object-fit:cover}.pj figcaption{position:absolute;left:0;right:0;bottom:0;padding:34px 16px 12px;background:linear-gradient(0deg,rgba(13,11,10,.9),rgba(13,11,10,0));font-size:13px;color:#ece6dc}@media(max-width:640px){.pj{grid-template-columns:1fr 1fr;gap:8px}.pj figcaption{font-size:12px;padding:26px 10px 9px}}</style>"
old_cards = ns["cards"]
def grid(wide, photos):
    f = "".join(f'<figure><img src="assets/work/{W}{i}.webp" alt="{e(c)}"{" loading=lazy" if n > 2 else ""} decoding="async"><figcaption>{e(c)}</figcaption></figure>' for n, (i, c) in enumerate(photos))
    return f'  <section aria-label="Project photos" style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)">{CSS}<div style="max-width: 1320px; margin: 0 auto; padding: 48px 32px"><div class="pj{" w" if wide else ""}">{f}</div></div></section>'
ns["cards"], ns["figure"] = grid, lambda *x: ""
WARR = ns["COMMON_FAQ_WARRANTY"]
P = [
 dict(slug="project-manhattan-loft-recessed-shades", card="Manhattan loft: shades hidden in the ceiling", place="Manhattan",
  title="Manhattan Loft Recessed Motorized Shades | Project", h1="Recessed Motorized Shades in a Manhattan Loft",
  desc="How we hid motorized shades in the ceiling of a Manhattan loft with arched windows: pockets, side channels and the finished room, in photos.",
  lead="Tall arched windows, finished walls and nothing on show. The shades disappear into the ceiling when they're up.",
  wide=False, img="loft-shades-built-ins", photos=[("loft-shades-built-ins", "Finished: three shades over the window wall"), ("loft-shade-pockets-framing-windows", "Before: ceiling opened above each window"), ("shade-pocket-framing-loft", "Metal pocket set into the ceiling framing"), ("shade-pocket-arched-window", "Pocket and side channels around an arched window"), ("roller-shade-half-lowered-loft", "Shade halfway down, running in its channel"), ("shade-side-channel-detail", "Fabric and hem bar meeting the sill")],
  sections=[("The job", ["The windows are the best thing in this loft, so a box or a bracket above them was the wrong answer. We opened the ceiling at each window and set a metal pocket into the framing, so the roller sits above the ceiling line.", "The window tops are arched and the shades are straight. The pocket sits in front of the arch, so the shade drops clean across the whole opening."], ["Ceiling pocket at each window", "Side channels set into the window returns", "Motorized roller shades", "Straight shades over arched windows"]),
   ("Why the side channels matter", [f'A normal roller shade leaves a strip of light down each side. Here the fabric edge runs inside a channel, and the hem bar closes on the sill. That\'s what makes a room properly dark. See <a href="roller-blackout-solar-shades.html" {A}>blackout, solar and roller shades compared</a>.'], []),
   ("When to call us on a job like this", [f'Before the ceiling closes. Pockets, channels and shade wire all go in during the rough work, together with the contractor. In a finished apartment there are other ways, like <a href="battery-operated-window-treatments-nyc.html" {A}>battery shades</a> with a slim cover.'], ["Measure while the framing is open", "Pocket size agreed with the contractor", "Shade wire run before drywall", "Shades hung after paint"])],
  faqs=[("Can you hide shades in the ceiling of an existing loft?", "Yes, if the ceiling can be opened above the windows. The pocket needs depth, so we check for beams, pipes and sprinklers first."), ("Do roller shades work on arched windows?", "Yes. A straight shade mounted in front of the arch covers the whole opening when it's down and disappears when it's up."), WARR]),
 dict(slug="project-manhattan-terrace-solar-shades", card="Manhattan terrace: solar shades over a wall of glass", place="Manhattan",
  title="Solar Shades for a Manhattan Terrace | Project", h1="Solar Shades on a Manhattan Terrace Wall",
  desc="Motorized solar shades over a full wall of glass facing a Manhattan terrace, hidden in a slot in the ceiling. Project photos and how it works.",
  lead="A full wall of glass onto a terrace. The shades cut the glare and you still see the skyline through them.",
  wide=False, img="terrace-solar-shades-manhattan", photos=[("terrace-solar-shades-manhattan", "Solar shades lowered halfway across the glass"), ("ceiling-shade-pocket-solar-fabric", "The shades drop from a slot in the ceiling"), ("recessed-shade-pocket-terrace-slider", "Shades up, with the full terrace view")],
  sections=[("The job", ["Floor-to-ceiling glass and sliding doors look great until the sun hits. This room needed shade without losing the terrace.", "Several shades sit side by side in one long ceiling slot, lined up with the frames of the glass. Up, you only see a thin line in the ceiling."], ["Row of motorized solar shades", "One continuous ceiling slot", "Gaps lined up with the door frames", "Clear path to the terrace when raised"]),
   ("Why solar fabric here", [f'Solar fabric is a fine mesh. It takes down glare and heat and you can still see out in the daytime. At night, with the lights on, people can see in, so bedrooms usually need a second blackout shade. More in our guide to <a href="blog/shades-for-floor-to-ceiling-windows-nyc.html" {A}>shades for floor-to-ceiling windows</a>.'], [])],
  faqs=[("Can you see through solar shades?", "In the daytime, yes. The lower the openness number of the fabric, the less you see and the more glare it blocks. We bring samples and hold them up to your glass."), ("Will shades block my sliding door?", "No. Raised, they sit above the door. We split the shades at the door frames so you can lift one and leave the rest down."), WARR]),
 dict(slug="project-brooklyn-bedroom-blackout-shades", card="Brooklyn bedroom: blackout shades on tall windows", place="Brooklyn",
  title="Brooklyn Bedroom Blackout Shades | Project", h1="Blackout Shades in a Brooklyn Bedroom",
  desc="Motorized blackout shades on two tall, narrow bedroom windows in Brooklyn, with black covers that match the window frames. Photos up and down.",
  lead="Two tall, narrow windows with a rooftop view, and a bedroom that has to get dark.",
  wide=False, img="brooklyn-bedroom-shades-raised", photos=[("brooklyn-bedroom-shades-raised", "Shades halfway, with the rooftops in view"), ("brooklyn-bedroom-blackout-shades-lowered", "Shades fully down")],
  sections=[("The job", ["The shades mount on the finished wall above each window, and a black cover hides the roller. The covers match the black window frames, so they look like part of the window.", "The fabric is light on the room side to match the walls. The blackout layer does its work without making the room feel heavy."], ["Two motorized blackout roller shades", "Black covers matched to the window frames", "Mounted on finished walls", "Wider than the window to cut light at the sides"]),
   ("How dark does it get", [f'Dark enough to sleep past sunrise. A thin line of light still shows around the edges, as you can see in the photo. If you want none, we add side channels, like in this <a href="project-manhattan-loft-recessed-shades.html" {A}>Manhattan loft</a>. More about our work in the borough: <a href="motorized-shades-brooklyn.html" {A}>motorized shades in Brooklyn</a>.'], [])],
  faqs=[("Do blackout shades need construction?", "No. They can mount on a finished wall or inside the window. A battery motor means no wiring either."), ("Can the cover match my window frames?", "Yes. Covers come in several finishes, and black, white and bronze are common ones. We match them on site."), WARR]),
 dict(slug="project-double-height-living-room-shades", card="Double-height living room: solar shades on two levels", place="Private house",
  title="Double-Height Living Room Motorized Shades | Project", h1="Motorized Shades in a Double-Height Living Room",
  desc="Motorized solar shades on two levels of windows in a double-height living room, plus the kitchen. See the same room with shades up, halfway and down.",
  lead="Two levels of windows, too high to reach. The same room with the shades up, halfway and down.",
  wide=True, img="double-height-living-room-solar-shades-lowered", photos=[("double-height-living-room-shades-raised", "Shades up"), ("double-height-solar-shades-half-open", "Shades halfway"), ("double-height-living-room-solar-shades-lowered", "Shades down"), ("kitchen-window-solar-shade", "Kitchen: solar shade over the sink window")],
  sections=[("The job", ["Nobody climbs a ladder to close a shade. In a room this tall a motor isn't a luxury, it's the only way the upper windows get used.", "The upper and lower windows have their own shades, and they line up when they stop. The fabric is light and close to the wall color, so the room stays bright with everything down."], ["Solar shades on upper and lower windows", "Shades on the terrace doors", "Solar shade over the kitchen sink window", "Levels set so the hems line up"]),
   ("Living with it", [f'Lower the upper shades in the afternoon to keep sun off the TV and floors, and leave the lower ones open for the garden. Put it on a schedule and you stop thinking about it. The shades can share a keypad with the lights. See <a href="shading-lighting.html" {A}>lighting control</a>.'], [])],
  faqs=[("How do you install shades on high windows?", "With a scaffold and floor protection. We measure from the scaffold as well, because high windows are rarely exactly square."), ("Should high shades be wired or battery?", "Wired, if you can get power there. Changing batteries at that height is a job in itself. If the walls are closed, we look at the options on site."), WARR]),
 dict(slug="project-waterfront-bedroom-shades", card="Waterfront bedroom: morning glare, solved", place="Private house",
  title="Waterfront Bedroom Blackout Shades | Project", h1="Blackout Shades for a Waterfront Bedroom",
  desc="A waterfront bedroom with a wide window and a sliding door, before and after motorized room-darkening shades. Three photos from the same spot.",
  lead="A water view is great at noon and bright at 6 AM. Here's the same bedroom before, halfway and closed.",
  wide=False, img="waterfront-bedroom-shades-mid", photos=[("waterfront-bedroom-before-shades", "Before: open to the water"), ("waterfront-bedroom-shades-mid", "Shades halfway"), ("waterfront-bedroom-shades-lowered", "Shades down")],
  sections=[("The job", ["Two very different openings in one room: a wide window and a sliding door to the deck. Both have the same fabric and the same style of white cover, so they read as a set.", "The covers match the white trim. With the shades up you see the water and not much else."], ["Shade on a wide window", "Shade on the sliding deck door", "White covers matched to the trim", "Warm fabric chosen for the room"]),
   ("Glare off water", [f'Water reflects light up into a room, so glare comes from below as well as above. A shade that stops halfway doesn\'t always fix it. For a living room we\'d often use solar fabric, and for a bedroom blackout. Compare them on our <a href="roller-blackout-solar-shades.html" {A}>shade types page</a>.'], [])],
  faqs=[("Can a sliding door and a window match?", "Yes. We use the same fabric and cover on both and set them to stop at matching heights where the room allows."), ("What if I want the view and a dark bedroom?", "Use two shades per window: a solar one for the day and a blackout one for the night."), WARR]),
 dict(slug="project-two-story-great-room-shades", card="Two-story great room: shades off a scaffold", place="Private house",
  title="Two-Story Great Room Shade Installation | Project", h1="Shade Installation in a Two-Story Great Room",
  desc="Installing motorized shades on a two-story wall of windows from a rolling scaffold. What a high shade job looks like while it's happening.",
  lead="A wall of glass two stories high. This is what the work looks like before the pretty photo.",
  wide=True, img="two-story-great-room-shade-install-scaffolding", photos=[("two-story-great-room-shade-install-scaffolding", "Crew on the scaffold at the upper windows"), ("scaffold-crew-setting-shade-fascia", "Setting the shade cover near the top of the window")],
  sections=[("The job", ["Upper windows this high can't be done off a ladder safely. We bring a rolling scaffold, build it in the room and work across the wall one window at a time.", "Each bracket has to be level with the next one. A small mistake up there shows from the sofa, because the hems won't line up."], ["Rolling scaffold inside the room", "Two installers up, working as a pair", "Covers set level across the whole wall", "Every shade run and checked before the scaffold comes down"]),
   ("Planning a wall like this", [f'Decide on the shades before you furnish the room, because the scaffold needs floor space. If you\'re building, get power to the top of the windows while the walls are open. See finished work on the <a href="project-double-height-living-room-shades.html" {A}>double-height living room</a> page.'], [])],
  faqs=[("Do you bring your own scaffold?", "Yes, it's part of the job when the windows need it. We ask about door widths, stairs and floors ahead of time so it gets in without damage."), ("Can you service high shades later?", "Yes. If a motor or shade needs work, we come back with the right equipment."), WARR]),
]
def link(p): return (p["slug"] + ".html", p["card"].split(":")[0])
for p in P:
    q = dict(slug=p["slug"], title=p["title"], desc=p["desc"], crumb=p["h1"], img=W + p["img"] + ".webp", eyebrow="Project · " + p["place"], h1=p["h1"], lead=p["lead"], sections=p["sections"], fig=(), cards=(p["wide"], p["photos"]), faqs=p["faqs"],
             related=[("projects.html", "All Projects"), ("window-treatments-nyc.html", "Window Treatments")] + [link(x) for x in P])
    ns["build"](q)
# index
ns["cards"] = old_cards
ns["build"](dict(slug="projects", title="Shade &amp; Lighting Projects in New York | Our Work", crumb="Projects", eyebrow="Projects", h1="Projects",
  desc="Real motorized shade jobs in Manhattan, Brooklyn and private houses: recessed pockets, blackout bedrooms, terrace glass and two-story windows.",
  lead="Real jobs, photographed on site by the people who installed them.", img=W + "loft-shades-built-ins.webp", fig=(),
  cards=("Recent work", [(p["slug"] + ".html", W + p["img"] + ".webp", p["h1"], p["card"], p["lead"]) for p in P]),
  sections=[("How we show our work", [f'These are our own photos, not catalog pictures. Some show the room finished and some show the part you never see again, like the pocket in the ceiling. For theaters, audio and commercial jobs, see the <a href="gallery.html" {A}>full gallery</a>.'], ["1,000+ projects since 2007", "One team measures, installs and programs", "Authorized Lutron dealer", "One year on labor and parts"])],
  faqs=[("Can you do something like one of these in my home?", "Send us a photo of your windows and the page you liked. We'll tell you what would work and set up a visit to measure."), ("Do you publish client names or addresses?", "No. We show the work and keep the home private.")],
  related=[("window-treatments-nyc.html", "Window Treatments"), ("lutron-shades.html", "Lutron Shades"), ("motorized-shades-manhattan.html", "Shades in Manhattan"), ("motorized-shades-brooklyn.html", "Shades in Brooklyn"), ("gallery.html", "Gallery"), ("reviews.html", "Reviews")]))
# Service schema makes no sense on a project page
for s in [p["slug"] for p in P] + ["projects"]:
    f = SITE / (s + ".html"); t = f.read_text()
    f.write_text(re.sub(r'\n<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "Service".*?</script>', "", t))
# footer + menu links (same line, so line counts stay)
n = 0
for f in list(SITE.glob("*.html")) + list(SITE.glob("blog/*.html")):
    t = f.read_text(); pre = "../" if f.parent.name == "blog" else ""
    if f'{pre}projects.html" style="color: #a89f92' in t: continue
    t2 = re.sub(r'<a href="(?:\.\./)?gallery\.html" style="(color: #a89f92[^"]*)">Gallery</a>', lambda m: f'<a href="{pre}projects.html" style="{m.group(1)}">Projects</a>' + m.group(0), t)
    if t2 != t: f.write_text(t2); n += 1
print("footer links", n)
def once(page, slug_list, title):
    f = SITE / page; t = f.read_text()
    if "data-pj" in t: return
    c = old_cards(title, [(p["slug"] + ".html", W + p["img"] + ".webp", p["h1"], p["card"], p["lead"]) for p in P if p["slug"] in slug_list]).replace("<section ", "<section data-pj ", 1)
    c = c.replace("\n", " ").replace("auto-fit", "auto-fill")
    i = t.index('<section', t.index('</section>', t.index('data-pf')) ) if 'data-pf' in t else t.index('<section', t.index('</section>', t.index('<h1')))
    f.write_text(t[:i] + c.strip() + t[i:]); print("cards on", page)
S = [p["slug"] for p in P]
once("window-treatments-nyc.html", S[:3], "See real jobs")
once("motorized-shades-manhattan.html", S[:2], "Manhattan jobs")
once("motorized-shades-brooklyn.html", S[2:3], "A Brooklyn job")
once("lutron-shades.html", S[3:6], "See real jobs")
once("gallery.html", S, "Projects, step by step")
