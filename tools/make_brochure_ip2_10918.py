"""Build brochures/ip2-10918.html (Seafront Apartment, El Toro) from the IP2-10886 flipbook.

    python3 tools/make_brochure_ip2_10918.py <photo folder with p01.jpg .. p17.jpg>

Keeps the template's style sheet, fonts, logo and page-turn script, replaces the pages, the
photos and the wording. The page turn is the original 3D flip; on phones only the dimming layer is removed.
"""
import base64, io, json, re, sys
from PIL import Image

sys.path.insert(0, __file__.rsplit("/", 1)[0])

REF = "IP2-10918"
LISTING = "https://www.imperial-properties.com/en/IP2-10918-apartment-calvia-mallorca-01A24D"
WA = "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP2-10918%20in%20El%20Toro."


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
    "south": '<aside class="card card-tl"><span class="lbl gold">El Toro</span><b class="c-big">Port Adriano</b><p>Marina, restaurants and shops a short walk away, El Toro beach just below, and Santa Ponsa, Puerto Portals and Palma within easy reach.</p><a class="more" href="https://www.imperial-properties.com/en/blog/" target="_blank" rel="noopener">Explore the south-west →</a></aside>',
    "here": '<aside class="card card-tl"><span class="lbl gold">Getting here</span><b class="c-big">≈ 2 h</b><p>from London, Paris, Frankfurt and Zürich. Palma and its airport are within easy reach of the apartment.</p></aside>',
    "safe": '<aside class="card card-tl"><span class="lbl gold">Safety &amp; stability</span><b class="c-big">27th</b><p>of 163 countries: Spain&#x27;s place in the 2026 Global Peace Index, ahead of the UK and the US. An EU and euro member, with title protected by the public Land Registry.</p><span class="c-src">Institute for Economics &amp; Peace, 2026</span></aside>',
    "school": '<aside class="card card-tl"><span class="lbl gold">Family &amp; education</span><b class="c-big">19</b><p>international schools on the island, several close to the south-west, teaching British, IB, German, French and Swedish curricula.</p><a class="more" href="https://www.imperial-properties.com/en/blog/international-schools-in-mallorca-2026-the-complete-family-guide-1" target="_blank" rel="noopener">International schools guide →</a></aside>',
    "buy": '<aside class="card card-tl"><span class="lbl gold">Buying with confidence</span><b class="c-big">Open to all</b><p>No restrictions on foreign buyers. Title is recorded at the Land Registry, and we introduce trusted legal and tax advisers.</p><a class="more" href="https://www.imperial-properties.com/en/blog/balearic-government-non-resident-property-restrictions" target="_blank" rel="noopener">Non-resident buyers: the facts →</a></aside>',
}

TOC = [("The Apartment", 2), ("Port Adriano", 3), ("The Film", 5), ("The Terrace", 6), ("The Bay", 7), ("Living", 9), ("The Bedroom", 10),
       ("The View", 11), ("The Kitchen", 13), ("The Location", 14), ("Key Facts", 15), ("Arrange a Viewing", 16)]
VIMEO = "1255763646"  # the film on the listing page

leaves = []

# 0: cover | contents
leaves.append((
    f'<div class="pg cover">{img("p10", "El Toro beach and the clear sea below the apartment")}<div class="cv-shade"></div>'
    '<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>'
    '<div class="cv-bot"><span class="lbl gold">For sale · El Toro · Mallorca</span><h1>Seafront Apartment<br><em>Port Adriano</em></h1><span class="rule"></span>'
    f'<span class="ref">{REF} · Two bedrooms · Terrace · Open sea views</span></div></div>',
    '<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>Wake up to Port Adriano</h2><span class="rule"></span><ol>'
    + "".join(f'<li data-go="{p}"><span>{t.replace("&", "&amp;")}</span><i></i><b>{p:02d}</b></li>' for t, p in TOC)
    + '</ol><p class="small">Tap a chapter to go straight there.</p></div>' + folio(1) + '</div>'))

# 1: the apartment | pano left (pages 2, 3)
leaves.append((
    '<div class="pg txt" data-sec="The Apartment"><div class="in"><span class="lbl">The Apartment</span><h2>The whole marina laid out below</h2><span class="rule"></span>'
    '<p class="lead">A two-bedroom apartment on the seafront in El Toro, raised above the bay, with unobstructed views of Port Adriano.</p>'
    '<p>The living and dining area is bright, with glass sliding doors and corner windows that bring the sea inside. The doors open onto a terrace facing the marina, an easy place for breakfast or an evening drink.</p>'
    '<p>The main bedroom has its own terrace access and the same views. The second has fitted wardrobes, ideal as a guest room or home office. A lift takes you straight to the apartment.</p>'
    '<div class="figs"><div><b>2</b><span>Bedrooms</span></div><div><b>1</b><span>Bathroom</span></div><div><b>102 m²</b><span>Built</span></div><div><b>Front line</b><span>Seafront</span></div></div></div>' + folio(2) + '</div>',
    '<div class="pg full pano pano-l" data-sec="Port Adriano">' + img("p17", "") + '</div>'))

# 2: pano right | film (pages 4, 5)
leaves.append((
    '<div class="pg full pano pano-r">' + img("p17", "Port Adriano marina and the open Mediterranean") + '<div class="shade"></div>'
    '<div class="cap cap-br"><span class="lbl">Port Adriano</span><span class="ttl">The marina, the sea and the beach beyond</span></div></div>',
    f'<div class="pg full film" data-vimeo="{VIMEO}" data-sec="The Film">{img("p02", "See the apartment in motion", "50% 50%")}<div class="vbg"></div><div class="shade"></div>'
    '<div class="cap cap-bl"><span class="lbl">The Film</span><span class="ttl">See the apartment in motion</span>'
    f'<button class="vplay" data-vimeo="{VIMEO}" aria-label="Watch the film with sound"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><span>Watch with sound</span></button>'
    f'<a class="vlink" href="https://vimeo.com/{VIMEO}" target="_blank" rel="noopener">Or watch on Vimeo →</a></div></div>'))

# 3: terrace | pano left (pages 6, 7)
leaves.append((
    full("p07", "The Terrace", "Out onto the terrace, the bay below", CARDS["south"], "50% 50%", "The Terrace"),
    '<div class="pg full pano pano-l" data-sec="The Bay">' + img("p01", "") + '</div>'))

# 4: pano right | living (pages 8, 9)
leaves.append((
    '<div class="pg full pano pano-r">' + img("p01", "The terrace above the marina") + '<div class="shade"></div>'
    '<div class="cap cap-br"><span class="lbl">The Bay</span><span class="ttl">Yachts, cliffs and open water</span></div></div>',
    '<div class="pg stack" data-sec="Living">' + img("p03", "The living area with glass doors to the terrace", "50% 50%", "s1") + img("p09", "The living and dining area", "50% 50%", "s2")
    + '<div class="sb"><span class="lbl">Living</span><h3>Glass doors and corner windows</h3><p>A bright living and dining area with marble flooring and air conditioning, its sliding doors opening straight onto the terrace that faces the marina.</p></div>' + folio(9) + '</div>'))

# 5: bedroom | pano left (pages 10, 11)
leaves.append((
    full("p12", "The Bedroom", "Waking up to the sea", CARDS["here"], "50% 50%", "The Bedroom"),
    '<div class="pg full pano pano-l" data-sec="The View">' + img("p06", "") + '</div>'))

# 6: pano right | kitchen (pages 12, 13)
leaves.append((
    '<div class="pg full pano pano-r">' + img("p06", "The marina seen past the terrace rail") + '<div class="shade"></div>'
    '<div class="cap cap-br"><span class="lbl">The View</span><span class="ttl">Port Adriano from your terrace</span></div></div>',
    full("p13", "The Kitchen", "Fully fitted, with granite worktops", CARDS["safe"], "50% 50%", "The Kitchen")))

# 7: location | key facts (pages 14, 15)
leaves.append((
    '<div class="pg txt" data-sec="The Location"><div class="in"><span class="lbl">The Location</span><h2>Everything close by</h2><span class="rule"></span>'
    '<p>The apartment sits in the Ship community, right on the seafront in El Toro. Port Adriano&#x27;s restaurants, shops and marina are a short walk away, and the beach is just below.</p>'
    '<p>Front-line apartments with views like these are rarely available in this area. It would suit a couple, a second home or a permanent move to the coast. Palma and the airport are within easy reach.</p>'
    '<dl class="glance"><dt>Port Adriano marina</dt><dd>Short walk</dd><dt>Restaurants and shops</dt><dd>Short walk</dd><dt>El Toro beach</dt><dd>Just below</dd><dt>Palma and the airport</dt><dd>Easy reach</dd></dl></div>' + folio(14) + '</div>',
    '<div class="pg txt facts" data-sec="Key Facts"><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>\n<span class="rule"></span>'
    f'<table><tr><th>Reference</th><td>{REF}</td></tr><tr><th>Price</th><td>€575,000</td></tr>'
    '<tr><th>Type</th><td>Seafront apartment</td></tr><tr><th>Bedrooms</th><td>2</td></tr><tr><th>Bathrooms</th><td>1</td></tr>'
    '<tr><th>Built</th><td>102 m²</td></tr><tr><th>Community</th><td>Ship, El Toro</td></tr><tr><th>Energy rating</th><td>Pending</td></tr></table>'
    '<ul class="chips"><li>Front-line seafront</li><li>Open sea views</li><li>Overlooks Port Adriano</li><li>Terrace from living room and main bedroom</li><li>Fully fitted kitchen</li>'
    '<li>Air conditioning</li><li>Lift</li><li>Marble flooring</li></ul>'
    '<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without contractual obligation. Details may change or be withdrawn without notice; please verify independently. Agency commission is included in the price. Transfer tax (ITP) 8% to 13%, plus notary and registry fees ≈ 0.8% and legal fees ≈ 1%.</p></div>' + folio(15) + '</div>'))

# 8: viewing | back cover (page 16)
leaves.append((
    f'<div class="pg viewing" data-sec="Arrange a Viewing">{img("p02", "Port Adriano and El Toro beach")}<div class="vw-shade"></div>' + CARDS["buy"]
    + '<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the apartment</h2><span class="rule"></span><p>Our multilingual team will show you the apartment and its views at a time that suits you.</p>\n'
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
    keys = ["p01", "p02", "p03", "p06", "p07", "p09", "p10", "p12", "p13", "p17"]
    data = {k: webp(f"{photos}/{k}.jpg", 1500, 76) for k in keys}
    splash = webp(f"{photos}/p10.jpg", 900, 55)
    t = re.sub(r'<script id="imgdata" type="application/json">.*?</script>',
               lambda m: '<script id="imgdata" type="application/json">' + json.dumps(data) + "</script>", t, flags=re.S)
    t = re.sub(r"<title>.*?</title>", f"<title>Seafront Apartment · Port Adriano · {REF} · Imperial Properties</title>", t, count=1)
    t = re.sub(r'<div class="splash" id="splash" style="background-image:url\([^)]*\)">.*?</div></div>',
               lambda m: f'<div class="splash" id="splash" style="background-image:url({splash})"><div class="sp-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>'
                         '<span class="sp-t">Seafront Apartment<em>Port Adriano</em></span><span class="sp-l">Opening the brochure</span><i class="sp-bar"></i></div></div>',
               t, count=1, flags=re.S)
    body = "".join(f'<div class="leaf" data-i="{i}"><div class="face front">{f}</div><div class="face back">{b}</div></div>' for i, (f, b) in enumerate(leaves))
    a = t.index('<div class="shadow l"></div><div class="shadow r"></div>') + len('<div class="shadow l"></div><div class="shadow r"></div>')
    z = t.index("\n    </div>\n  </div>\n</main>")
    t = t[:a] + "\n      " + body + t[z:]
    t = t.replace("<b>IP2-10886</b> · Nova Santa Ponsa", f"<b>{REF}</b> · El Toro")
    t = re.sub(r'(<a class="enq" href=")[^"]*', lambda m: m.group(1) + WA, t)
    t = t.replace("</style>", "/* phone: no dimming layer on page turns */\nbody.single .face::before{display:none!important}\n</style>", 1)
    open("brochures/ip2-10918.html", "w", encoding="utf-8").write(t)
    print("written", len(t))


main(sys.argv[1])
