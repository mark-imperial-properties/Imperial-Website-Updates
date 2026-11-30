"""STARTER SPEC — copy to properties/ip2_XXXXX.py, then fill in every line marked TODO.
Photos must be in ROOT/src_XXXXX/ as p01.jpg, p02.jpg ... (engine/fetch_listing.py does this).
Run:  python3 properties/ip2_XXXXX.py     ->  out/IP2-XXXXX-flipbook.html
"""
import os, sys
ROOTD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOTD, "engine"))
from lib import *

REF = "IP2-XXXXX"                     # TODO listing reference
PLACE = "Santa Ponsa"                 # TODO area name (toolbar + cover)
VIMEO = None                          # TODO Vimeo ID (number) if the listing has a film, else None
MATTERPORT = None                     # TODO Matterport model ID (text) if it has a 3D tour, else None

# Drop "market" for homes well below prime level (€15–25k/m²).
def build(offmarket=False, prepared_for=None, sections=("area", "island", "access", "safety", "family", "market", "buying")):
    P = {
        "ref": REF, "place": PLACE, "src_dir": os.path.join(ROOTD, "src_" + REF.split("-")[1]),
        "url": "https://www.imperial-properties.com/en/TODO",            # TODO public listing URL
        "whatsapp": f"https://wa.me/34971692434?text=Hello%2C%20I%27m%20interested%20in%20{REF}.",
        "phone": "+34 971 692 434", "tel": "+34971692434", "email": "info@imperial-properties.com",
        "offmarket": offmarket,
        "airport_time_words": "about 20 minutes away",                   # TODO
        "area_big": PLACE,
        "area_text": "TODO one or two sentences about the neighbourhood.",
        "quote": "TODO one-line quote (only used if the page count is odd).",
        "quote_bg": "p02",                                                # TODO photo behind the quote page
        "cover_key": "p01",                                               # TODO = Mark's first pick unless he starred another
        "splash_title": ("TODO Headline", "TODO Place"),                  # opening-screen title (line 1, gold line 2)
    }
    P["doc_title"] = (f"Private & Confidential · {REF} · Imperial Properties" if offmarket
                      else f"{P['splash_title'][0]} · {PLACE} · {REF} · Imperial Properties")
    kicker = "Private & Confidential · Off-Market" if offmarket else f"Exclusive · {PLACE} · Mallorca"
    pf = f'<span class="pf">Prepared for {E(prepared_for)}</span>' if prepared_for else ""
    C = lambda k, where="tr": (CARDS[k](P).replace("card-tr", f"card-{where}") if k in sections else "")

    pages = []
    # 00 COVER (always first)
    pages.append(f'''<div class="pg cover">{img(P["cover_key"], pos="50% 50%", alt="TODO")}<div class="cv-shade"></div>
<div class="cv-top"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg><span class="est">Est. 1985 · Mallorca</span></div>
<div class="cv-bot"><span class="lbl gold">{E(kicker)}</span><h1>{E(P["splash_title"][0])}<br><em>{E(P["splash_title"][1])}</em></h1><span class="rule"></span>
<span class="ref">{REF} · TODO bedrooms · TODO highlight</span>{pf}</div></div>''')
    # 01 CONTENTS (filled automatically from every page that has section=...)
    pages.append(f'''<div class="pg txt toc"><div class="in"><span class="lbl">In this edition</span><h2>{E(PLACE)}</h2>
<span class="rule"></span><ol>%%TOC%%</ol><p class="small">Tap a chapter to go straight there.</p></div>{folio()}</div>''')
    # 02 INTRO
    pages.append(text_page("The Villa", "TODO heading", ["TODO paragraph 1.", "TODO paragraph 2."],
        extra=figures([("TODO", "Bedrooms"), ("TODO", "Bathrooms"), ("TODO m²", "Built"), ("TODO", "Price")]),
        lead="TODO one-line italic lead.", section="The Villa"))
    # 03–04 SPREAD (a ⤢ photo across two pages) + area panel
    pages += pano("p01", "The Setting", "TODO caption", section="The Setting", extra=C("area", "tl"))
    # FILM / 3D TOUR (only if the listing has one)
    if VIMEO:
        pages.append(film_page("p02", VIMEO, "The Film", "See it in motion", "TODO seconds"))
    if MATTERPORT:
        pages.append(tour_page("p03", MATTERPORT, "The 3D Tour", "Walk through the home"))
    # BODY — repeat photo pages + text pages in Mark's pick order; put one panel on each of 4–6 photo pages
    pages.append(full("p04", "Living", "TODO caption", section="Living", extra=C("island", "tl")))
    pages.append(stack_page("Living", "TODO heading", "TODO short paragraph.", "p05", "p06"))
    pages.append(full("p07", "Outdoors", "TODO caption", extra=C("access", "tl")))
    pages.append(full("p08", "Bedrooms", "TODO caption", section="Bedrooms", extra=C("family", "tl")))
    pages.append(grid_page("Bedrooms", "TODO heading", [("p09", "TODO"), ("p10", "TODO"), ("p11", "TODO"), ("p12", "TODO")]))
    pages.append(full("p13", "Views", "TODO caption", extra=C("safety", "tl")))
    # pages.append(plan_page([("p20", "Ground floor"), ("p21", "First floor")]))   # floor plans, if picked
    pages.append(full("p14", pos="50% 50%", extra=C("market", "tl")))
    # KEY FACTS
    feats = ["TODO feature", "TODO feature"]
    facts = [("Reference", REF), ("Price", "TODO"), ("Bedrooms", "TODO"), ("Bathrooms", "TODO"), ("Built", "TODO m²"),
             ("Plot", "TODO m²"), ("Energy rating", "TODO")]
    rows = "".join(f"<tr><th>{E(k)}</th><td>{E(v)}</td></tr>" for k, v in facts)
    chips = "".join(f"<li>{E(f)}</li>" for f in feats)
    pages.append(f'''<div class="pg txt facts"{sec("Key Facts")}><div class="in"><span class="lbl">Key Facts</span><h2>At a glance</h2>
<span class="rule"></span><table>{rows}</table><ul class="chips">{chips}</ul>
<p class="fine">Imperial Properties Inmobiliaria CB, on behalf of the vendor, provides this information for guidance only and without
contractual obligation. Details may be subject to errors, changes or withdrawal without notice; interested parties should verify all
information independently. The agency commission is included in the price. Purchase taxes, notary, registry and legal fees apply.</p></div>{folio()}</div>''')
    # VIEWING (second-last) + BACK COVER (last)
    online = "" if offmarket else f'<a href="{P["url"]}" target="_blank" rel="noopener" class="btn ghost">View the listing online</a>'
    intro = ("This property is offered privately. Please treat these details as confidential." if offmarket
             else "Our multilingual team will show you the property at a time that suits you.")
    pages.append(f'''<div class="pg viewing"{sec("Arrange a Viewing")}>{img("p02", alt="TODO")}<div class="vw-shade"></div>
{C("buying", "tl")}<div class="vw-in"><span class="lbl gold">Arrange a private viewing</span><h2>Visit the property</h2><span class="rule"></span><p>{intro}</p>
<div class="cta"><a href="{P["whatsapp"]}" target="_blank" rel="noopener" class="btn gold">WhatsApp us</a>
<a href="tel:{P["tel"]}" class="btn">Call {P["phone"]}</a>
<a href="mailto:{P["email"]}?subject={REF}%20%E2%80%93%20viewing%20request" class="btn">{P["email"]}</a>{online}</div></div>{folio(True)}</div>''')
    pages.append(BACK_COVER)
    suffix = "-offmarket" if offmarket else ""
    assemble(P, pages, os.path.join(ROOTD, "out", f"{REF}-flipbook{suffix}.html"))

if __name__ == "__main__":
    build()
