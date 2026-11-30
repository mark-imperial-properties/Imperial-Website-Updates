"""IP2-10322 — frontline villa, Sol de Mallorca. Property spec for the flipbook generator."""
import os, sys
ROOTD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOTD, "engine"))
from lib import *

def build(offmarket=False, prepared_for=None, sections=("area", "island", "access", "safety", "family", "market", "buying")):
    P = {
        "ref": "IP2-10322", "place": "Sol de Mallorca", "src_dir": os.path.join(ROOTD, "src_10322"),
        "url": "https://www.imperial-properties.com/en/IP2-10322-villa-sol-de-mallorca-calvia-006449",
        "whatsapp": "https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20IP2-10322%20in%20Sol%20de%20Mallorca.",
        "phone": "+34 971 692 434", "tel": "+34971692434", "email": "info@imperial-properties.com",
        "offmarket": offmarket, "airport_time_words": "under 30 minutes away", "area_big": "Sol de Mallorca",
        "quote": "Frontline, direct sea access, newly built to the highest specification: the impossible to find in Sol de Mallorca.",
        "quote_bg": "p04", "cover_key": "p24", "splash_title": ("Frontline Villa", "Sol de Mallorca"),
    }
    P["doc_title"] = (f"Private & Confidential · {P['ref']} · Imperial Properties" if offmarket
                      else f"Frontline Villa · Sol de Mallorca · {P['ref']} · Imperial Properties")
    kicker = "Private & Confidential · Off-Market" if offmarket else "Exclusive · Sol de Mallorca · Calvià"
    pf = f'<span class="pf">Prepared for {E(prepared_for)}</span>' if prepared_for else ""
    C = lambda k, where="tr": (CARDS[k](P).replace("card-tr", f"card-{where}") if k in sections else "")

    pages = []
    pages.append(f'''<div class="pg cover">{img("p24", pos="62% 50%", alt="The pool above the sea")}<div class="cv-shade"></div>
<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>
<div class="cv-bot"><span class="lbl gold">{E(kicker)}</span><h1>Frontline Villa<br><em>Sol de Mallorca</em></h1><span class="rule"></span>
<span class="ref">{P["ref"]} · Five bedrooms · Direct sea access</span>{pf}</div></div>''')
    pages.append(f'''<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>Sol de Mallorca</h2>
<span class="rule"></span><ol>%%TOC%%</ol><p class="small">Tap a chapter to go straight there.</p></div>{folio()}</div>''')
    pages.append(text_page("The Villa", "Frontline to the Mediterranean", [
        "Offered exclusively by Imperial Properties, this villa sits on the front line in the prestigious area of Sol de "
        "Mallorca, with five bedrooms and seven bathrooms.",
        "Built and finished to the highest specification in 2024, it brings together what is almost impossible to find "
        "here: a frontline position, direct access to the sea, top quality and a newly built home."],
        extra=figures([("5", "Bedrooms"), ("7", "Bathrooms"), ("1,014 m²", "Built"), ("2,142 m²", "Plot")]),
        lead="A newly built frontline villa with direct access to the sea and breathtaking views of the coastline.",
        section="The Villa"))
    pages += pano("p04", "The Setting", "On the water's edge", section="The Setting", extra=C("area", "tl"))
    pages[-1] = pages[-1].replace('<div class="shade"></div>', C("island") + '<div class="shade"></div>', 1)
    pages.append(text_page("Outdoors", "Terraces over the sea", [
        "Outdoor living is a delight, with several terraces, all with outstanding sea views, and a swimming pool "
        "overlooking the open water, perfect for relaxing or entertaining.",
        "A sea platform gives direct access to the Mediterranean, right at the new owners' doorstep. Below the pool "
        "is a separate apartment with its own wonderful views."],
        extra=figures([("113 m²", "Terraces"), ("67.5 m²", "Pool surface"), ("Direct", "Sea access")])
              + ticks(["Sea platform with direct access to the water", "Pool overlooking the open sea",
                       "Separate apartment below the pool"]),
        section="Outdoors"))
    pages.append(film_page("p01", 935461144, "The Film", "See the villa in motion", "38 seconds", pos="40% 50%"))
    pages.append(full("p06", "Living", "Open-plan living and dining", pos="45% 50%", section="Living", extra=C("access", "tl")))
    pages.append(stack_page("Living", "Light, stone and timber",
        "Floor-to-ceiling glazing frames the sea from the living spaces, with air conditioning, underfloor heating "
        "and a fireplace for comfort in every season.", "p07", "p08"))
    pages.append(full("p09", "Living", "Every room faces the sea", pos="40% 50%", extra=C("safety", "tl")))
    pages.append(text_page("Details", "Every detail considered", [
        "A lift serves all three floors, and the integrated garage has space for more than six cars, along with ample "
        "storage. Two kitchens and two living rooms give the house real flexibility."],
        extra=figures([("6+", "Garage spaces"), ("2", "Kitchens"), ("2", "Living rooms")])
              + pair(inset("p11", "Kitchen"), inset("p12", "Kitchen island"))))
    pages.append(full("p13", "Bedrooms", "Sleeping above the sea", pos="40% 50%", section="Bedrooms", extra=C("family", "tl")))
    pages.append(grid_page("Bedrooms", "Five bedrooms, seven bathrooms",
        [("p15", "Principal suite"), ("p16", "En-suite bathroom"), ("p18", "Bedroom with sea views")]))
    pages.append(full("p10", "Living", "Sea views from the lounge", pos="45% 50%", extra=C("market", "tl")))
    pages.append(plan_page([("p27", "Plan 1"), ("p28", "Plan 2")], heading="The layout", section="Floor Plans"))
    pages.append(plan_page([("p29", "Plan 3")], label="Floor Plans", heading="Licensed areas", section=None,
        extra=kv([("Lower floor", "430 m²"), ("Ground floor", "288 m²"), ("Upper floor", "261 m²"),
                  ("Annexe", "34 m²"), ("Total", "1,014 m²"), ("Pool surface", "67.5 m²")])))
    feats = ["Frontline / oceanfront", "Direct sea access", "Sea platform", "Sea & mountain views", "Private swimming pool",
             "Air conditioning", "Underfloor heating", "Fireplace", "Elevator / lift", "Garage for 6+ cars", "Storage", "Separate apartment"]
    facts = [("Reference", P["ref"]), ("Price", "On request"), ("Bedrooms", "5"), ("Bathrooms", "7"), ("Built", "1,014 m²"),
             ("Plot", "2,142 m²"), ("Terraces", "3 · 113 m²"), ("Living rooms / kitchens", "2 / 2"), ("Built in", "2024"),
             ("Energy rating", "Pending")]
    rows = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in facts)
    chips = "".join(f"<li>{E(f)}</li>" for f in feats)
    pages.append(f'''<div class="pg txt facts"{sec("Key Facts")}><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>
<span class="rule"></span><table>{rows}</table><ul class="chips">{chips}</ul>
<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without
contractual obligation. Details may be subject to errors, changes or withdrawal without notice; interested parties should verify all
information independently. The agency commission is included in the price. Purchase taxes, notary, registry and legal fees apply.</p></div>{folio()}</div>''')
    online = "" if offmarket else f'<a href="{P["url"]}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a>'
    intro = ("This property is offered privately. Please treat these details as confidential." if offmarket
             else "Our multilingual team will show you the villa at a time that suits you.")
    pages.append(f'''<div class="pg viewing"{sec("Arrange a Viewing")}>{img("p24", pos="62% 50%", alt="The villa")}<div class="vw-shade"></div>
{C("buying", "tl")}<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the villa</h2><span class="rule"></span><p>{intro}</p>
<div class="cta"><a href="{P["whatsapp"]}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>
<a href="tel:{P["tel"]}" class="btn">Call {P["phone"]}</a>
<a href="mailto:{P["email"]}?subject={P["ref"]}%20%E2%80%93%20viewing%20request" class="btn">{P["email"]}</a>{online}</div></div>{folio(True)}</div>''')
    pages.append(BACK_COVER)
    suffix = "-offmarket" if offmarket else ""
    assemble(P, pages, os.path.join(ROOTD, "out", f"{P['ref']}-flipbook{suffix}.html"))

if __name__ == "__main__":
    build()
