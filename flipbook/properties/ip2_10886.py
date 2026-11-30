"""IP2-10886 — ground-floor garden apartment, Las Adelfas, Nova Santa Ponsa. Property spec for the flipbook generator."""
import os, sys
ROOTD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOTD, "engine"))
from lib import *

MATTERPORT = "uhh1iACd6dQ"

def build(offmarket=False, prepared_for=None, sections=("area", "island", "access", "safety", "family", "buying")):
    P = {
        "ref": "IP2-10886", "place": "Nova Santa Ponsa", "src_dir": os.path.join(ROOTD, "src_10886"),
        "url": "https://www.imperial-properties.com/en/IP2-10886-apartment-nova-santa-ponsa-santa-ponsa-018C41",
        "whatsapp": "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP2-10886%20in%20Nova%20Santa%20Ponsa.",
        "phone": "+34 971 692 434", "tel": "+34971692434", "email": "info@imperial-properties.com",
        "offmarket": offmarket, "airport_time_words": "about 25 minutes away", "area_big": "Nova Santa Ponsa",
        "area_text": "A quiet residential quarter of the south-west, between three golf courses and Port Adriano, "
                     "with Santa Ponsa beach, international schools and the Ma-1 to Palma all a few minutes away.",
        "quote": "A garden at the door, pools a few steps away and Port Adriano within walking distance.",
        "quote_bg": "p16", "cover_key": "p17", "splash_title": ("Garden Apartment", "Nova Santa Ponsa"),
    }
    P["doc_title"] = (f"Private & Confidential · {P['ref']} · Imperial Properties" if offmarket
                      else f"Garden Apartment · Nova Santa Ponsa · {P['ref']} · Imperial Properties")
    kicker = "Private & Confidential · Off-Market" if offmarket else "Exclusive · Nova Santa Ponsa · Mallorca"
    pf = f'<span class="pf">Prepared for {E(prepared_for)}</span>' if prepared_for else ""
    C = lambda k, where="tr": (CARDS[k](P).replace("card-tr", f"card-{where}") if k in sections else "")

    pages = []
    # 00 cover
    pages.append(f'''<div class="pg cover">{img("p17", pos="50% 50%", alt="The garden terrace")}<div class="cv-shade"></div>
<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>
<div class="cv-bot"><span class="lbl gold">{E(kicker)}</span><h1>Garden Apartment<br><em>Nova Santa Ponsa</em></h1><span class="rule"></span>
<span class="ref">{P["ref"]} · Two bedrooms · Private garden</span>{pf}</div></div>''')
    # 01 contents
    pages.append(f'''<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>Las Adelfas</h2>
<span class="rule"></span><ol>%%TOC%%</ol><p class="small">Tap a chapter to go straight there. Some photographs have been digitally furnished to show how the rooms could look.</p></div>{folio()}</div>''')
    # 02 intro
    pages.append(text_page("The Apartment", "A garden home in Las Adelfas", [
        "Offered exclusively by Imperial Properties, this ground-floor apartment sits in Las Adelfas, one of the most "
        "sought-after gated communities in Nova Santa Ponsa, with two double bedrooms and two bathrooms.",
        "Its living room and kitchen open straight onto a private lawn, which leads on to the community gardens and pools. "
        "It is ready to move into, with scope to modernise to your own taste."],
        extra=figures([("2", "Bedrooms"), ("2", "Bathrooms"), ("92 m²", "Built"), ("€695,000", "Price")]),
        lead="Single-level living with its own lawn, a few steps from the pools and a short walk from Port Adriano.",
        section="The Apartment"))
    # 03–04 garden spread
    pages += pano("p03", "The Garden", "Your own lawn, level with the house", section="The Garden", extra=C("area", "tl"))
    # 05 outdoors
    pages.append(text_page("Outdoors", "Indoors and out, on one level", [
        "There is no step between the living room and the grass, so the garden works as an extra room through the warmer "
        "months, and children can play in view of the kitchen.",
        "Mature Mediterranean hedges give the lawn privacy. A gate leads onto the community's landscaped grounds, "
        "and from there it is a few steps to the two large swimming pools."],
        extra=figures([("27 m²", "Terraces"), ("South-west", "Orientation"), ("2", "Communal pools")])
              + inset("p25", "The community pools, Las Adelfas"),
        section="Outdoors"))
    # 06 3D tour
    pages.append(tour_page("p09", MATTERPORT, "The 3D Tour", "Walk through the apartment",
                           "Matterport · explore every room", pos="45% 50%"))
    # 07 covered terrace
    pages.append(full("p15", "Al Fresco", "Dining on the covered terrace", pos="50% 50%", extra=C("island", "tl")))
    # 08 living
    pages.append(full("p05", "Living", "A bright, generous living room", pos="40% 50%", section="Living", extra=C("access", "tl")))
    # 09 kitchen
    pages.append(stack_page("Kitchen", "Cooking with the garden in view",
        "The kitchen and dining area sit alongside the living room, with room for a proper family table and "
        "a large sofa, and the whole space looks out over the lawn.", "p07", "p10"))
    # 10 architecture
    pages.append(full("p01", "Las Adelfas", "Mediterranean colour and blue shutters", pos="50% 50%", extra=C("safety", "tl")))
    # 11 bedrooms
    pages.append(full("p19", "Bedrooms", "Two generous doubles", pos="50% 50%", section="Bedrooms", extra=C("family", "tl")))
    # 12 bedrooms & bathrooms
    pages.append(grid_page("Bedrooms & Bathrooms", "Built-in storage, garden views",
        [("p20", "Principal bedroom"), ("p22", "Second bedroom"), ("p23", "Shower room"), ("p24", "Bathroom")]))
    # 13 location
    pages.append(text_page("The Location", "Living like a local", [
        "Port Adriano, the Philippe Starck-designed marina, is a walk down the hill, with its restaurants, boat "
        "charters and diving centres. Three Santa Ponsa golf courses surround the neighbourhood, and the Mallorca "
        "Country Club offers tennis and padel close by.",
        "Baleares International College is about ten minutes away by car. The Ma-1 motorway is three minutes from "
        "the gates, putting Palma about twenty minutes away."],
        extra=kv([("Port Adriano marina", "1.2 km"), ("Santa Ponsa golf", "1.5 km"), ("Santa Ponsa beach", "2.5 km"),
                  ("Palma centre", "≈ 20 min"), ("Palma airport", "≈ 25 min")]),
        section="The Location"))
    # 14 terrace view
    pages.append(full("p13", "Outdoors", "Shade, pines and the garden", pos="50% 50%"))
    # 15 key facts
    feats = ["Ground floor", "Private lawned garden", "Covered terrace", "Direct access to communal gardens",
             "2 communal swimming pools", "Gated community", "South-west facing", "Built-in wardrobes",
             "Walk to Port Adriano", "Move-in condition"]
    facts = [("Reference", P["ref"]), ("Price", "€695,000"), ("Type", "Ground-floor apartment"), ("Bedrooms", "2 doubles"),
             ("Bathrooms", "2"), ("Built", "92 m²"), ("Terraces", "27 m²"), ("Community", "Las Adelfas, Nova Santa Ponsa"),
             ("Year built", "2005"), ("Energy rating", "Pending")]
    rows = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in facts)
    chips = "".join(f"<li>{E(f)}</li>" for f in feats)
    pages.append(f'''<div class="pg txt facts"{sec("Key Facts")}><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>
<span class="rule"></span><table>{rows}</table><ul class="chips">{chips}</ul>
<p class="fine">Some photographs have been edited to show how the apartment could look furnished differently. Imperial Properties
Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without contractual obligation. Details may
be subject to errors, changes or withdrawal without notice; interested parties should verify all information independently. The agency
commission is included in the price. Purchase taxes, notary, registry and legal fees apply.</p></div>{folio()}</div>''')
    # 16 viewing
    online = "" if offmarket else f'<a href="{P["url"]}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a>'
    intro = ("This property is offered privately. Please treat these details as confidential." if offmarket
             else "Our multilingual team will show you the apartment and the Las Adelfas grounds at a time that suits you.")
    pages.append(f'''<div class="pg viewing"{sec("Arrange a Viewing")}>{img("p02", pos="50% 50%", alt="The garden")}<div class="vw-shade"></div>
{C("buying", "tl")}<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the apartment</h2><span class="rule"></span><p>{intro}</p>
<div class="cta"><a href="{P["whatsapp"]}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>
<a href="tel:{P["tel"]}" class="btn">Call {P["phone"]}</a>
<a href="mailto:{P["email"]}?subject={P["ref"]}%20%E2%80%93%20viewing%20request" class="btn">{P["email"]}</a>{online}</div></div>{folio(True)}</div>''')
    pages.append(BACK_COVER)
    suffix = "-offmarket" if offmarket else ""
    assemble(P, pages, os.path.join(ROOTD, "out", f"{P['ref']}-flipbook{suffix}.html"))

if __name__ == "__main__":
    build()
