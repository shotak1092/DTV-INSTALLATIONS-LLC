"""Build office AV landing pages (Zoom Rooms, Neat Board, Teams/Logitech, office sound) from the lutron-dealer-nyc.html template."""
import json, html, re, pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
BASE = "https://nycshadesandlights.com/"
tpl = (SITE / "lutron-dealer-nyc.html").read_text().split("\n")

H2 = "margin: 0; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(30px, 3.4vw, 46px); line-height: 1.1; color: #f6f1e8"
P = "margin: 0; font-size: 17px; color: #c9c1b4; max-width: 560px"
A = 'style="color: #D4AF55; text-decoration: underline"'
LI = "display: flex; gap: 16px; padding: 14px 0; border-top: 1px solid rgba(236,230,220,0.12); font-size: 15px; color: #d4ccbf"
CHIP = "display: inline-flex; align-items: center; min-height: 44px; padding: 0 18px; border: 1px solid rgba(236,230,220,0.22); color: #ece6dc; font-size: 13px; letter-spacing: 0.06em"
BTN1 = "display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; background: #D4AF55; color: #15110d; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase"
BTN2 = "display: inline-flex; align-items: center; min-height: 52px; padding: 0 30px; border: 1px solid rgba(236,230,220,0.5); color: #ece6dc; font-size: 13px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase"

e = html.escape


def hero(img, eyebrow, h1, lead):
    return f'''  <section style="position: relative; overflow: hidden; min-height: 640px; display: flex; align-items: flex-end; background: #0d0b0a">
    <img src="assets/work/{img}" alt="" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
    <div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(90deg, rgba(13,11,10,0.8) 0%, rgba(13,11,10,0.5) 55%, rgba(13,11,10,0.15) 100%), linear-gradient(0deg, rgba(13,11,10,0.85) 0%, rgba(13,11,10,0) 45%)"></div>
    <div style="position: relative; width: 100%; max-width: 1320px; margin: 0 auto; padding: 140px 32px 80px; box-sizing: border-box; display: flex; flex-direction: column; gap: 22px; text-shadow: 0 2px 18px rgba(0,0,0,0.8)">
      <div style="display: flex; align-items: center; gap: 14px; font-size: 12px; font-weight: 700; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55"><span aria-hidden="true" style="width: 36px; height: 2px; background: #D4AF55"></span>{e(eyebrow)}</div>
      <h1 style="margin: 0; max-width: 900px; font-family: 'Bodoni Moda', serif; font-weight: 400; font-size: clamp(40px, 5vw, 72px); line-height: 1.04; color: #f6f1e8">{e(h1)}</h1>
      <p style="margin: 0; max-width: 680px; font-size: 18px; color: #d4ccbf">{e(lead)}</p>
      <div style="display: flex; flex-wrap: wrap; gap: 14px; padding-top: 6px">
        <a href="contact.html" style="{BTN1}">Request a Quote</a>
        <a href="tel:2125401199" style="{BTN2}">Call (212) 540-1199</a>
      </div>
    </div>
  </section>'''


def section(n, title, paras, items, dark):
    bg = "#0d0b0a" if dark else "#12100e"
    ps = "".join(f'<p style="{P}">{p}</p>' for p in paras)
    lis = "".join(f'<li style="{LI}"><span aria-hidden="true" style="font-family: \'Bodoni Moda\', serif; color: #D4AF55; min-width: 26px">{i+1:02d}</span><span>{e(t)}</span></li>' for i, t in enumerate(items))
    ol = f'<ol style="list-style: none; margin: 0; padding: 0; flex: 1 1 420px; border-bottom: 1px solid rgba(236,230,220,0.12)">{lis}</ol>' if items else ""
    return f'''  <section style="background: {bg}; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1320px; margin: 0 auto; padding: 88px 32px; display: flex; flex-wrap: wrap; gap: 40px 72px; align-items: flex-start">
      <div style="flex: 1 1 420px; display: flex; flex-direction: column; gap: 18px">
        <div style="font-size: 12px; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55">{n:02d}</div>
        <h2 style="{H2}">{e(title)}</h2>
        {ps}
      </div>
      {ol}
    </div>
  </section>'''


def figure(img, cap):
    return f'  <section style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)"><div style="max-width: 1320px; margin: 0 auto; padding: 64px 32px"><figure style="margin: 0"><img src="assets/work/{img}" alt="{e(cap)}" loading="lazy" style="width: 100%; max-height: 640px; object-fit: cover"><figcaption style="margin-top: 12px; font-size: 14px; color: #a89f92">{e(cap)}</figcaption></figure></div></section>'


def faq_html(faqs):
    d = "".join(f'<details style="border-top: 1px solid rgba(236,230,220,0.14); padding: 22px 0"><summary style="cursor: pointer; font-family: \'Bodoni Moda\', serif; font-size: 22px; color: #f6f1e8">{e(q)}</summary><p style="margin: 14px 0 0; max-width: 820px; font-size: 16px; color: #c9c1b4">{e(a)}</p></details>' for q, a in faqs)
    return f'''  <section style="background: #12100e; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1000px; margin: 0 auto; padding: 96px 32px">
      <div style="display: flex; flex-direction: column; gap: 14px; margin-bottom: 36px"><div style="font-size: 12px; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55">Questions</div>
        <h2 style="{H2}">Frequently asked.</h2></div>
      <div style="border-bottom: 1px solid rgba(236,230,220,0.14)">{d}</div>
    </div>
  </section>'''


def cards(title, items):
    c = "".join(f'''<a href="{h}" style="display: flex; flex-direction: column; background: #12100e; border: 1px solid rgba(236,230,220,0.1); color: #ece6dc"><img src="assets/work/{img}" alt="{e(alt)}" loading="lazy" style="width: 100%; height: 210px; object-fit: cover"><span style="padding: 20px 20px 24px; display: flex; flex-direction: column; gap: 8px"><span style="font-family: 'Bodoni Moda', serif; font-size: 23px; color: #f6f1e8">{e(t)}</span><span style="font-size: 14px; color: #a89f92">{e(d)}</span></span></a>''' for h, img, alt, t, d in items)
    return f'''  <section style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1320px; margin: 0 auto; padding: 72px 32px; display: flex; flex-direction: column; gap: 30px">
      <h2 style="{H2}">{e(title)}</h2>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">{c}</div>
    </div>
  </section>'''


def related(links):
    c = "".join(f'<a href="{h}" style="{CHIP}">{e(t)}</a>' for h, t in links)
    return f'''  <section style="background: #0d0b0a; border-top: 1px solid rgba(236,230,220,0.06)">
    <div style="max-width: 1320px; margin: 0 auto; padding: 64px 32px; display: flex; flex-direction: column; gap: 22px">
      <div style="font-size: 12px; font-weight: 600; letter-spacing: 0.3em; text-transform: uppercase; color: #D4AF55">Related</div>
      <div style="display: flex; flex-wrap: wrap; gap: 10px">{c}</div>
    </div>
  </section>'''


COMMON_FAQ_BUILDING = ("Do you work in Manhattan office buildings?", "Yes. We send the building a certificate of insurance for our $2M liability policy, follow the landlord's work rules and book the freight elevator. Manhattan travel, union buildings and after-hours work carry no extra charge.")
COMMON_FAQ_WARRANTY = ("What warranty do you give?", "One year on labor and parts, written into the contract. After that we stay on for service, moves and changes.")

RELATED_ALL = [("conference-room.html", "Conference Room AV"), ("video-conferencing.html", "Neat & Logitech Video Conferencing"),
               ("zoom-rooms-nyc.html", "Zoom Rooms"), ("neat-board-installation-nyc.html", "Neat Board Installation"),
               ("microsoft-teams-rooms-nyc.html", "Teams Rooms & Logitech"), ("office-sound-system-nyc.html", "Office Sound Systems"),
               ("commercial.html", "Commercial AV"), ("digital-signage.html", "Digital Signage")]

PAGES = [
 dict(slug="zoom-rooms-nyc", title="Zoom Room Setup &amp; Installation NYC | NYC Shades &amp; Lights",
      desc="Zoom Room setup and installation in NYC: certified hardware, displays, cameras, mics and controller, mounted, wired and signed in to your Zoom account.",
      crumb="Zoom Rooms NYC", img="dtv-installations-conference-room-commissioning.webp",
      eyebrow="Zoom Rooms", h1="Zoom Room Setup and Installation in NYC",
      lead="We pick the hardware, mount the display and camera, run the cabling and sign the room in to your Zoom account, so the meeting starts with one tap. About 19 years of AV work in New York.",
      sections=[
        ("What a Zoom Room needs", ["A Zoom Room is a meeting room that runs Zoom on its own hardware: a display, a camera, microphones, speakers, a compute unit and a touch controller on the table. People walk in, tap Join and the meeting is on the screen.", "Most rooms we build use an all-in-one video bar or board, which keeps the hardware small and the setup simple. Bigger rooms get separate ceiling mics and speakers so the whole table is heard."],
         ["Zoom-certified video bar or board sized to the room", "Display or dual displays, wall-mounted and level", "Touch controller on the table or by the door", "Ceiling or table microphones for larger rooms", "Room scheduling panel outside the door (optional)"]),
        ("How we set it up", ["We start with a walkthrough of the room: size, seating, windows, where the network and power are. Then you get a written quote with every device listed.", "On install day we mount, wire and hide the cabling, connect the room to your network, sign it in to your Zoom account and test a live call from every seat."],
         ["Site visit and room measurements", "Written quote with each device and line item", "Mounting, cabling and cable management", "Network hookup and Zoom account sign-in", "Live test call and a walkthrough for your team"]),
        ("Hardware we install", [f'We install the major Zoom-certified brands, including Neat, Logitech and Poly. For Neat specifically, see our <a href="neat-board-installation-nyc.html" {A}>Neat Board installation page</a>. If your company runs Microsoft Teams instead, our <a href="microsoft-teams-rooms-nyc.html" {A}>Teams Rooms page</a> covers that setup.', "We recommend hardware based on the room, not on a brand quota."], []),
      ],
      fig=("dtv-installations-boardroom-after-displays-projector.webp", "Boardroom with wall displays and projection after installation"),
      faqs=[("How long does a Zoom Room install take?", "A standard huddle or conference room is usually done in one visit once the hardware is on site. Larger boardrooms with ceiling mics can take longer; we give you the timeline in the quote."),
            ("Do I need a Zoom Rooms license?", "Yes. Each Zoom Room needs a Zoom Rooms license on your company's Zoom account. We can set the room up on the account you already have."),
            ("Can the same room work with Teams or Google Meet?", "Many current video bars and boards can join other platforms' meetings as a guest. If your company uses more than one platform, tell us and we'll pick hardware that handles it."),
            ("Can you set up several rooms on different floors?", "Yes. We build each room to the same standard so people get the same experience everywhere, and we can schedule work after hours."),
            COMMON_FAQ_BUILDING, COMMON_FAQ_WARRANTY]),
 dict(slug="neat-board-installation-nyc", title="Neat Board Installation NYC | Wall Mount &amp; Setup",
      desc="Neat Board, Board 50, Board Pro and Neat Bar installation in NYC: wall mounting, cabling, network setup and Zoom or Teams sign-in, done in one visit.",
      crumb="Neat Board Installation NYC", img="dtv-installations-frame-tv-white-brick-conference.webp",
      eyebrow="Neat Board Installation", h1="Neat Board Installation and Wall Mounting in NYC",
      lead="Neat Board 50, Neat Board Pro and Neat Bar mounted, wired and signed in to Zoom or Microsoft Teams. One local team, one visit, cables out of sight.",
      sections=[
        ("Neat devices we install", ["Neat makes all-in-one video devices for Zoom Rooms and Microsoft Teams Rooms. The Board models are touch screens with the camera, mics and speakers built in; the Bar sits under a display you already have.", "Each one is heavy and needs to land at the right height for the camera, so the mount and the wall behind it matter."],
         ["Neat Board 50: all-in-one for huddle and small rooms", "Neat Board Pro: larger touch board for bigger rooms", "Neat Bar and Bar Pro: video bars under a separate display", "Neat Pad: table controller and room scheduling panel", "Floor stands for rooms where the wall can't take a mount"]),
        ("Wall mounting done right", ["Office walls in NYC are often metal stud and drywall, sometimes glass or old plaster. We find the studs or add blocking, use the mount Neat specifies and set the camera height so faces sit in the middle of the frame.", "Power and network run inside the wall or in a clean raceway, never a cord hanging to the floor."],
         ["Wall check: stud, blocking, plaster or glass", "Mount height set for the camera and the table", "In-wall power and network where the building allows", "Clean raceway where it doesn't", "Final level, cable dress and cleanup"]),
        ("Setup and sign-in", [f'After it is on the wall we connect the Neat to your network, update it and sign it in to your Zoom or Microsoft Teams account, then run a test call from the table. For a full room with extra mics or a second screen, see <a href="zoom-rooms-nyc.html" {A}>Zoom Rooms</a> and <a href="microsoft-teams-rooms-nyc.html" {A}>Teams Rooms</a>.'], []),
      ],
      fig=("dtv-installations-conference-room-commissioning.webp", "Conference room being commissioned after installation"),
      faqs=[("Can you mount a Neat Board I already bought?", "Yes. We install hardware you've bought yourself as well as hardware we supply."),
            ("What height should a Neat Board be mounted at?", "It depends on the room and the table. We set it so the camera frames people at the table naturally and the touch screen stays easy to reach, following Neat's guidance."),
            ("Does it work with Zoom and Microsoft Teams?", "Neat devices run either Zoom Rooms or Microsoft Teams Rooms. We set it up on whichever your company uses."),
            ("Can it go on a glass wall?", "Usually not directly. For glass walls we use a floor stand or a mount on a solid wall section instead."),
            COMMON_FAQ_BUILDING, COMMON_FAQ_WARRANTY]),
 dict(slug="microsoft-teams-rooms-nyc", title="Microsoft Teams Room Setup NYC | Logitech Rooms",
      desc="Microsoft Teams Rooms setup in NYC: Logitech Rally Bar, Tap and Sight, Neat and Poly hardware, displays and ceiling mics, installed and signed in.",
      crumb="Microsoft Teams Rooms NYC", img="dtv-installations-boardroom-displays-projection-angle.webp",
      eyebrow="Teams Rooms & Logitech", h1="Microsoft Teams Room Setup in NYC",
      lead="Logitech, Neat and Poly Teams Rooms hardware installed, wired and signed in to your Microsoft 365 tenant. One tap on the table and the meeting starts.",
      sections=[
        ("What goes in a Teams Room", ["A Microsoft Teams Room runs Teams on dedicated hardware: a video bar or camera, a compute unit, a touch controller on the table and one or two displays. Larger rooms add ceiling or table mics.", "Logitech is the most common Teams Rooms hardware we see in NYC offices, with Rally Bar and Rally Bar Mini for the video, Tap for the controller and Sight for a second camera at the table."],
         ["Logitech Rally Bar or Rally Bar Mini video bar", "Logitech Tap controller on the table", "Logitech Sight table camera for larger rooms", "Single or dual displays, wall-mounted", "Ceiling or table mics for boardrooms"]),
        ("How we set it up", ["You get a written quote after we walk the room. On install day we mount, wire and hide every cable, connect the room to your network and sign the room account in to Teams with your IT team.", "Then we test from every seat: picture, sound and content sharing from a laptop."],
         ["Site visit and room measurements", "Hardware list and written quote", "Mounting, cabling and cable management", "Network hookup and Teams room account sign-in", "Test call from every seat and a short handover"]),
        ("Working with your IT team", [f'Teams Rooms need a room account and license in your Microsoft 365 tenant. Your IT team creates the account, and we take care of the hardware, network ports and sign-in on site. If your company is on Zoom instead, see <a href="zoom-rooms-nyc.html" {A}>Zoom Rooms</a>; for Neat devices, see <a href="neat-board-installation-nyc.html" {A}>Neat Board installation</a>.'], []),
      ],
      fig=("dtv-installations-boardroom-after-displays-projector.webp", "Boardroom with displays and projection after installation"),
      faqs=[("Do I need a Teams Rooms license?", "Yes. Each room needs a Microsoft Teams Rooms license and a room account in your Microsoft 365 tenant. Your IT team usually sets that up; we handle everything in the room."),
            ("Which Logitech kit is right for my room?", "Small and huddle rooms usually get a Rally Bar Mini, mid-size rooms a Rally Bar, and long tables add a Sight camera and extra mics. We pick it after seeing the room."),
            ("Can you convert an old conference room?", "Yes. We remove the old equipment, patch what's needed and install the new Teams Room hardware, often reusing the existing display if it's in good shape."),
            ("Can you do the work after hours?", "Yes, at no extra charge. Many offices book us in the evening or on a weekend so meetings aren't interrupted."),
            COMMON_FAQ_BUILDING, COMMON_FAQ_WARRANTY]),
 dict(slug="office-sound-system-nyc", title="Office Sound System Installation NYC | Speakers &amp; Music",
      desc="Office sound system installation in NYC: ceiling speakers, background music zones, paging and conference audio for offices, showrooms and studios.",
      crumb="Office Sound Systems NYC", img="dtv-installations-office-ceiling-cabling-crew.webp",
      eyebrow="Office Audio", h1="Office Sound System Installation in NYC",
      lead="Ceiling speakers, background music by zone, paging and meeting-room audio for offices, showrooms and studios. Wired clean, run from a phone or a wall control.",
      sections=[
        ("What we install", ["Most offices want the same few things: music in the open areas and reception at a level people can still talk over, quiet in the meeting rooms, and a way to make an announcement.", "We build that with ceiling speakers split into zones, an amplifier or streaming amp in the rack and a simple control your staff can use."],
         ["Ceiling and pendant speakers for open offices", "Background music zones: reception, kitchen, open floor", "Volume control by zone from an app or wall keypad", "Paging and announcements", "Meeting-room audio tied in with video conferencing"]),
        ("How a job runs", ["We walk the space, count the zones and note the ceiling type. You get a written quote with every speaker and amplifier listed.", "We run the speaker cable, cut in the speakers, build the rack and tune each zone so the sound is even, not loud near one speaker and quiet everywhere else."],
         ["Walkthrough and zone plan", "Written quote with each speaker and amp", "Cabling above drop ceilings or in walls", "Rack build with amplifier and streamer", "Tuning each zone and showing your staff the controls"]),
        ("Music for the space", [f'For music we set up a streaming source your team controls, and we can point you to commercial music services licensed for business use. For conference audio, see <a href="conference-room.html" {A}>Conference Room AV</a>; for screens in the lobby, see <a href="digital-signage.html" {A}>Digital Signage</a>.'], []),
      ],
      fig=("dtv-installations-equipment-rack-glass-door.webp", "Equipment rack with glass door after installation"),
      faqs=[("Can different areas play different music?", "Yes. We split the office into zones, and each zone can play its own source at its own volume."),
            ("Do drop ceilings make it easier?", "Usually, yes. Drop ceilings let us run cable and fit ceiling speakers without opening walls. Hard ceilings take more work, and we'll tell you up front."),
            ("Can staff control the music from their phones?", "Yes. Most systems we install run from an app, and we can add a simple wall control for the front desk."),
            ("Can you add paging?", "Yes. Paging can play through the same speakers, overriding the music for announcements."),
            COMMON_FAQ_BUILDING, COMMON_FAQ_WARRANTY]),
]

RELATED_SHADES = [("window-treatments-nyc.html", "Window Treatments NYC"), ("battery-operated-window-treatments-nyc.html", "Battery Operated Window Treatments"),
                  ("lutron-shades.html", "Lutron Shades"), ("roller-blackout-solar-shades.html", "Roller, Blackout & Solar"),
                  ("motorized-shades-cost.html", "What Shades Cost"), ("motorized-shades-manhattan.html", "Motorized Shades Manhattan"),
                  ("motorized-shades-brooklyn.html", "Motorized Shades Brooklyn"), ("shading-lighting.html", "Shades & Lighting Control")]

PAGES += [
 dict(slug="window-treatments-nyc", related=RELATED_SHADES,
      cards=("Every kind of shade we install.", [
        ("battery-operated-window-treatments-nyc.html", "dtv-installations-living-room-terrace-door-shade.webp", "Motorized shade over a terrace door", "Battery Operated", "No wires, no opened walls. For finished apartments."),
        ("lutron-shades.html", "dtv-installations-loft-shades-built-ins.webp", "Loft with Lutron shades and built-ins", "Lutron Shades", "Serena, Triathlon, Sivoia QS and Palladiom."),
        ("roller-blackout-solar-shades.html", "dtv-installations-waterfront-bedroom-shades-lowered.webp", "Bedroom with blackout shades lowered", "Roller, Blackout & Solar", "Dark bedrooms, less glare, or both on one window."),
        ("motorized-shades-cost.html", "dtv-installations-shade-fabric-swatch-openness.webp", "Shade fabric sample held against a window", "What Shades Cost", "What moves the price, window by window."),
      ]), title="Window Treatments NYC | Motorized Shades &amp; Drapery",
      desc="Custom window treatments in NYC: motorized shades, blackout, solar and roman shades, and drapery. Measured, installed and programmed. Call (212) 540-1199.",
      crumb="Window Treatments NYC", img="dtv-installations-double-height-living-room-solar-shades-lowered.webp",
      eyebrow="Window Treatments", h1="Motorized Window Treatments in NYC",
      lead="Custom shades and drapery for New York homes and offices, measured, installed and programmed by one team. Battery operated or hardwired, run from a keypad, a remote or your phone.",
      sections=[
        ("Window treatments we install", ["Most New York windows need one of three things: privacy, darkness or less glare. We start with what bothers you about the room, then match the fabric and the shade to it.", f'For fabric and openness details, see <a href="roller-blackout-solar-shades.html" {A}>roller, blackout and solar shades</a>.'],
         ["Roller shades: clean and simple, the most common choice", "Blackout shades for bedrooms, with side channels to stop light at the edges", "Solar shades that cut glare and keep the view", "Dual shades: blackout and sheer on the same window", "Roman shades and motorized drapery for a softer look"]),
        ("Motorized window treatments", ["A motorized window treatment opens and closes on its own: by keypad, remote, phone, voice or a schedule. It makes the most sense on tall windows, wide glass, windows behind furniture and rooms with a lot of shades.", f'We are an authorized Lutron dealer, so shades and lights can run from the same keypad. See <a href="lutron-shades.html" {A}>Lutron shades</a>.'],
         ["One button for a single shade, a room or the whole apartment", "Schedules: down when the sun hits, back up at sunset", "Shades and lights on the same keypad", "Phone control when you're away", "Every shade lined up at the same height"]),
        ("Battery operated or hardwired", [f'<a href="battery-operated-window-treatments-nyc.html" {A}>Battery operated window treatments</a> go into a finished apartment with no wall opening. Hardwired shades need a wire at each window, so they fit best in a renovation, when the walls or ceiling are already open.', "If you're renovating, call us before the ceiling closes. That's the time to build a pocket, so the shade disappears when it's up."],
         ["Battery: finished homes, rentals, co-ops, a few windows", "Hardwired: renovations, new construction, many or very large windows", "Recessed ceiling pockets, planned with your contractor", "A mix of both when some windows are easy to wire and some aren't"]),
        ("Commercial window treatments", ["Offices, conference rooms, showrooms, restaurants and hotels need shades that match across the whole floor and run without anyone thinking about it. Solar shades cut glare on screens, and blackout or room-darkening shades let a conference room show a presentation in daylight.", f'We can tie conference room shades to the room controls, so they drop when the meeting starts. See <a href="conference-room.html" {A}>conference room AV</a>.'],
         ["Solar shades for open offices and glass walls", "Conference room shades on the same control as the screen", "Matching fabric and height across a full floor", "Grouped by side of the building and set on a schedule", "COI, freight elevator and after-hours work, no surcharge"], "commercial"),
        ("From measuring to the last shade", [f'Window treatments are custom made, so the measuring matters most. We measure every window ourselves, bring fabric samples to your light, and give you a written price. For what moves the price, see <a href="motorized-shades-cost.html" {A}>what motorized shades cost</a>.'],
         ["Visit, measurements and fabric samples", "Written quote, window by window", "Shades ordered to your exact sizes", "Installation, leveling and programming", "We show you the keypad, the app and the schedule"]),
      ],
      fig=("dtv-installations-bedroom-tv-lift-roman-shades-wide.webp", "Bedroom with motorized roman shades, drapery and a TV lift cabinet"),
      faqs=[("What are motorized window treatments?", "They are shades, blinds or drapery with a small motor inside, so they open and close by button, phone, voice or schedule instead of a cord or by hand."),
            ("Are blinds and shades the same thing?", "People use both words. Blinds have slats that tilt. Shades are one piece of fabric that rolls or folds. Most of what we install is motorized shades, because they look cleaner and seal better against light."),
            ("Can you motorize the window treatments I already have?", "Sometimes. It depends on the shade, its size and its tube. Often a new motorized shade is the better value. Send us a photo and we'll tell you."),
            ("How much do window treatments cost in NYC?", "It depends on window size, fabric, power and controls. Our cost guide shows published price ranges, and you get a written price for each window after we measure."),
            ("Do you work with designers and architects?", "Yes. We work from their fabric and finish selections, coordinate the ceiling pockets and wiring with the contractor, and install at the end."),
            COMMON_FAQ_BUILDING, COMMON_FAQ_WARRANTY]),
 dict(slug="battery-operated-window-treatments-nyc", related=RELATED_SHADES, title="Battery Operated Window Treatments NYC | Shades",
      desc="Battery operated window treatments in NYC: motorized shades with no wiring and no opened walls. Ideal for apartments, co-ops and rentals. (212) 540-1199.",
      crumb="Battery Operated Window Treatments", img="dtv-installations-living-room-terrace-door-shade.webp",
      eyebrow="Battery Operated", h1="Battery Operated Window Treatments in NYC",
      lead="Motorized shades with no wires and no opened walls. They run from a remote, a keypad or your phone, and they fit finished apartments, co-ops and rentals.",
      sections=[
        ("Why battery operated", ["In a finished apartment, the hard part of motorized shades is getting power to the window. Battery shades skip that. The batteries sit inside the shade, so nothing gets cut open and there is no plaster to patch.", "They do the same things a wired shade does: remote, keypad, phone and schedules."],
         ["No electrician and no wire to the window", "No opened walls, no patching, no painting", "Works in co-ops, condos and rentals", "Add one window now and more later", "Same remotes, keypads and app as wired shades"]),
        ("Lutron battery shades", [f'We are an authorized Lutron dealer and install its battery shades, including Serena and Triathlon. Triathlon works with RadioRA 3, so shades and lights can share one keypad. Compare the lines on our <a href="lutron-shades.html" {A}>Lutron shades page</a>.', "Lutron rates Serena battery shades at roughly three to five years per set, depending on how often they move. When they run low, you change them yourself or we come do it."],
         ["Roller shades in light filtering, solar and blackout fabrics", "Remote for one shade or a group", "Wall keypads that need no new wiring", "Phone app with schedules", "Battery changes and service after the install"]),
        ("When wired is the better choice", [f'If your walls or ceiling are already open, run the wire. You never change a battery, and it handles very large shades and big groups better. We tell you which one fits after we see the windows. See <a href="window-treatments-nyc.html" {A}>all window treatments</a> or <a href="motorized-shades-cost.html" {A}>what they cost</a>.'],
         ["You're renovating or building", "You have a full wall of glass or very large windows", "The shades will move many times a day", "You want them hidden in a ceiling pocket"]),
      ],
      fig=("dtv-installations-living-room-shades-lowered-evening.webp", "Living room with motorized shades lowered over a terrace door and a narrow window"),
      faqs=[("How long do the batteries last?", "Lutron rates its Serena battery shades at roughly three to five years per set, depending on how often they move. Large or heavy shades that move all day use them faster."),
            ("What happens when the batteries die?", "The shade stops moving until you change them. It's a quick swap, and we can come do it for you, especially on high windows."),
            ("Are battery operated shades quiet?", "Yes, a good motor is a low hum. We can show you one running before you order."),
            ("Can battery shades run on a schedule?", "Yes. With the right hub they open and close by time of day or by sunrise and sunset, the same as wired shades."),
            ("Do they cost less than hardwired shades?", "The motor costs more, but you skip the wiring and wall repair. In a finished apartment that usually makes battery the cheaper job overall. We price it both ways if you ask."),
            ("Do I need co-op board approval?", "Battery shades usually don't involve wall work, so many buildings treat them as a simple installation. Rules differ, so check with your managing agent. We send the certificate of insurance they ask for."),
            COMMON_FAQ_WARRANTY]),
]


def build(p):
    url = BASE + p["slug"] + ".html"
    head = "\n".join(tpl[:59])
    plain_title = html.unescape(p["title"])
    head = re.sub(r"<title>.*?</title>", f"<title>{p['title']}</title>", head)
    for prop in ("description",):
        head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(p["desc"])}">', head)
    head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{p["title"]}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(p["desc"])}">', head)
    head = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head)
    head = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{BASE}assets/work/{p["img"]}">', head)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}
    biz = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness".*?)</script>', head).group(1))
    biz.update(url=url, image=f"{BASE}assets/work/{p['img']}", description=p["desc"])
    crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE}, {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]}
    service = {"@context": "https://schema.org", "@type": "Service", "name": p["h1"], "serviceType": p["eyebrow"], "provider": {"@id": BASE + "#business"}, "areaServed": biz["areaServed"], "url": url}
    lines = head.split("\n")
    out = []
    for ln in lines:
        if 'application/ld+json' in ln:
            if '"FAQPage"' in ln:
                ln = f'<script type="application/ld+json" data-faq>{json.dumps(faq_ld, ensure_ascii=False)}</script>'
            elif '"HomeAndConstructionBusiness"' in ln:
                ln = f'<script type="application/ld+json">{json.dumps(biz, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(service, ensure_ascii=False)}</script>'
            elif '"BreadcrumbList"' in ln:
                ln = f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>'
        out.append(ln)
    body = [hero(p["img"], p["eyebrow"], p["h1"], p["lead"])]
    if p.get("cards"):
        body.append(cards(*p["cards"]))
    for i, (t, ps, items, *anchor) in enumerate(p["sections"]):
        sec = section(i + 1, t, ps, items, dark=(i % 2 == 0))
        body.append(sec.replace("<section ", f'<section id="{anchor[0]}" ', 1) if anchor else sec)
        if i == 0:
            body.append(figure(*p["fig"]))
    body.append(faq_html(p["faqs"]))
    body.append(related([l for l in p.get("related", RELATED_ALL) if l[0] != p["slug"] + ".html"]))
    tail = "\n".join(tpl[next(i for i, l in enumerate(tpl) if "min-height: 480px" in l and l.lstrip().startswith("<section")):])  # closing call-to-action onward
    (SITE / (p["slug"] + ".html")).write_text("\n".join(out) + "\n" + "\n".join(body) + "\n" + tail)
    print("wrote", p["slug"], len(plain_title), len(p["desc"]))


import sys
for p in PAGES:
    if len(sys.argv) < 2 or p["slug"] in sys.argv[1:]:
        build(p)
