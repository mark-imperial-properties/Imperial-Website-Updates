"""IP2-10337 — three villas, Port d'Andratx. Property spec for the flipbook generator."""
import os, sys
ROOTD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOTD, "engine"))
from lib import *

def build(offmarket=False, prepared_for=None, sections=("area", "island", "access", "safety", "family", "market", "buying")):
    P = {
        "ref": "IP2-10337", "place": "Port d'Andratx", "src_dir": os.path.join(ROOTD, "src_10337"),
        "url": "https://www.imperial-properties.com/en/IP2-10337-villa-port-d-andratx-andratx-006AF2",
        "whatsapp": "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP2-10337.",
        "phone": "+34 971 692 434", "tel": "+34971692434", "email": "info@imperial-properties.com",
        "offmarket": offmarket, "airport_time": "≈ 40 min", "airport_time_words": "about 40 minutes from the estate",
        "quote": "A unique estate of three villas sitting above Port Andratx, newly built to the highest specifications.",
        "quote_bg": "p06", "cover_key": "p01", "splash_title": ("Three Villas", "Above Port Andratx"),
        "area_img": "p06", "area_pos": "50% 40%", "area_caption": "Between the mountains and the sea",
        "area_rows": [("Palma airport", "≈ 40 min"), ("Club de Vela", "Moorings to 60 m"), ("Region", "South West Mallorca")],
    }
    P["doc_title"] = (f"Private & Confidential · {P['ref']} · Imperial Properties" if offmarket
                      else f"Three Villas Above Port Andratx · Port d'Andratx · {P['ref']} · Imperial Properties")
    kicker = "Private & Confidential · Off-Market" if offmarket else "Exclusive · Port d'Andratx · Mallorca"
    pf = f'<span class="pf">Prepared for {E(prepared_for)}</span>' if prepared_for else ""

    C = lambda k, where="tr": (CARDS[k](P).replace("card-tr", f"card-{where}") if k in sections else "")
    pages = []
    # cover — photo 01, headline from Mark's pick list
    pages.append(f'''<div class="pg cover">{img("p01", pos="50% 50%", alt="The estate")}<div class="cv-shade"></div>
<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>
<div class="cv-bot"><span class="lbl gold">{E(kicker)}</span><h1>Three Villas<br><em>Above Port Andratx</em></h1><span class="rule"></span>
<span class="ref">{P["ref"]} · Twelve bedrooms · 3,899 m²</span>{pf}</div></div>''')
    pages.append(f'''<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>Port Andratx</h2>
<span class="rule"></span><ol>%%TOC%%</ol><p class="small">Tap a chapter to go straight there.</p></div>{folio()}</div>''')
    pages.append(text_page("The Estate", "Three villas above Port Andratx", [
        "Offered exclusively by Imperial Properties, the estate brings together an outstanding main residence, "
        "a guest house joined to it by a bridge, and a neighbouring plot with a newly completed villa.",
        "All three enjoy open views over the town, the Club de Vela and the sea beyond. Three separate but adjoining "
        "properties, built to this standard in such a location, are almost impossible to find in South West Mallorca."],
        extra=figures([("12", "Bedrooms"), ("3,899 m²", "Total plot"), ("1,856 m²", "Built (total)"), ("On request", "Price")]),
        lead="A unique estate of three villas sitting above Port Andratx, newly built to the highest specifications.",
        section="The Estate"))
    pages += pano("p01", "The Setting", "High above the port", section="The Setting", extra=C("area", "tl"))
    pages += pano("p03", "The Estate", "Clean lines, open views")
    pages += pano("p02", "Outdoors", "The sunken lounge")
    pages[-1] = pages[-1].replace('<div class="shade"></div>', C("island") + '<div class="shade"></div>', 1)
    pages.append(text_page("The Main Residence", "Built to the highest specification", [
        "The principal villa stands on a plot of 2,471 m², with 1,079 m² of constructed space and six bedrooms.",
        "Newly built, it is finished throughout with luxury materials and fittings, and its terraces open onto "
        "breathtaking views of the port, the sea and the mountains."],
        extra=figures([("6", "Bedrooms"), ("1,079 m²", "Built"), ("2,471 m²", "Plot")]) + inset("p04", "The pool terrace"),
        section="The Main Residence"))
    pages.append(film_page("p05", 939614770, "The Film", "See the estate in motion", "57 seconds", pos="55% 50%"))
    pages.append(full("p07", "Living", "Indoors and out, as one", pos="35% 50%", section="Living", extra=C("access", "tl")))
    pages.append(stack_page("Living", "Light, space and the view",
        "Wide glazing draws Mediterranean light deep into the living spaces, with air conditioning, heating "
        "and a fireplace for comfort in every season.", "p09", "p11"))
    pages.append(full("p12", pos="45% 50%", extra=C("safety", "tl")))
    pages.append(text_page("Details", "Thoughtfully made", [
        "A lift connects every level of the villa. The integral garage has a turntable for ease of use, "
        "along with electric car charging points."],
        extra=pair(inset("p15", "Covered terrace dining"), inset("p16", "Shaded terrace")) + pair(inset("p24", "Garage with turntable"), inset("p36", "Kitchen and breakfast bar"))))
    pages += pano("p13", "Wellness", "A private spa", section="Wellness")
    pages.append(text_page("Wellness", "Spa, gym and sauna", [
        "The main house has its own full spa and gym, with a sauna, a steam room and an ice chute from the ceiling.",
        "Natural light falls into the spa through a window from the swimming pool above."],
        extra=inset("p14", "Sauna and steam room")))
    pages.append(text_page("The Guest House", "Linked by a bridge", [
        "Joined to the main residence by a bridge, the 301 m² guest house has two spacious bedrooms, "
        "a cinema and a games room, ideal for family, guests and entertaining."],
        extra=figures([("2", "Bedrooms"), ("301 m²", "Built")]) + inset("p21", "Sun terrace with sea views"),
        section="The Guest House"))
    pages += pano("p19", "The Guest House", "Private cinema")
    pages.append(full("p10", "Bedrooms", "Waking to the view", pos="35% 50%", section="Bedrooms", extra=C("family", "tl")))
    pages.append(grid_page("Bedrooms", "Twelve bedrooms across three homes",
        [("p08", "Sea-view suite"), ("p23", "Bedroom"), ("p32", "Bedroom"), ("p31", "En-suite bathroom")]))
    pages.append(full("p35", pos="55% 50%", section="Interiors", extra=C("market", "tl")))
    pages.append(grid_page("Interiors", "Luxury materials and fittings",
        [("p28", "Dining and wine wall"), ("p27", "Dining"), ("p25", "Lounge"), ("p37", "Living area")]))
    pages.append(text_page("The New Villa", "A neighbouring home, now complete", [
        "For privacy and extra accommodation, the sale also includes a second, neighbouring plot of 1,428 m² "
        "with a newly completed villa of four bedrooms, which also enjoys superb sea and mountain views.",
        "Together the three properties give a large family, guests and fellow travellers room of their own."],
        extra=figures([("4", "Bedrooms"), ("1,428 m²", "Plot"), ("New", "Completed")]) + inset("p29", "Interior courtyard"),
        section="The New Villa"))
    # key facts
    feats = ["Sea views", "Mountain views", "Private swimming pool", "Spa, gym, sauna & steam room", "Cinema & games room",
             "Air conditioning", "Heating", "Fireplace", "Elevator / lift", "Garage with turntable", "EV charging points"]
    facts = [("Reference", P["ref"]), ("Price", "On request"), ("Bedrooms", "12 (6 + 2 + 4)"), ("Built (total)", "1,856 m²"),
             ("Plot (total)", "3,899 m²"), ("Main residence", "1,079 m² · plot 2,471 m²"), ("Guest house", "301 m²"),
             ("New villa", "4 bedrooms · plot 1,428 m²"), ("Energy rating", "Pending")]
    rows = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in facts)
    chips = "".join(f"<li>{E(f)}</li>" for f in feats)
    pages.append(f'''<div class="pg txt facts"{sec("Key Facts")}><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>
<span class="rule"></span><table>{rows}</table><ul class="chips">{chips}</ul>
<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without
contractual obligation. Details may be subject to errors, changes or withdrawal without notice; interested parties should verify all
information independently. The agency commission is included in the price. Purchase taxes, notary, registry and legal fees apply.</p></div>{folio()}</div>''')
    # viewing
    online = "" if offmarket else f'<a href="{P["url"]}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a>'
    intro = ("This property is offered privately. Please treat these details as confidential." if offmarket
             else "Our multilingual team will show you all three properties at a time that suits you.")
    pages.append(f'''<div class="pg viewing"{sec("Arrange a Viewing")}>{img("p16", alt="Terrace")}<div class="vw-shade"></div>
{C("buying", "tl")}<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the estate</h2><span class="rule"></span><p>{intro}</p>
<div class="cta"><a href="{P["whatsapp"]}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>
<a href="tel:{P["tel"]}" class="btn">Call {P["phone"]}</a>
<a href="mailto:{P["email"]}?subject={P["ref"]}%20%E2%80%93%20viewing%20request" class="btn">{P["email"]}</a>{online}</div></div>{folio(True)}</div>''')
    pages.append(BACK_COVER)
    suffix = "-offmarket" if offmarket else ""
    assemble(P, pages, os.path.join(ROOTD, "out", f"{P['ref']}-flipbook{suffix}.html"))

if __name__ == "__main__":
    build()
    build(offmarket=True, prepared_for="Mr & Mrs Example")
