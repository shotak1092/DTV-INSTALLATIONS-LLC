"""Blog posts. Plain voice, no copied text, no invented projects or prices; published figures cited with links."""

DOLBY_SETUP = "https://www.dolby.com/about/support/guide/dolby-atmos-speaker-setup/"
DOLBY_714 = "https://www.dolby.com/about/support/guide/speaker-setup-guides/7.1.4-overhead-speaker-setup-guide"
UPSCALE = "https://www.upscalelivingmag.com/brand-features/5-best-smart-motorized-shades-installers-in-manhattan-costs-brands-pro-tips/"

MS_PREP = "https://learn.microsoft.com/en-us/microsoftteams/rooms/rooms-prep"
MS_GUIDE = "https://learn.microsoft.com/en-us/microsoftteams/rooms/room-planning-guidance"
MS_DESIGN = "https://learn.microsoft.com/en-us/microsoftteams/hybrid-meetings-room-design"
ZOOM_FW = "https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0065712"

POSTS = [
dict(
 slug="what-motorized-shades-cost-nyc",
 date="2026-12-17",
 title="What Motorized Shades Really Cost in an NYC Apartment | NYC Shades & Lights",
 desc="A straight answer on motorized shade pricing in New York: the published per-window range, what pushes it up, and where people overspend or underspend.",
 h1="What Motorized Shades Really Cost in an NYC Apartment",
 hero="dtv-installations-living-room-shades-lowered-evening.webp",
 alt="Living room with motorized shades lowered in the evening",
 lead="It's the first question everyone asks, usually before we've seen a single window. Here's the honest version: the published range, what actually moves the number, and where the money is worth spending.",
 sections=[
  ("The short answer", [
    f"Published 2026 figures for Manhattan put professionally installed motorized shades at roughly **$300 to $1,000 per window**, and a one-bedroom with five or six windows at about **$3,000 to $8,000 all-in** ([Upscale Living]({UPSCALE})).",
    "That's a wide range for a reason. A small bedroom window with a battery roller shade and a remote is one product. A 14-foot wall of glass with a dual shade, a ceiling pocket and a keypad by the door is another.",
  ]),
  ("What actually moves the number", [
    ("ul", [
      "**Size.** Wide and tall glass needs a bigger tube and motor, and sometimes two shades coupled together.",
      "**Fabric.** Solar screens, light-filtering and blackout are priced differently. Designer textiles add more; the same article puts that at 20 to 30 percent.",
      "**Power.** Battery shades skip the wiring but cost more per motor. Wired shades cost more to install but you never touch a battery again.",
      "**Blackout details.** Side channels and pockets are what make a bedroom actually dark. They're extra, and they're worth it.",
      "**Controls.** A remote is cheap. Keypads, schedules and scenes tied to your lighting cost more, but that's where you feel the difference every day.",
    ]),
  ]),
  ("Where people overspend", [
    "Putting premium fabric on every window, including the ones nobody looks at. Or buying a big control system for two shades. Start with the rooms that bother you most: usually the bedroom that gets 6 AM sun and the living room with glare on the TV.",
  ]),
  ("Where people underspend", [
    "Skipping side channels in a bedroom and then living with a bright stripe down each edge. Or going battery in a full gut renovation when the walls were open and wiring would have cost less. If you're renovating, plan the shades with the contractor before drywall.",
  ]),
  ("How we quote", [
    "We come out, measure every window, look at the light and how you use the room, and give you a line-item quote: fabric, motor, brackets, controls and programming, each one visible. You can see exactly where the money goes and cut what you don't need. Full breakdown on our [motorized shades cost guide](../motorized-shades-cost.html).",
  ]),
 ],
 faq=[("How much do motorized shades cost per window in NYC?", f"Published 2026 Manhattan figures put them at roughly $300 to $1,000 per window installed ([Upscale Living]({UPSCALE})). Size, fabric, power and controls decide where you land."),
      ("Is it cheaper to motorize only some windows?", "Yes. Most people start with bedrooms or the main living space and add more later on the same Lutron system.")],
),
dict(
 slug="lutron-caseta-vs-radiora-3",
 date="2026-12-17",
 title="Lutron Caséta vs RadioRA 3: Which One Fits Your Home? | NYC Shades & Lights",
 desc="Caséta and RadioRA 3 both run Lutron lights and shades. Here's how they differ in scale, keypads, shades and setup, and which one makes sense for an NYC apartment or house.",
 h1="Lutron Caséta vs RadioRA 3: Which One Fits Your Home?",
 hero="keypad-living-room-shades.webp",
 alt="Lutron keypad controlling living room shades",
 lead="Both are Lutron, both are wireless, both run lights and shades from your phone. The difference is how big the system is going to get and how you want to control it day to day.",
 sections=[
  ("Caséta in one paragraph", [
    "Caséta is Lutron's smaller system. Smart dimmers and switches, Pico remotes, Serena shades and a Smart Bridge, all run from the Lutron app and Apple Home, Alexa or Google. It's simple, it's reliable, and it's sized for an apartment or a few rooms in a house.",
  ]),
  ("RadioRA 3 in one paragraph", [
    "RadioRA 3 is Lutron's whole-home system. It adds engraved keypads, a processor that handles scenes and schedules for the entire home, sunrise and sunset timing, and support for Lutron's higher-end shade lines like Triathlon, Sivoia QS and Palladiom. A Lutron dealer designs and programs it.",
  ]),
  ("How they compare", [
    ("table", ["", "Caséta", "RadioRA 3"], [
      ["Best for", "Apartments, a few rooms", "Whole apartments and houses"],
      ["Wall controls", "Smart dimmers and Pico remotes", "Engraved keypads, dimmers, Picos"],
      ["Shades", "Serena", "Serena, Triathlon, Sivoia QS, Palladiom"],
      ["Scenes and schedules", "Basic, in the app", "Whole-home scenes, astronomic timing"],
      ["Setup", "Can be DIY", "Designed and programmed by a dealer"],
      ["Voice and phone", "Lutron app, Apple Home, Alexa, Google", "Lutron app, Apple Home, Alexa, Google"]]),
  ]),
  ("Which one we'd pick", [
    ("ul", [
      "**One or two rooms, maybe a few shades:** Caséta. No reason to pay for more.",
      "**A whole apartment, keypads by the doors, shades and lights working together:** RadioRA 3.",
      "**A full renovation:** RadioRA 3, or HomeWorks for a large home. Plan the wiring and keypad locations before the walls close.",
      "**Not sure yet:** start with what you need now. Lutron gear isn't wasted if you grow, and we can tell you at the walkthrough whether a move to RadioRA 3 later makes sense.",
    ]),
  ]),
  ("Where we come in", [
    "We're the shading and lighting division of DTV Installations, an authorized Lutron dealer. We install and program both systems, set up the scenes you'll actually use, and show everyone in the home how it works. More on [Lutron shade lines and control](../lutron-shades.html).",
  ]),
 ],
 faq=[("Can Caséta control motorized shades?", "Yes, Lutron Serena shades work with Caséta. Higher-end lines like Triathlon, Sivoia QS and Palladiom run on RadioRA 3 or HomeWorks."),
      ("Can I install RadioRA 3 myself?", "RadioRA 3 is designed and programmed by a Lutron dealer. Caséta is the system built for DIY setup.")],
),
dict(
 slug="shades-for-floor-to-ceiling-windows-nyc",
 date="2026-12-17",
 title="Shades for Floor-to-Ceiling Glass in NYC Apartments | NYC Shades & Lights",
 desc="Glare, heat and privacy on a wall of glass: how to choose solar, blackout and dual shades, handle concrete ceilings and building rules, and size shades for wide windows.",
 h1="Shades for Floor-to-Ceiling Glass in NYC Apartments",
 hero="dtv-installations-terrace-solar-shades-manhattan.webp",
 alt="Solar roller shades over floor-to-ceiling glass facing a Manhattan terrace",
 lead="A wall of glass is why you bought the apartment. It's also why the TV has glare at 3 PM, the bedroom is bright at 5 AM and the neighbors across the street can see in at night. Here's how we handle it.",
 sections=[
  ("Start with what bothers you", [
    "Glare and heat during the day, privacy at night, darkness for sleep. Most floor-to-ceiling rooms have at least two of those, and one fabric can't do all three.",
  ]),
  ("Solar screens for the day", [
    "A solar screen is a woven fabric you can see through. It cuts glare and heat but keeps the view. The openness, usually somewhere between 1 and 10 percent, sets the balance: lower blocks more, higher keeps more view. For a living room facing the river or the skyline, this is usually the shade you'll leave down most of the day.",
  ]),
  ("Blackout and dual shades for the night", [
    "Solar screens don't give privacy after dark, because once it's brighter inside than outside, people can see in. For bedrooms you want blackout. For living rooms that need both, a dual shade puts a solar screen and a blackout on one bracket with two motors, so you use one or the other.",
  ]),
  ("Concrete ceilings and where the roller goes", [
    "A lot of NYC condos have concrete ceilings, so you can't just cut a pocket. The usual answers are a fascia that hides the roller, a dropped soffit built during a renovation, or a clean exposed bracket. If you're renovating, decide this with the contractor before the ceiling is finished.",
  ]),
  ("Wide glass", [
    "Very wide windows may need larger motors, or two or three shades coupled so they move together and line up. Where the mullions fall decides where the shade breaks. We plan the splits so the shade lines follow the window, not cut across it.",
  ]),
  ("Building rules", [
    "Some buildings have rules on what shows from the street, like a required lining color. Some limit drilling hours or require a certificate of insurance before anyone works. Check the house rules or ask management before you choose fabrics. We'll handle the COI and the scheduling.",
  ]),
  ("Put it on a schedule", [
    "The reason to motorize glass walls: the shades come down when the sun hits that side of the building and go up when it moves on, without anyone touching them. On Lutron RadioRA 3 or HomeWorks they can follow sunrise and sunset and run with your lighting. More on [roller, blackout and solar shades](../roller-blackout-solar-shades.html) and [Lutron control](../lutron-shades.html).",
  ]),
 ],
 faq=[("Can people see in through solar shades at night?", "Yes. Once it's brighter inside than outside, solar screens become see-through from outside. Use a blackout or dual shade for night privacy."),
      ("What if my ceiling is concrete?", "Use a fascia, an exposed bracket, or build a soffit during a renovation. Cutting a pocket into a concrete slab usually isn't an option.")],
),
dict(
 slug="home-theater-installation-brooklyn",
 date="2026-12-22",
 title="Home Theater Installation in Brooklyn: What to Plan For | NYC Shades & Lights",
 desc="Home theater installation in Brooklyn brownstones, condos and basements: room choice, screen and projector, Dolby Atmos speaker layout, wiring old walls, light control and what to sort out before work starts.",
 h1="Home Theater Installation in Brooklyn",
 hero="dtv-installations-two-row-theater-recliners.webp",
 alt="Two rows of theater recliners in a dedicated home theater",
 lead="A home theater in Brooklyn usually means one of three rooms: a brownstone cellar or garden level, a spare room in a condo, or a living room that has to double as one. The gear is the easy part. The room, the wiring path and the light are what decide whether it works.",
 sections=[
  ("The short answer", [
    "A good Brooklyn theater comes down to five decisions, roughly in this order: which room, how you'll control light, screen size and type, speaker layout, and how the wire gets from the rack to every speaker and the display. Get the first and last right and the rest is shopping. Get them wrong and no amount of equipment fixes it.",
    "We plan all five at one walkthrough, then quote line by line so you can see where the money goes.",
  ]),
  ("Pick the room before the gear", [
    ("ul", [
      "**Brownstone cellar or garden level.** Usually the best candidate: few windows, the most separation from bedrooms, and often open ceilings during a renovation. Check headroom early. Low ceilings limit projector placement and overhead speakers.",
      "**Spare room in a condo or co-op.** Works well as a dedicated room. Sound travels through shared walls and slabs, so think about your neighbors when you choose subwoofer size and placement.",
      "**Living room media setup.** A large TV, a sound bar or in-wall speakers, and shades that handle afternoon glare. Less immersive, but it's the room you actually use every day.",
    ]),
  ]),
  ("Light control comes first", [
    "Projectors and big screens both lose contrast the moment daylight hits them. A theater with windows needs blackout shades, ideally with side channels so light doesn't leak at the edges. If it's a dual-use living room, a solar shade for the day and a blackout for movie night on the same bracket covers both.",
    "Then the lights. Dimmable lighting tied to scenes (a Watch scene that drops the room lights, brings the shades down and leaves a low step light on) is what makes a room feel like a theater instead of a TV room. On Lutron, that's one button on a keypad or in the app. More on [Lutron shades and control](../lutron-shades.html) and our [Brooklyn shade work](../motorized-shades-brooklyn.html).",
  ]),
  ("Screen: TV or projector", [
    "In a room you can make dark, a projector and a fixed screen give you a bigger image for the space. In a room with windows you'll use in daylight, a large TV is usually the better call, since it holds up against ambient light far better.",
    "Either way, sightlines matter more than spec sheets. Two rows of seating needs a riser or a higher screen so the back row isn't watching the front row's heads. In a brownstone, also check where the screen wall is relative to the chimney breast and any radiators before you commit to a layout.",
  ]),
  ("Speaker layout and Dolby Atmos", [
    f"Dolby lists home layouts from 5.1 up to 7.1.4. The last number is the height channels, so 7.1.4 means \"seven main speakers, one subwoofer, and four overhead or height speakers\" ([Dolby]({DOLBY_SETUP})). Height speakers are \"either installed in the ceiling of the listening space or are upward-firing speakers that bounce sound off the ceiling\" (same source).",
    f"Dolby recommends main speakers at about seated ear height, which it puts at about 3.9 feet off the floor, angled toward the listening position. For overhead installs it says plainly: \"We recommend you use professional installers who have experience with overhead speakers\" ([Dolby 7.1.4 guide]({DOLBY_714})).",
    "In practice, in-ceiling speakers are the better choice when you can get into the ceiling. Upward-firing speakers are a fallback for rooms where you can't. In a cellar with open joists or a gut renovation, cutting in four ceiling speakers is straightforward. In a finished condo with a concrete slab above, it may not be, and that's when an in-wall or upward-firing layout makes sense.",
  ]),
  ("Wiring old Brooklyn walls", [
    "This is where Brooklyn jobs differ from new construction. Brownstones and older row houses often have plaster and lath walls, joists running the \"wrong\" way for your cable path, and decades of earlier work hidden inside. Fishing wire is possible, but it takes planning and patience, and sometimes the cleanest route is through a closet or down from the floor above.",
    ("ul", [
      "**Renovating?** Run speaker wire, HDMI or fiber to the display, network, and conduit to the screen and projector location while the walls are open. Conduit is cheap insurance for whatever comes next.",
      "**Already finished?** We plan routes to minimize patching and tell you up front where a wall or ceiling will need to be opened.",
      "**Equipment location.** Put the receiver or processor, streaming gear and network switch in a ventilated rack or closet, not inside a sealed cabinet under the TV.",
    ]),
  ]),
  ("Building and neighbor details", [
    "In a condo or co-op, the board or management usually wants a certificate of insurance before work starts, and many buildings limit work hours and freight elevator use. Ask for the alteration rules early so scheduling doesn't stall the job. If the house is in a landmarked district, check the rules before anything that touches the exterior, like a new wall penetration or an antenna.",
    "Bass carries through floors more than anything else. If there are neighbors below or beside you, choose subwoofer placement with that in mind and keep it off shared walls where you can.",
  ]),
  ("How we handle it", [
    "We're the shading, lighting and AV side of DTV Installations LLC, a licensed low-voltage and AV integrator that has worked across NYC for about 19 years and more than 1,000 projects in NY, NJ and CT. We're an authorized dealer for the major brands, including Lutron.",
    ("ul", [
      "One walkthrough covering room, light, screen, speakers and wire path, then a line-item quote.",
      "We handle the building paperwork, including COIs with $2M coverage, and work to the building's hours.",
      "No extra charge for union or after-hours work.",
      "Calibration and programming at the end: speaker levels, one-button scenes, and a walkthrough for everyone who'll use it.",
      "One-year warranty on labor and parts.",
    ]),
    "See our [home theater work](../home-theater.html) and the areas we cover in [Brooklyn](../brooklyn-ny.html), or call (212) 540-1199.",
  ]),
 ],
 faq=[("Do I need in-ceiling speakers for Dolby Atmos?", f"No. Dolby says height speakers can be installed in the ceiling or be upward-firing speakers that bounce sound off it ([Dolby]({DOLBY_SETUP})). In-ceiling is our first choice when the ceiling is accessible."),
      ("Can you install a theater in a finished brownstone without tearing up walls?", "Usually, yes. Plaster walls and old framing take more planning to fish wire through, and we'll tell you at the walkthrough if any spot will need a wall or ceiling opened and patched."),
      ("Is a projector or a TV better for a Brooklyn apartment?", "If you can make the room dark, a projector gives a bigger picture. If the room gets daylight and you use it during the day, a large TV usually looks better."),
      ("What does 7.1.4 mean?", f"Seven main speakers, one subwoofer and four height speakers, per [Dolby]({DOLBY_SETUP})."),
      ("Can the theater lights and shades work on one button?", "Yes. With Lutron lighting and shades, one keypad button or app scene can dim the lights and lower the blackout shades together."),
      ("Do you handle the building's COI and work rules?", "Yes. We provide COIs with $2M coverage and schedule around the building's work hours and elevator rules.")],
),
dict(
 slug="video-conferencing-installation-new-york-city",
 date="2026-12-22",
 title="Video Conferencing Installation in New York City: A Room-by-Room Guide | NYC Shades & Lights",
 desc="Video conferencing installation in New York City: what a Teams or Zoom room needs for network, camera, microphones, displays, acoustics and light, plus the building logistics that slow NYC office jobs down.",
 h1="Video Conferencing Installation in New York City",
 hero="dtv-installations-conference-room-commissioning.webp",
 alt="Conference room video system being commissioned",
 lead="Most bad meeting rooms in New York don't have bad equipment. They have a camera in the wrong spot, a single microphone for a twelve-foot table, glass walls that ring, and a network nobody planned for. Here's what a room actually needs, and what it takes to get it installed in an NYC office building.",
 sections=[
  ("The short answer", [
    "A video conferencing room that works every morning comes down to six things: a wired network drop, a camera below the display, microphone coverage at every seat, display size and count matched to the room, some acoustic treatment, and control of window light. The platform, Microsoft Teams Rooms or Zoom Rooms, decides the software and some network settings. It doesn't change the physics of the room.",
    "In New York, add a seventh: building logistics. COIs, freight elevator bookings and after-hours work windows decide your schedule more often than the equipment does.",
  ]),
  ("Network first, and wired", [
    f"Microsoft is blunt about this: \"We strongly recommend that you connect your Teams Rooms devices to a wired network for greater stability and performance,\" and it recommends \"10 mbps up/down per Teams Room\" ([Microsoft Learn]({MS_PREP})). Initial setup should be done on a wired connection too.",
    ("ul", [
      f"**Proxies.** Teams Rooms \"does not support proxy authentication\" ([Microsoft]({MS_PREP})). If your office runs an authenticating proxy, IT needs an exception before install day.",
      f"**Sign-in.** Microsoft says not to require interactive MFA or any sign-in step \"that an unattended room cannot complete\" (same source). This is the most common reason a new room sits dark on day one.",
      f"**Zoom Rooms ports.** Zoom's firewall article lists the room talking to the Zoom cloud on UDP 3478, 3479 and 8801 plus TCP 443, and the controller reaching the room on TCP 9090 and 9091 ([Zoom]({ZOOM_FW})). If the touch controller is on Wi-Fi, client or AP isolation has to be off on that network.",
      f"**Default passwords.** Teams Rooms ships with a known local admin password, and Microsoft says to change it \"as soon as possible\" ([Microsoft]({MS_PREP})). We do it at commissioning.",
    ]),
    "In older Midtown and Downtown buildings, the network closet is often on another floor or across the suite. We confirm the cable path and the switch port during the walkthrough, not the morning of the install.",
  ]),
  ("Camera and display at the front of the room", [
    f"For a standard room, Microsoft's design guidance says \"below the display and centered horizontally is often a good location to get a view of all participants\" ([Microsoft]({MS_DESIGN})). That's where we start. A camera mounted high above a TV makes everyone look like security footage.",
    f"On displays, Microsoft's planning guide says \"dual displays are recommended for medium or large rooms,\" and a touch console is required for a dual-display setup ([Microsoft]({MS_GUIDE})). One screen shows people, the other shows content, and nobody has to choose.",
    "Before we mount anything, we check the wall. Plenty of NYC conference rooms have a glass front, a demising wall with no blocking, or a column right where the TV should go. Heavy displays need real backing, and in a glass-walled room the front wall is the one solid wall left, which is also where the cable has to come down.",
  ]),
  ("Microphones at every seat", [
    f"Microsoft's rule is simple: \"Microphone and speaker coverage must include every seat in the room without leaving gaps\" ([Microsoft]({MS_GUIDE})). All-in-one bars work in smaller rooms where people sit close to the device. In a full-size room, Microsoft suggests at least two table microphones \"so that no participants are more than a few feet from one\" ([Microsoft]({MS_DESIGN})).",
    "This is where most rooms fail. The far end of the table always sounds like a phone call from a parking garage. Ceiling or table mics placed for the real seating plan fix it, and we test from every chair before we leave.",
  ]),
  ("Acoustics and light", [
    f"For a room that fits about ten people, Microsoft's guidance is \"approximately 25 feet wide by 14 feet deep,\" with \"at least two walls\" acoustically treated and the floor \"carpeted or otherwise acoustically treated\" ([Microsoft]({MS_DESIGN})). New York offices love glass and polished concrete, which is exactly the wrong combination for microphones. Panels, a rug, or fabric on one wall make a measurable difference on calls.",
    f"Light matters as much as sound. Microsoft says rooms with windows should have \"window treatments that allow for external light to be blocked during meetings,\" with even overhead lighting and minimal direct light on the displays to \"avoid introducing glare\" ([Microsoft]({MS_DESIGN})). A west-facing room at 4 PM backlights everyone into silhouettes. Motorized shades on a schedule, and dimmable lighting tied to a Meeting scene, solve that without anyone hunting for a pull cord. That's the part most AV companies skip and the part we do every day: see our [shading and lighting work](../shading-lighting.html).",
  ]),
  ("Power and cable at the table", [
    f"Microsoft calls for power and network at both the table and the equipment location, at a minimum ([Microsoft]({MS_DESIGN})). In an existing NYC office that usually means a floor box, a core drill, or a run through the ceiling and down a table leg. Core drilling a slab usually needs building approval, so we raise it early with management.",
  ]),
  ("NYC building logistics", [
    ("ul", [
      "**COIs.** Most commercial buildings want a certificate of insurance naming the landlord and managing agent before any vendor gets past the lobby. We turn those around quickly with $2M coverage.",
      "**Freight and hours.** Displays and racks come up the freight elevator, which has to be booked. Many buildings only allow noisy work, like drilling, before or after business hours.",
      "**Union buildings.** Some buildings require union labor. We work in them, and there's no extra charge for union or after-hours work.",
      "**Live offices.** If the floor is occupied, we stage the work so rooms come offline one at a time instead of all at once.",
    ]),
  ]),
  ("How we handle it", [
    "NYC Shades & Lights is the shading, lighting and AV side of DTV Installations LLC, a licensed low-voltage and AV integrator with about 19 years and more than 1,000 projects across NY, NJ and CT. We're an authorized dealer for all major brands, including Lutron.",
    ("ul", [
      "A walkthrough of each room: seating, wall construction, windows, network path and power.",
      "A line-item quote per room, so you can see camera, audio, display, cabling and labor separately.",
      "Installation scheduled around your building's rules, with the COI handled by us.",
      "Commissioning: sign-in, firmware, password changes, a test call from every seat, and a short walkthrough for your staff.",
      "One-year warranty on labor and parts.",
    ]),
    "See our [video conferencing](../video-conferencing.html) and [conference room](../conference-room.html) pages, or call (212) 540-1199 with your floor plan and room count.",
  ]),
 ],
 faq=[("Can a Teams Room run on Wi-Fi?", f"It can, but Microsoft strongly recommends a wired connection and says initial setup should be done wired ([Microsoft]({MS_PREP})). We run a cable drop to every room we install."),
      ("How much bandwidth does a video conferencing room need?", f"Microsoft recommends 10 Mbps up and down per Teams Room ([Microsoft]({MS_PREP})). Plan for every room in use at once, not just one."),
      ("Do I need two displays in a conference room?", f"Microsoft recommends dual displays for medium and large rooms ([Microsoft]({MS_GUIDE})). A small huddle room is usually fine with one."),
      ("Where should the camera go?", f"Below the display and centered is Microsoft's usual starting point for a standard room ([Microsoft]({MS_DESIGN}))."),
      ("Why does the far end of our table sound bad on calls?", f"Usually there's one microphone at the front of the room. Microsoft says coverage must include every seat without gaps ([Microsoft]({MS_GUIDE})). Adding table or ceiling mics for the real seating plan fixes it."),
      ("Do you work in union buildings and after hours in Manhattan?", "Yes. There's no extra charge for Manhattan, union or after-hours work, and we provide COIs with $2M coverage.")],
),
]
