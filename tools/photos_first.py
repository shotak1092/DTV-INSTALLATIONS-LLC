"""Photo grid directly under the hero on every service and area page, text after. Safe to re-run (run after office_av_pages.py)."""
import re, pathlib, html, functools
from PIL import Image
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
P = {  # key: (file, caption)
 "dh-low": ("w/double-height-living-room-solar-shades-lowered", "Solar shades lowered across a double-height living room"),
 "dh-half": ("w/double-height-solar-shades-half-open", "Shades stopped halfway on tall windows"),
 "dh-up": ("w/double-height-living-room-shades-raised", "Double-height living room with the shades fully up"),
 "terrace": ("w/terrace-solar-shades-manhattan", "Solar shades over floor-to-ceiling glass"),
 "kitchen": ("w/kitchen-window-solar-shade", "Solar shade over a kitchen sink window"),
 "bk-black": ("w/brooklyn-bedroom-blackout-shades-lowered", "Bedroom with motorized blackout shades down"),
 "bk-up": ("w/brooklyn-bedroom-shades-raised", "Bedroom shades half raised on tall windows"),
 "wf-low": ("w/waterfront-bedroom-shades-lowered", "Blackout shades lowered on both bedroom windows"),
 "wf-mid": ("w/waterfront-bedroom-shades-mid", "Motorized bedroom shades on a waterfront window"),
 "lr-door": ("w/living-room-terrace-door-shade", "Battery operated shade over a terrace door"),
 "lr-eve": ("w/living-room-shades-lowered-evening", "Battery operated shades lowered over a terrace door and narrow window"),
 "loft": ("w/loft-shades-built-ins", "Motorized shades over a window seat with oak built-ins"),
 "loft-wide": ("w/loft-shades-wide-floor", "Roller shades across a wall of loft windows"),
 "loft-port": ("w/loft-shades-portrait", "Motorized roller shades in a loft"),
 "channel": ("w/shade-side-channel-detail", "Side channel closing the light gap on a blackout shade"),
 "pocket": ("w/recessed-shade-pocket-terrace-slider", "Shade hidden in a ceiling pocket over a terrace slider"),
 "pocket-solar": ("w/ceiling-shade-pocket-solar-fabric", "Ceiling pocket with a solar screen shade"),
 "swatch": ("w/shade-fabric-swatch-openness", "Solar fabric samples with different openness"),
 "roman": ("w/bedroom-tv-lift-roman-shades-wide", "Bedroom with motorized roman shades, drapery and a TV lift"),
 "gable": ("w/gable-window-solar-shades-drapery", "Solar shades and drapery on a gable window"),
 "fascia": ("w/scaffold-crew-setting-shade-fascia", "Our crew setting shade fascia from a scaffold"),
 "bay": ("i/267cec8c032283021412bdf4626d919e", "Motorized roller shades across a bay window"),
 "corner": ("i/a13231c9e96946cbcbc849d556e928a8", "Corner condo with roller shades and track lighting"),
 "keypad": ("k/keypad-living-room-shades", "Lutron keypad running the lights and shades"),
 "dimmers": ("w/lutron-dimmers-keypads-four-gang", "Lutron dimmers and keypads"),
 "hw": ("w/homeworks-dimming-modules-closeup", "Lutron HomeWorks dimming modules"),
 "stair": ("i/0f1a97304b834b6f08ffa1901fcc05c0", "Glass stair over a backlit agate floor"),
 "th-purple": ("w/purple-led-theater-waterfall-demo", "Home theater with an LED-lit screen wall and tower speakers"),
 "th-sconce": ("w/theater-recliners-wall-sconces", "Theater with recliners and wall sconces"),
 "th-two": ("w/two-row-theater-recliners", "Two rows of theater recliners on a riser"),
 "th-black": ("i/22fa075ea4bfe8656fba99cfe2d068db", "Black-box home theater with two rows of recliners"),
 "th-dark": ("i/a4e9c5db2d4d46214357c492ba64283b", "Dedicated theater with a ceiling projector and fixed screen"),
 "th-coffer": ("i/70abc5dcc30cb18791a4d662c7efbe1a", "Theater with riser seating under a coffered ceiling"),
 "th-river": ("i/cade6bab67a62f73e49ab172eb0016de", "Drop-down screen in front of a river view"),
 "th-drop": ("w/drop-down-projection-screen-living-room", "Motorized screen lowered in a living room"),
 "marantz": ("w/marantz-room-in-wall-lcr-finished", "Living room with in-wall speakers and a Marantz system"),
 "listen": ("i/f8e703d43aaa8665bfd7e3a721d77ad5", "Listening room with tower speakers"),
 "dining": ("i/1bf9fe79bb65ff78ea5d20b24c7201a3", "Dining room with a flush TV and ceiling speakers"),
 "rack": ("w/equipment-rack-glass-door", "Equipment rack with a glass door"),
 "rack-net": ("w/wall-rack-network-labeled", "Network rack with labeled cabling"),
 "rack-fan": ("i/f98ffabec0b57c858c218e79d1c6a891", "Ventilated rack with wireless mics, mixer and amplifier"),
 "tv-walnut": ("i/1bef87bec943f650eb345c15171d5573", "TV recessed into a walnut media wall"),
 "tv-mantel": ("w/frame-tv-carved-mantel", "Frame TV over a carved stone mantel"),
 "tv-art": ("i/3fad8bf0ae966c8acc9ed67a63760c63", "Frame TV showing art over a fireplace"),
 "tv-stone": ("i/e43e8b661dcd74e91d1f084581fbcd13", "Media wall over a fluted stone fireplace"),
 "tv-millwork": ("i/bce8d6b0bb639094b8ae3eec23c60455", "TV and soundbar set into white millwork"),
 "tv-large": ("w/living-room-large-tv-soundbar", "Living room with a large TV and soundbar"),
 "tv-flush": ("w/flush-recessed-tv-side-profile", "Flush recessed TV seen from the side"),
 "tv-out": ("i/bffec0c818a0d7a6b317d0ecfa106c27", "Outdoor TV and soundbar on a rooftop wall"),
 "pavilion": ("w/outdoor-pavilion-wide-install", "Outdoor pavilion TV installation"),
 "savant": ("i/6d936aeb3be4980216bb390cc894c660", "Savant remote in its dock"),
 "savant2": ("w/savant-remote-charging-dock", "Savant remote on its charging dock"),
 "urc": ("w/urc-remote-dock-delivery", "URC remote and dock, ready for programming"),
 "led-forest": ("w/immersive-lounge-forest-video-walls", "Lounge with forest video walls"),
 "led-lounge": ("i/dad5de1eb1a06297a98b18342f964c9e", "LED walls around a lounge with a backlit floor"),
 "led-red": ("i/e1378fbae869a0ec8cf0f9e212aff0aa", "LED wall lounge with redwood forest content"),
 "led-main": ("i/7d53d92edca30704a6d0472d6adf2265", "Lounge facing a main LED wall"),
 "led-frame": ("w/video-wall-mount-frame-rear-build", "Video wall frame during the build, from behind"),
 "board": ("w/boardroom-after-displays-projector", "Boardroom with displays and projection"),
 "board2": ("w/boardroom-displays-projection-angle", "Boardroom displays from the side"),
 "conf": ("w/conference-room-commissioning", "Conference room on commissioning day"),
 "conf-ptz": ("i/0237e2bfec22db302171375faa988e5f", "Conference room with a display, camera and soundbar"),
 "conf-drop": ("i/4943fe9eb5f5773b7e7182b6985082c7", "Conference room with a drop-down screen"),
 "conf-frame": ("w/frame-tv-white-brick-conference", "Frame TV on white brick in a conference room"),
 "ceiling": ("w/office-ceiling-cabling-crew", "Our crew running cable above an office ceiling"),
 "menu": ("i/bfc474e3cfe6b7d79e6944fdd684d83c", "Digital menu boards above a café counter"),
 "price": ("i/9929089fd0c14096cbfc3a3adf8ce02c", "Three displays showing daily pricing"),
 "disp": ("w/dispensary-portrait-display-wall", "Portrait displays in a dispensary"),
 "slat": ("i/22e93b9f9e3782554a5929cfa899766c", "Digital signage display on a slat wall"),
 "sign-crew": ("w/installers-mounting-signage-displays", "Our installers mounting signage displays"),
 "lounge": ("i/fe974d77c3c3594e911fb680b3f065bc", "Lounge with recessed TVs and cove lighting"),
 "sports": ("i/e9474968588034180504c9d44c3300ec", "Room with a projector and two large displays"),
 "pilates": ("i/28c1e256eca95e2660d8621dda523b83", "Pilates studio with a display at every reformer"),
 "pilates2": ("w/pilates-studio-displays-backlit-mirrors", "Studio displays between backlit mirrors"),
 "pilates3": ("w/pilates-studio-display-install", "Installing the studio displays"),
 "hotel-bed": ("i/9c77d6736777290ba53054dfcd3124c2", "High-rise bedroom with a wall-mounted TV"),
 "cam": ("i/e3b233d82e869e5b72c4d1c325d895d5", "Dome and bullet cameras on a brick corner"),
 "cam2": ("w/dome-bullet-cameras-conduit-corner", "Cameras with weatherproof junction boxes"),
 "cam3": ("w/bullet-camera-emt-conduit-brick", "Bullet camera wired in metal conduit"),
 "cam4": ("w/dome-camera-brick-facade", "Dome camera on a brick facade"),
 "intercom": ("w/video-intercom-entry-panel", "Video intercom with door unlock"),
 "media-can": ("w/structured-media-can-dressed-patch-cords", "Low-voltage panel with dressed cabling"),
 "gallery-av": ("w/gallery-room-av-install", "Installing AV in a gallery room"),
 "gallery-pj": ("w/gallery-room-projector-commissioning", "Commissioning a projector"),
 "family": ("i/1d28bb458fb4c0a9768367826b3ce36a", "Family room with a large TV and cellular shades"),
}
HOUSE = "dh-low roman th-coffer keypad tv-stone family".split()
MAP = {
 "window-treatments-nyc": "dh-low roman bk-black terrace pocket fascia",
 "battery-operated-window-treatments-nyc": "lr-door lr-eve wf-low wf-mid keypad swatch",
 "lutron-shades": "loft keypad dh-low bk-black roman pocket",
 "lutron-dealer-nyc": "keypad dimmers hw dh-low roman loft",
 "roller-blackout-solar-shades": "terrace wf-low swatch dh-low bk-black pocket-solar",
 "motorized-shades-nyc": "terrace wf-low roman keypad pocket kitchen",
 "motorized-shades-manhattan": "terrace loft roman pocket corner keypad",
 "motorized-shades-brooklyn": "bk-black bk-up loft-wide bay fascia keypad",
 "motorized-shades-cost": "dh-half bk-black kitchen swatch pocket loft",
 "shading-lighting": "keypad dh-low dimmers roman stair hw",
 "smart-home": "keypad savant dh-low rack-net th-drop tv-stone",
 "smart-home-manhattan": "keypad terrace roman th-river savant rack-net",
 "home-audio": "listen marantz dining rack tv-large tv-out",
 "home-theater": "th-coffer th-purple th-black th-sconce th-river th-two",
 "home-theater-manhattan": "th-river th-drop th-dark marantz th-sconce rack",
 "tv-mounting": "tv-walnut tv-mantel tv-stone tv-millwork tv-large tv-out",
 "remote-control": "savant urc keypad th-dark tv-large listen",
 "led-walls": "led-forest led-lounge led-red led-main led-frame stair",
 "mirror-displays": "tv-art slat disp pilates2 tv-millwork tv-walnut",
 "streaming": "gallery-av rack-fan conf-ptz gallery-pj led-forest board",
 "cctv": "cam cam3 rack-net media-can disp ceiling",
 "access-control": "intercom media-can rack-net cam cam3 rack",
 "intercom": "intercom media-can cam rack-net keypad corner",
 "conference-room": "board conf conf-ptz board2 conf-frame conf-drop",
 "video-conferencing": "conf-ptz conf board conf-frame board2 conf-drop",
 "zoom-rooms-nyc": "conf board conf-ptz board2 conf-frame ceiling",
 "neat-board-installation-nyc": "conf conf-frame board conf-ptz board2 ceiling",
 "microsoft-teams-rooms-nyc": "board conf-ptz conf board2 conf-drop ceiling",
 "office-sound-system-nyc": "ceiling rack board lounge rack-net conf",
 "digital-signage": "menu price disp slat sign-crew pilates",
 "restaurants": "lounge menu tv-out rack-fan price led-lounge",
 "sports-bars": "sports lounge led-main rack-fan menu tv-out",
 "gyms": "pilates pilates2 pilates3 rack-net ceiling price",
 "hotels": "hotel-bed roman lounge led-forest keypad tv-millwork",
 "churches": "conf-drop rack-fan board sign-crew gallery-pj rack",
 "new-york-ny": "terrace roman th-river keypad tv-mantel conf",
 "brooklyn-ny": "bk-black bk-up loft tv-stone keypad th-sconce",
 "oceanside-ny": "dh-low th-purple keypad tv-out bay cam",
 "yonkers-ny": "dh-low th-coffer keypad tv-stone gable cam",
 "paramus-nj": "dh-low th-black keypad tv-walnut bay menu",
 "bergen-county-nj": "dh-low th-coffer keypad tv-stone bay pavilion",
 "westchester-ny": "gable dh-low th-coffer keypad fascia pavilion",
 "connecticut": "dh-low gable th-two keypad pavilion tv-stone",
 "jersey-city-hoboken-nj": "wf-low corner th-river keypad tv-millwork loft-port",
}
CAP = {"roller-blackout-solar-shades": {
 "terrace": "Solar screen: cuts glare and heat, keeps the view", "wf-low": "Blackout: both bedroom windows closed for sleep",
 "bk-black": "Blackout: motorized, on tall bedroom windows", "dh-low": "Solar screen: lowered across a double-height room",
 "pocket-solar": "Solar screen: hidden in a ceiling pocket", "swatch": "Fabric samples: tighter weave, less light"}}
CSS = ("<style>.pf{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.pf figure{margin:0;position:relative;overflow:hidden;background:#12100e;aspect-ratio:4/3}.pf img{width:100%;height:100%;object-fit:cover}"
       ".pf figcaption{position:absolute;left:0;right:0;bottom:0;padding:30px 16px 12px;background:linear-gradient(0deg,rgba(13,11,10,.92),rgba(13,11,10,0));font-size:14px;line-height:1.4;color:#ece6dc}"
       "@media(max-width:760px){.pf{grid-template-columns:1fr 1fr;gap:8px}.pf figcaption{font-size:12px;padding:24px 10px 8px}}</style>")
def path(k):
    d, n = P[k][0].split("/", 1)
    return {"w": f"assets/work/dtv-installations-{n}.webp", "i": f"assets/img/{n}.jpg", "k": f"assets/work/{n}.webp"}[d]
@functools.lru_cache(None)
def look(src):  # tiny fingerprint, so the same shot saved under two names is shown once
    im = Image.open(SITE / src).convert("L").resize((12, 12)); px = list(im.tobytes()); m = sum(px) / 144
    return tuple(x > m for x in px)
def same(a, b): return a == b or sum(x != y for x, y in zip(look(a), look(b))) < 9
def thumb(src):  # 900px copy so the grid loads fast on phones
    out = SITE / "assets/grid" / (pathlib.Path(src).stem + ".webp")
    if not out.exists():
        out.parent.mkdir(exist_ok=True); im = Image.open(SITE / src).convert("RGB"); im.thumbnail((900, 1200)); im.save(out, quality=78)
    return f"assets/grid/{out.name}"
def fig(src, cap): return f'<figure><img src="{thumb(src)}" alt="{cap}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
for k in P: assert (SITE / path(k)).exists(), k
import sys
for slug, keys in ((k, v) for k, v in MAP.items() if not sys.argv[1:] or k in sys.argv[1:]):
    f = SITE / f"{slug}.html"; s = f.read_text()
    a = s.index("</header>"); b = s.index("<footer") if "<footer" in s else len(s)
    parts = re.split(r"(?=<section)", s[a:b])
    items = [(path(k), html.escape(P[k][1])) for k in keys.split()]
    items = [(a, CAP.get(slug, {}).get(k, c)) for k, (a, c) in zip(keys.split(), items)]
    for i, x in enumerate(items):
        assert not any(same(x[0], y[0]) for y in items[:i]), (slug, x)
    seen = {x[0] for x in items}; keep = []; hero = None
    for n, p in enumerate(parts):
        imgs = re.findall(r'<img src="(assets/[^"]+)" alt="([^"]*)"', p)
        is_photo = "data-pf" not in p and "Brands we install" not in p and imgs and n > 1 and (("data-pf" in p) or not re.search(r"<h[12]", p) or 'id="work-h"' in p) and "<a " not in p.split("<figure")[0]
        if is_photo and "youtube" not in p and "<iframe" not in p:
            for src, alt in imgs:
                if "side-channel" not in src and not any(same(src, x) for x in seen) and len(items) < 9 and slug == "home-theater": items.append((src, alt)); seen.add(src)
            tail = p[p.rindex("</section>") + 10:]; keep.append(tail if tail.strip() else "\n")
        elif "data-pf" in p: keep.append(p[p.rindex("</section>") + 10:].strip())
        else: keep.append(p)
    n = len(items) // 3 * 3 if len(items) >= 6 else len(items)
    grid = (f'<section data-pf aria-label="Project photos" style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)">{CSS}<div style="max-width: 1320px; margin: 0 auto; padding: 40px 32px 56px"><div class="pf">'
            + "".join(fig(*x) for x in items[:n]) + "</div></div></section>\n  ")
    at = 3 if slug == "window-treatments-nyc" else 2
    keep.insert(at, grid)
    f.write_text(s[:a] + "".join(keep) + s[b:]); print(slug, n, end="; ")
print()
