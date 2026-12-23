"""Build brochures/ip2-10926.html (Stone House, Calvià Village) from the IP2-10886 flipbook.

    python3 tools/make_brochure_ip2_10926.py <photo folder with p01.jpg .. p34.jpg>

Keeps the template's style sheet, fonts, logo and page-turn script, replaces the pages, the
photos and the wording. The page turn is the original 3D flip; on phones only the dimming layer is removed.
"""
import base64, io, json, re, sys
from PIL import Image

sys.path.insert(0, __file__.rsplit("/", 1)[0])

REF = "IP2-10926"
LISTING = "https://www.imperial-properties.com/en/IP2-10926-villa-calvia-mallorca-01A601"
WA = "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP2-10926%20in%20Calvi%C3%A0%20Village."


def webp(path, width, q):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def img(k, label="", pos="50% 50%", extra=""):
    return f'<i class="img i-{k} {extra}" data-k="{k}" role="img" aria-label="{label}" style="background-position:{pos}"></i>'


def folio(n, dk=False):
    return f'<div class="folio{" dk" if dk else ""}"><span>{n:02d}</span><span>Imperial Properties</span></div>'


def full(k, lbl, ttl, card="", pos="50% 50%", sec=""):
    s = f' data-sec="{sec}"' if sec else ""
    return (f'<div class="pg full"{s}>{img(k, ttl, pos)}<div class="shade"></div>'
            f'<div class="cap cap-bl"><span class="lbl">{lbl}</span><span class="ttl">{ttl}</span></div>{card}</div>')


CARDS = {
    "south": '<aside class="card card-tl"><span class="lbl gold">Calvià Village</span><b class="c-big">A real village</b><p>Narrow streets, a working centre, local bars and restaurants, open all year. Inland, a short drive from the south-west coast, with Santa Ponsa, Port Adriano and Puerto Portals within easy reach.</p><a class="more" href="https://www.imperial-properties.com/en/blog/" target="_blank" rel="noopener">Explore the south-west →</a></aside>',
    "here": '<aside class="card card-tl"><span class="lbl gold">Getting here</span><b class="c-big">≈ 2 h</b><p>from London, Paris, Frankfurt and Zürich. Palma and its airport are a straightforward drive from the village.</p></aside>',
    "safe": '<aside class="card card-tl"><span class="lbl gold">Safety &amp; stability</span><b class="c-big">27th</b><p>of 163 countries: Spain&#x27;s place in the 2026 Global Peace Index, ahead of the UK and the US. An EU and euro member, with title protected by the public Land Registry.</p><span class="c-src">Institute for Economics &amp; Peace, 2026</span></aside>',
    "school": '<aside class="card card-tl"><span class="lbl gold">Family &amp; education</span><b class="c-big">19</b><p>international schools on the island, several close to the south-west, teaching British, IB, German, French and Swedish curricula.</p><a class="more" href="https://www.imperial-properties.com/en/blog/international-schools-in-mallorca-2026-the-complete-family-guide-1" target="_blank" rel="noopener">International schools guide →</a></aside>',
    "buy": '<aside class="card card-tl"><span class="lbl gold">Buying with confidence</span><b class="c-big">Open to all</b><p>No restrictions on foreign buyers. Title is recorded at the Land Registry, and we introduce trusted legal and tax advisers.</p><a class="more" href="https://www.imperial-properties.com/en/blog/balearic-government-non-resident-property-restrictions" target="_blank" rel="noopener">Non-resident buyers: the facts →</a></aside>',
}

TOC = [("The House", 2), ("The Stone House", 3), ("The Entrance", 5), ("The Pool", 6), ("Outdoors", 7), ("The Lounge-Diner", 8),
       ("Living", 9), ("The Kitchen", 10), ("Bedrooms", 11), ("Stone & Timber", 12), ("Details", 13), ("The Location", 14), ("Key Facts", 15), ("Arrange a Viewing", 16)]

leaves = []

# 0: cover | contents
leaves.append((
    f'<div class="pg cover">{img("p04", "The 1880s stone house and its garden")}<div class="cv-shade"></div>'
    '<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>'
    '<div class="cv-bot"><span class="lbl gold">For sale · Calvià Village · Mallorca</span><h1>Stone House<br><em>Calvià Village</em></h1><span class="rule"></span>'
    f'<span class="ref">{REF} · Four bedrooms · Pool · Views to the sea</span></div></div>',
    '<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>An 1880s house above the village</h2><span class="rule"></span><ol>'
    + "".join(f'<li data-go="{p}"><span>{t.replace("&", "&amp;")}</span><i></i><b>{p:02d}</b></li>' for t, p in TOC)
    + '</ol><p class="small">Tap a chapter to go straight there.</p></div>' + folio(1) + '</div>'))

# 1: the house | pano left
leaves.append((
    '<div class="pg txt" data-sec="The House"><div class="in"><span class="lbl">The House</span><h2>Four levels of stone and timber</h2><span class="rule"></span>'
    '<p class="lead">A detached casa de piedra from the 1880s, set high on a south-facing plot at the edge of Calvià village.</p>'
    '<p>Each staircase opens onto something different: the original historic doors, a glass and wooden stair that joins old and new, a lounge-diner of exposed stone and beams, and bedrooms tucked away on their own levels.</p>'
    '<p>Outside, a pool with its terrace sits under mature olive trees, with a pergola seating area framed by bougainvillea.</p>'
    '<div class="figs"><div><b>4</b><span>Bedrooms</span></div><div><b>2</b><span>Bathrooms</span></div><div><b>224 m²</b><span>Built</span></div><div><b>564 m²</b><span>Plot</span></div></div></div>' + folio(2) + '</div>',
    '<div class="pg full pano pano-l" data-sec="The Stone House">' + img("p02", "") + '</div>'))

# 2: pano right | entrance
leaves.append((
    '<div class="pg full pano pano-r">' + img("p02", "The stone house in its garden") + '<div class="shade"></div>'
    '<div class="cap cap-br"><span class="lbl">The Stone House</span><span class="ttl">Over a century of hand-cut stone</span></div></div>',
    full("p06", "The Entrance", "The original wooden doors", CARDS["south"], "50% 50%", "The Entrance")))

# 3: pool arch | outdoors stack
leaves.append((
    full("p08", "The Pool", "Through the arch to the pool", "", "50% 50%", "The Pool"),
    '<div class="pg stack" data-sec="Outdoors">' + img("p10", "The pool and terrace", "50% 50%", "s1") + img("p01", "The house and garden", "50% 50%", "s2")
    + '<div class="sb"><span class="lbl">Outdoors</span><h3>Pool, olive trees and a pergola</h3><p>A pool with a surrounding terrace, shaded by olive trees as old as the house, and a pergola seating area with bougainvillea climbing the stone. Parking is open and covered.</p></div>' + folio(7) + '</div>'))

# 4: lounge-diner | living stack... (front = page 8, back = page 9)
leaves.append((
    full("p20", "The Lounge-Diner", "Exposed stone, beams and village views", CARDS["here"], "50% 50%", "The Lounge-Diner"),
    full("p21", "Living", "A room for slow mornings and long evenings", "", "50% 50%", "Living")))

# 5: kitchen | bedrooms (front = page 10, back = page 11)
leaves.append((
    full("p12", "The Kitchen", "Beams, stone and a pantry next door", CARDS["school"], "50% 50%", "The Kitchen"),
    '<div class="pg stack" data-sec="Bedrooms">' + img("p15", "A bedroom with stone walls", "50% 50%", "s1") + img("p16", "A bedroom with a carved bed", "50% 50%", "s2")
    + '<div class="sb"><span class="lbl">Bedrooms</span><h3>Four bedrooms on their own levels</h3><p>The master bedroom and a second bedroom with a bathroom are on the lower floor, away from the living space; two more bedrooms, one split-level, share a bathroom above the lounge.</p></div>' + folio(11) + '</div>'))

# 6: stone & timber | details (front = page 12, back = page 13)
leaves.append((
    full("p07", "Stone &amp; Timber", "Hand-worked walls, exposed beams", CARDS["safe"], "50% 50%", "Stone &amp; Timber"),
    '<div class="pg stack" data-sec="Details">' + img("p25", "A stone window surround with a timber lintel", "50% 50%", "s1") + img("p05", "The old well niche", "50% 50%", "s2")
    + '<div class="sb"><span class="lbl">Details</span><h3>Every wall has a story</h3><p>Hand-cut window surrounds with timber lintels, original stonework and old wooden doors sit beside more contemporary finishes and fittings.</p></div>' + folio(13) + '</div>'))

# 7: location | key facts (front = page 14, back = page 15)
leaves.append((
    '<div class="pg txt" data-sec="The Location"><div class="in"><span class="lbl">The Location</span><h2>Village life, the coast close by</h2><span class="rule"></span>'
    '<p>Calvià is one of the quieter, more authentic corners of the municipality: a proper Mallorcan village with narrow streets, a working centre, local bars and restaurants.</p>'
    '<p>The house sits on the outer edge, elevated above it, with views over the rooftops towards Santa Ponsa and the sea. The beaches, marinas and golf courses of Santa Ponsa, Port Adriano and Puerto Portals are within easy reach.</p>'
    '<dl class="glance"><dt>Village centre</dt><dd>Close by</dd><dt>Schools and shops</dt><dd>Close by</dd><dt>Santa Ponsa, Port Adriano</dt><dd>Short drive</dd><dt>Palma and the airport</dt><dd>Straightforward drive</dd></dl></div>' + folio(14) + '</div>',
    '<div class="pg txt facts" data-sec="Key Facts"><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>\n<span class="rule"></span>'
    f'<table><tr><th>Reference</th><td>{REF}</td></tr><tr><th>Price</th><td>€1,350,000</td></tr>'
    '<tr><th>Type</th><td>Detached stone house, 1880s</td></tr><tr><th>Bedrooms</th><td>4</td></tr><tr><th>Bathrooms</th><td>2</td></tr>'
    '<tr><th>Built</th><td>224 m²</td></tr><tr><th>Plot</th><td>564 m²</td></tr><tr><th>Parking</th><td>Open and covered</td></tr><tr><th>Energy rating</th><td>Pending</td></tr></table>'
    '<ul class="chips"><li>Four levels</li><li>Exposed stone and beams</li><li>Private pool</li><li>Olive-shaded terrace</li><li>Pergola seating area</li>'
    '<li>South-facing elevated plot</li><li>Views towards Santa Ponsa</li><li>Off-street parking</li></ul>'
    '<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without contractual obligation. Details may change or be withdrawn without notice; please verify independently. The parking is not recorded in the nota registral. Agency commission is included in the price. Transfer tax (ITP) 8% to 13%, plus notary and registry fees ≈ 0.8% and legal fees ≈ 1%.</p></div>' + folio(15) + '</div>'))

# 8: viewing | back cover (front = page 16)
leaves.append((
    f'<div class="pg viewing" data-sec="Arrange a Viewing">{img("p10", "The pool and terrace")}<div class="vw-shade"></div>' + CARDS["buy"]
    + '<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the house</h2><span class="rule"></span><p>Our multilingual team will show you the house and its views at a time that suits you.</p>\n'
    f'<div class="cta"><a href="{WA}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>\n'
    '<a href="tel:+34971692434" class="btn">Call +34 971 692 434</a>\n'
    f'<a href="mailto:info@imperial-properties.com?subject={REF}%20%E2%80%93%20viewing%20request" class="btn">info@imperial-properties.com</a>'
    f'<a href="{LISTING}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a></div></div>' + folio(16, True) + '</div>',
    '<div class="pg bcover"><div class="bk-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>\n'
    '<span class="est">Since 1985 · A family business</span><span class="rule"></span>\n'
    '<div class="offices"><div><span class="lbl gold">Santa Ponsa · Main office</span><p>Avinguda del Rei Jaume I, 111, Local 5<br>07180 Santa Ponça, Illes Balears</p></div>\n'
    '<div><span class="lbl gold">Portals Nous · Marina office</span><p>Ctra. Andratx, 35<br>07181 Portals Nous, Illes Balears</p></div></div>\n'
    '<p class="phones">+34 971 692 434 Spain · +44 208 089 7182 UK<br>+46 812 400 455 Sweden · +1 646 980 4180 USA</p>\n'
    '<p class="web"><a href="https://www.imperial-properties.com" target="_blank" rel="noopener">imperial-properties.com</a> · <a href="mailto:info@imperial-properties.com">info@imperial-properties.com</a></p>\n'
    '<p class="langs">English · Español · Deutsch · Français · Svenska · Русский · Cymraeg</p>\n'
    '<p class="regs">Imperial Properties Inmobiliaria CB · GOIBE724294/2024 · Members of ABINI &amp; API</p></div></div>'))




def main(photos):
    t = open("brochures/ip2-10886.html", encoding="utf-8").read()
    keys = ["p01", "p02", "p04", "p05", "p06", "p07", "p08", "p10", "p12", "p15", "p16", "p20", "p21", "p23", "p25"]
    data = {k: webp(f"{photos}/{k}.jpg", 1500, 76) for k in keys}
    splash = webp(f"{photos}/p04.jpg", 900, 55)
    t = re.sub(r'<script id="imgdata" type="application/json">.*?</script>',
               lambda m: '<script id="imgdata" type="application/json">' + json.dumps(data) + "</script>", t, flags=re.S)
    t = re.sub(r"<title>.*?</title>", f"<title>Stone House · Calvià Village · {REF} · Imperial Properties</title>", t, count=1)
    t = re.sub(r'<div class="splash" id="splash" style="background-image:url\([^)]*\)">.*?</div></div>',
               lambda m: f'<div class="splash" id="splash" style="background-image:url({splash})"><div class="sp-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>'
                         '<span class="sp-t">Stone House<em>Calvià Village</em></span><span class="sp-l">Opening the brochure</span><i class="sp-bar"></i></div></div>',
               t, count=1, flags=re.S)
    body = "".join(f'<div class="leaf" data-i="{i}"><div class="face front">{f}</div><div class="face back">{b}</div></div>' for i, (f, b) in enumerate(leaves))
    a = t.index('<div class="shadow l"></div><div class="shadow r"></div>') + len('<div class="shadow l"></div><div class="shadow r"></div>')
    z = t.index("\n    </div>\n  </div>\n</main>")
    t = t[:a] + "\n      " + body + t[z:]
    t = t.replace("<b>IP2-10886</b> · Nova Santa Ponsa", f"<b>{REF}</b> · Calvià Village")
    t = re.sub(r'(<a class="enq" href=")[^"]*', lambda m: m.group(1) + WA, t)
    t = t.replace("</style>", "/* phone: no dimming layer on page turns */\nbody.single .face::before{display:none!important}\n</style>", 1)
    open("brochures/ip2-10926.html", "w", encoding="utf-8").write(t)
    print("written", len(t))


main(sys.argv[1])
