"""Build brochures/ip9-10184.html (Newly Built Villa, Nova Santa Ponsa) from the IP2-10886 flipbook.

    python3 tools/make_brochure_ip9_10184.py <photo folder with p01.jpg .. p11.jpg>

Keeps the template's style sheet, fonts, logo and page-turn script, replaces the pages, the
photos and the wording. The page turn is the original 3D flip; on phones only the dimming layer is removed.
"""
import base64, io, json, re, sys
from PIL import Image

sys.path.insert(0, __file__.rsplit("/", 1)[0])

REF = "IP9-10184"
LISTING = "https://www.imperial-properties.com/en/IP9-10184-villa-nova-santa-ponsa-santa-ponsa-001799"
WA = "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP9-10184%20in%20Nova%20Santa%20Ponsa."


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
    "south": '<aside class="card card-tl"><span class="lbl gold">The South West</span><b class="c-big">Nova Santa Ponsa</b><p>A quiet residential quarter of the south-west, between three golf courses and Port Adriano, with Santa Ponsa beach, international schools and the Ma-1 to Palma all a few minutes away.</p><a class="more" href="https://www.imperial-properties.com/en/blog/" target="_blank" rel="noopener">Explore the south-west →</a></aside>',
    "here": '<aside class="card card-tl"><span class="lbl gold">Getting here</span><b class="c-big">≈ 2 h</b><p>from London, Paris, Frankfurt and Zürich. Palma airport is about 25 minutes away, with a private-jet terminal and non-stop New York flights in summer.</p><span class="c-src">Aena; United Airlines</span></aside>',
    "safe": '<aside class="card card-tl"><span class="lbl gold">Safety &amp; stability</span><b class="c-big">27th</b><p>of 163 countries: Spain&#x27;s place in the 2026 Global Peace Index, ahead of the UK and the US. An EU and euro member, with title protected by the public Land Registry.</p><span class="c-src">Institute for Economics &amp; Peace, 2026</span></aside>',
    "school": '<aside class="card card-tl"><span class="lbl gold">Family &amp; education</span><b class="c-big">19</b><p>international schools on the island, several close to the south-west, teaching British, IB, German, French and Swedish curricula.</p><a class="more" href="https://www.imperial-properties.com/en/blog/international-schools-in-mallorca-2026-the-complete-family-guide-1" target="_blank" rel="noopener">International schools guide →</a></aside>',
    "buy": '<aside class="card card-tl"><span class="lbl gold">Buying with confidence</span><b class="c-big">Open to all</b><p>No restrictions on foreign buyers. Title is recorded at the Land Registry, and we introduce trusted legal and tax advisers.</p><a class="more" href="https://www.imperial-properties.com/en/blog/balearic-government-non-resident-property-restrictions" target="_blank" rel="noopener">Non-resident buyers: the facts →</a></aside>',
}

TOC = [("The Villa", 2), ("The Interior", 3), ("The Film", 4), ("The Pool", 5), ("Living", 6), ("The Kitchen", 7), ("Outdoors", 8),
       ("Bedrooms", 9), ("Spaces & Details", 10), ("The Location", 11), ("Key Facts", 13), ("Arrange a Viewing", 14)]
VIMEO = "1248629534"  # the film on the listing page

leaves = []

# 0: cover | contents
leaves.append((
    f'<div class="pg cover">{img("p01", "The villa and its infinity pool above the bay")}<div class="cv-shade"></div>'
    '<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>'
    '<div class="cv-bot"><span class="lbl gold">Exclusive · Nova Santa Ponsa · Mallorca</span><h1>Newly Built Villa<br><em>Nova Santa Ponsa</em></h1><span class="rule"></span>'
    f'<span class="ref">{REF} · Four bedrooms · Panoramic sea views</span></div></div>',
    '<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>Sea views over Port Adriano</h2><span class="rule"></span><ol>'
    + "".join(f'<li data-go="{p}"><span>{t.replace("&", "&amp;")}</span><i></i><b>{p:02d}</b></li>' for t, p in TOC)
    + '</ol><p class="small">Tap a chapter to go straight there.</p></div>' + folio(1) + '</div>'))

# 1: the villa | the pool
leaves.append((
    '<div class="pg txt" data-sec="The Villa"><div class="in"><span class="lbl">The Villa</span><h2>Panoramic views, newly built</h2><span class="rule"></span>'
    '<p class="lead">An elevated, south-facing home above Port Adriano, looking out to the Malgrats Islands.</p>'
    '<p>Offered by Imperial Properties, this first-occupancy villa stands in one of the most prestigious residential areas of south-west Mallorca. Three levels, linked by a private lift, are wrapped in floor-to-ceiling glazing, natural stone flooring and fine parquet.</p>'
    '<p>Four bedrooms, each with sea views, a designer LEICHT kitchen, a cinema room and a gym or multifunctional room complete the interiors, with full home automation throughout.</p>'
    '<div class="figs"><div><b>4</b><span>Bedrooms</span></div><div><b>5 + 1</b><span>Bathrooms</span></div><div><b>536 m²</b><span>Built</span></div><div><b>874 m²</b><span>Plot</span></div></div></div>' + folio(2) + '</div>',
    '<div class="pg full" data-sec="The Interior">' + img("p07", "The hall and glass stair") + '<div class="shade"></div>'
    '<div class="cap cap-bl"><span class="lbl">The Interior</span><span class="ttl">Glass, light and three levels</span></div>' + CARDS["south"] + '</div>'))

# 2: the film | the pool
leaves.append((
    f'<div class="pg full film" data-vimeo="{VIMEO}" data-sec="The Film">{img("p02", "See the villa in motion", "50% 50%")}<div class="vbg"></div><div class="shade"></div>'
    '<div class="cap cap-bl"><span class="lbl">The Film</span><span class="ttl">See the villa in motion</span>'
    f'<button class="vplay" data-vimeo="{VIMEO}" aria-label="Watch the film with sound"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><span>Watch with sound</span></button>'
    f'<a class="vlink" href="https://vimeo.com/{VIMEO}" target="_blank" rel="noopener">Or watch on Vimeo →</a></div></div>',
    full("p01", "The Pool", "A saltwater infinity pool above the bay", "", "50% 50%", "The Pool")))

# 3: living | kitchen
leaves.append((
    full("p04", "Living", "Floor-to-ceiling glass and the sea beyond", CARDS["here"], "50% 50%", "Living"),
    '<div class="pg stack" data-sec="The Kitchen">' + img("p06", "The kitchen and dining area", "50% 50%", "s1") + img("p03", "The coast and sea beyond", "50% 50%", "s2")
    + '<div class="sb"><span class="lbl">The Kitchen</span><h3>A designer LEICHT kitchen</h3><p>Premium appliances by Gaggenau, Siemens and Bora sit beside an open-plan dining area, with a gas fireplace in the living space for cooler evenings.</p></div>' + folio(7) + '</div>'))

# 4: terrace | bedroom
leaves.append((
    full("p05", "Outdoors", "Dining on the terrace above the bay", CARDS["safe"], "50% 50%", "Outdoors"),
    full("p08", "Bedrooms", "A principal suite with sea views", CARDS["school"], "50% 50%", "Bedrooms")))

# 5: grid | location
leaves.append((
    '<div class="pg grid" data-sec="Spaces &amp; Details"><div class="gh"><span class="lbl">Spaces &amp; Details</span><h3>Stone, wood and natural light</h3></div><div class="g4">'
    f'<figure>{img("p09", "Bathroom")}<figcaption>Bathroom</figcaption></figure>'
    f'<figure>{img("p10", "Outdoor kitchen and dining")}<figcaption>Outdoor kitchen and dining</figcaption></figure>'
    f'<figure>{img("p11", "Open living space")}<figcaption>Open living space</figcaption></figure>'
    f'<figure>{img("p02", "The villa at sunset")}<figcaption>The villa at sunset</figcaption></figure>'
    '</div>' + folio(10) + '</div>',
    '<div class="pg txt" data-sec="The Location"><div class="in"><span class="lbl">The Location</span><h2>Close to Port Adriano</h2><span class="rule"></span>'
    '<p>The exclusive marina of Port Adriano, known for its elegant restaurants, boutiques and nautical lifestyle, is a short drive away. Several prestigious golf courses, tennis clubs, the marina of Santa Ponsa and a wide range of amenities are within easy reach.</p>'
    '<p>Palma International Airport can be reached in approximately 25 minutes.</p>'
    '<dl class="glance"><dt>Port Adriano marina</dt><dd>Short drive</dd><dt>Golf courses</dt><dd>Nearby</dd><dt>Santa Ponsa marina</dt><dd>Nearby</dd><dt>Palma airport</dt><dd>≈ 25 min</dd></dl></div>' + folio(11) + '</div>'))

# 6: coast | key facts
leaves.append((
    full("p03", "The Setting", "Towards the Malgrats Islands", "", "50% 50%"),
    '<div class="pg txt facts" data-sec="Key Facts"><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>\n<span class="rule"></span>'
    f'<table><tr><th>Reference</th><td>{REF}</td></tr><tr><th>Price</th><td>€8,800,000</td></tr><tr><th>With 10% IVA</th><td>€9,680,000</td></tr>'
    '<tr><th>Type</th><td>Newly built villa</td></tr><tr><th>Bedrooms</th><td>4</td></tr><tr><th>Bathrooms</th><td>5 + 1</td></tr>'
    '<tr><th>Built</th><td>536 m²</td></tr><tr><th>Plot</th><td>874 m²</td></tr><tr><th>Parking</th><td>3 places</td></tr><tr><th>Energy rating</th><td>Pending</td></tr></table>'
    '<ul class="chips"><li>Panoramic sea views</li><li>Saltwater infinity pool</li><li>Private lift, three floors</li><li>Cinema room</li><li>Gym / multifunctional room</li>'
    '<li>LEICHT kitchen</li><li>Underfloor heating</li><li>Photovoltaic panels</li><li>Home automation</li><li>Private garage</li></ul>'
    '<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without contractual obligation. Details may change or be withdrawn without notice; please verify independently. Agency commission is included in the price. VAT 10% and stamp duty 1.2% apply, plus notary, registry and legal fees.</p></div>' + folio(13) + '</div>'))

# 7: viewing | back cover
leaves.append((
    f'<div class="pg viewing" data-sec="Arrange a Viewing">{img("p05", "The terrace above the bay")}<div class="vw-shade"></div>' + CARDS["buy"]
    + '<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the villa</h2><span class="rule"></span><p>Our multilingual team will show you the villa and its views at a time that suits you.</p>\n'
    f'<div class="cta"><a href="{WA}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>\n'
    '<a href="tel:+34971692434" class="btn">Call +34 971 692 434</a>\n'
    f'<a href="mailto:info@imperial-properties.com?subject={REF}%20%E2%80%93%20viewing%20request" class="btn">info@imperial-properties.com</a>'
    f'<a href="{LISTING}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a></div></div>' + folio(14, True) + '</div>',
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
    # photos
    keys = ["p01", "p02", "p03", "p04", "p05", "p06", "p07", "p08", "p09", "p10", "p11"]
    data = {k: webp(f"{photos}/{k}.jpg", 1500, 76) for k in keys}
    splash = webp(f"{photos}/p01.jpg", 900, 55)
    t = re.sub(r'<script id="imgdata" type="application/json">.*?</script>',
               lambda m: '<script id="imgdata" type="application/json">' + json.dumps(data) + "</script>", t, flags=re.S)
    t = re.sub(r"<title>.*?</title>", f"<title>Newly Built Villa · Nova Santa Ponsa · {REF} · Imperial Properties</title>", t, count=1)
    t = re.sub(r'<div class="splash" id="splash" style="background-image:url\([^)]*\)">.*?</div></div>',
               lambda m: f'<div class="splash" id="splash" style="background-image:url({splash})"><div class="sp-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>'
                         '<span class="sp-t">Newly Built Villa<em>Nova Santa Ponsa</em></span><span class="sp-l">Opening the brochure</span><i class="sp-bar"></i></div></div>',
               t, count=1, flags=re.S)
    body = "".join(f'<div class="leaf" data-i="{i}"><div class="face front">{f}</div><div class="face back">{b}</div></div>' for i, (f, b) in enumerate(leaves))
    a = t.index('<div class="shadow l"></div><div class="shadow r"></div>') + len('<div class="shadow l"></div><div class="shadow r"></div>')
    z = t.index("\n    </div>\n  </div>\n</main>")
    t = t[:a] + "\n      " + body + t[z:]
    t = t.replace("<b>IP2-10886</b> · Nova Santa Ponsa", f"<b>{REF}</b> · Nova Santa Ponsa")
    t = re.sub(r'(<a class="enq" href=")[^"]*', lambda m: m.group(1) + WA, t)
    # Phone only: no full-page dimming layer during the 3D page turn (the grey flash on iPhones)
    t = t.replace("</style>", "/* phone: no dimming layer on page turns */\nbody.single .face::before{display:none!important}\n</style>", 1)
    open("brochures/ip9-10184.html", "w", encoding="utf-8").write(t)
    cov = Image.open(f"{photos}/p02.jpg").convert("RGB")
    print("written", len(t))


main(sys.argv[1])
