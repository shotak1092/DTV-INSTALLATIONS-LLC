"""Add/refresh the Residential and Commercial dropdowns on every page. Safe to re-run. Keeps line counts unchanged."""
import re, pathlib
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
RES = [("window-treatments-nyc", "Window Treatments"), ("shading-lighting", "Lighting Control"), ("battery-operated-window-treatments-nyc", "Battery Operated Shades"), ("lutron-shades", "Lutron Shades"),
       ("roller-blackout-solar-shades", "Roller, Blackout &amp; Solar"), ("smart-home", "Smart Home"),
       ("home-theater", "Home Theater"), ("home-audio", "Home Audio"), ("tv-mounting", "TV Mounting"), ("cctv", "Security Cameras"), ("intercom", "Video Intercom"), ("residential", "All Residential")]
COM = [("window-treatments-nyc", "Window Treatments", "#commercial"), ("conference-room", "Conference Rooms"), ("zoom-rooms-nyc", "Zoom Rooms"), ("neat-board-installation-nyc", "Neat Boards"),
       ("microsoft-teams-rooms-nyc", "Teams &amp; Logitech Rooms"), ("office-sound-system-nyc", "Office Sound Systems"), ("digital-signage", "Digital Signage"),
       ("restaurants", "Restaurants"), ("hotels", "Hotels"), ("churches", "Churches"), ("commercial", "All Commercial")]
CSS = ("/*dd*/.dd{position:relative;display:inline-flex;align-items:flex-start;gap:2px}.dd-b{background:none;border:0;color:#D4AF55;cursor:pointer;font-size:11px;line-height:1;padding:4px 6px;margin:-1px 0 0}"
       ".dd-m{display:none;position:absolute;top:100%;left:-18px;z-index:50;min-width:250px;padding:12px 0;background:#15120f;border:1px solid rgba(212,175,85,.35);box-shadow:0 18px 40px rgba(0,0,0,.6)}"
       ".dd:hover .dd-m,.dd:focus-within .dd-m,.dd.on .dd-m{display:block}.dd-m a{display:block;padding:10px 20px;color:#ece6dc;font-size:14px;letter-spacing:.02em;text-transform:none;white-space:nowrap}"
       ".dd-m a:hover,.dd-m a:focus{background:rgba(212,175,85,.14);color:#f6f1e8}@media(hover:none){.dd:hover:not(.on) .dd-m,.dd:focus-within:not(.on) .dd-m{display:none}.dd-b{padding:10px 12px;margin:-7px 0 0}}/*/dd*/")
JS = ("<script data-dd>document.querySelectorAll('.dd-b').forEach(function(b){function T(e){e.preventDefault();e.stopPropagation();var d=b.parentNode,o=!d.classList.contains('on');"
      "document.querySelectorAll('.dd.on').forEach(function(x){x.classList.remove('on');x.querySelector('.dd-b').setAttribute('aria-expanded','false')});if(o)d.classList.add('on');b.setAttribute('aria-expanded',o)}b.addEventListener('click',T);b.parentNode.firstElementChild.addEventListener('click',T)});"
      "document.addEventListener('click',function(){document.querySelectorAll('.dd.on').forEach(function(x){x.classList.remove('on');x.querySelector('.dd-b').setAttribute('aria-expanded','false')})})</script>")
n = 0
for f in list(SITE.glob("*.html")) + list(SITE.glob("blog/*.html")):
    s = f.read_text()
    if '<nav aria-label="Main"' not in s: continue
    lines = s.count("\n")
    pre = "../" if f.parent.name == "blog" else ""
    s = re.sub(r"/\*dd\*/.*?/\*/dd\*/", "", s)
    s = re.sub(r"<script data-dd>.*?</script>", "", s)
    s = re.sub(r'<span class="dd">(<a [^>]*>[^<]*</a>)<button.*?</span><!--dd-->', r"\1", s)
    a, b = s.index('<nav aria-label="Main"'), 0
    b = s.index("</nav>", a)
    nav = s[a:b]
    for name, items in (("Residential", RES), ("Commercial", COM)):
        m = re.search(r'<a [^>]*>%s</a>' % name, nav)
        links = "".join(f'<a href="{pre}{i[0]}.html{i[2] if len(i) > 2 else ""}">{i[1]}</a>' for i in items)
        nav = nav.replace(m.group(0), f'<span class="dd">{m.group(0)}<button class="dd-b" type="button" aria-expanded="false" aria-label="{name} menu">&#9662;</button><span class="dd-m">{links}</span></span><!--dd-->', 1)
    s = s[:a] + nav + s[b:]
    s = s.replace("</nav>", "</nav>" + JS, 1).replace("<style>", "<style>" + CSS, 1)
    assert s.count("\n") == lines and CSS in s, f
    for i in RES + COM: assert (SITE / (i[0] + ".html")).exists(), i
    f.write_text(s); n += 1
print("menus on", n, "pages")
