"""Imperial Properties flipbook library: page blocks, drop-in sections, assembly."""
import base64, html, io, os, re
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(ROOT, "fonts")
E = html.escape
AS_OF = "November 2026"
BLOG = "https://www.imperial-properties.com/en/blog/"

# ------------------------------------------------------------------ primitives
def img(key, cls="", pos=None, alt=""):
    style = f' style="background-position:{pos}"' if pos else ""
    return f'<i class="img i-{key} {cls}" data-k="{key}" role="img" aria-label="{E(alt)}"{style}></i>'

def caption(label, title, where="bl"):
    return f'<div class="cap cap-{where}"><span class="lbl">{E(label)}</span><span class="ttl">{E(title)}</span></div>'

def sec(title):  # marks a page as the start of a contents entry
    return f' data-sec="{E(title)}"'

def folio(dark=False):
    return f'<div class="folio{" dk" if dark else ""}"><span>%%N%%</span><span>%%FOLIO%%</span></div>'

def full(key, label=None, title=None, pos=None, where="bl", section=None, extra=""):
    s = sec(section) if section else ""
    if not label:
        return f'<div class="pg full"{s}>{img(key, pos=pos)}{extra}</div>'
    return f'<div class="pg full"{s}>{img(key, pos=pos, alt=title)}<div class="shade"></div>{caption(label, title, where)}{extra}</div>'

def pano(key, label=None, title=None, section=None, extra=""):
    s = sec(section) if section else ""
    l = f'<div class="pg full pano pano-l"{s}>{img(key)}{extra}</div>'
    c = f'<div class="shade"></div>{caption(label, title, "br")}' if label else ""
    r = f'<div class="pg full pano pano-r">{img(key, alt=title or "")}{c}</div>'
    return [l, r]

def text_page(label, heading, body, extra="", lead=None, section=None, fine=None, more=None):
    s = sec(section) if section else ""
    ld = f'<p class="lead">{E(lead)}</p>' if lead else ""
    paras = "".join(f"<p>{E(p)}</p>" for p in body)
    tail = ""
    if more or fine:
        m = f'<a class="more" href="{more[1]}" target="_blank" rel="noopener">{E(more[0])} →</a>' if more else ""
        f = f'<p class="src">{E(fine)}</p>' if fine else ""
        tail = f'<div class="tail">{m}{f}</div>'
    return (f'<div class="pg txt"{s}><div class="in"><span class="lbl">{E(label)}</span><h2>{E(heading)}</h2>'
            f'<span class="rule"></span>{ld}{paras}{extra}{tail}</div>{folio()}</div>')

def inset(key, cap=None, pos=None):
    c = f'<figcaption>{E(cap)}</figcaption>' if cap else ""
    return f'<figure class="inset">{img(key, pos=pos, alt=cap or "")}{c}</figure>'

def pair(a, b):
    return f'<div class="pair">{a}{b}</div>'

def grid_page(label, heading, items, section=None):
    s = sec(section) if section else ""
    cells = "".join(f'<figure>{img(k, alt=c)}<figcaption>{E(c)}</figcaption></figure>' for k, c in items)
    return (f'<div class="pg grid"{s}><div class="gh"><span class="lbl">{E(label)}</span><h3>{E(heading)}</h3></div>'
            f'<div class="g4">{cells}</div>{folio()}</div>')

def stack_page(label, heading, body, a, b, section=None):
    s = sec(section) if section else ""
    return (f'<div class="pg stack"{s}>{img(a, "s1")}{img(b, "s2")}<div class="sb"><span class="lbl">{E(label)}</span>'
            f'<h3>{E(heading)}</h3><p>{E(body)}</p></div>{folio()}</div>')

def figures(items):
    return '<div class="figs">' + "".join(f'<div><b>{v}</b><span>{E(k)}</span></div>' for v, k in items) + "</div>"

def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{E(i)}</li>" for i in items) + "</ul>"

def kv(rows, cls="glance"):
    return f'<dl class="{cls}">' + "".join(f"<dt>{E(k)}</dt><dd>{E(v)}</dd>" for k, v in rows) + "</dl>"

def stat_page(label, heading, stats, note=None, section=None, bg=None, extra=""):
    """Dark infographic page. stats: [(big, caption)]"""
    s = sec(section) if section else ""
    b = f'{img(bg)}<div class="st-shade"></div>' if bg else ""
    cells = "".join(f'<div><b>{v}</b><span>{E(k)}</span></div>' for v, k in stats)
    n = f'<p class="st-note">{E(note)}</p>' if note else ""
    return (f'<div class="pg stat"{s}>{b}<div class="st-in"><span class="lbl gold">{E(label)}</span><h2>{E(heading)}</h2>'
            f'<span class="rule"></span><div class="st-grid">{cells}</div>{extra}{n}</div>{folio(True)}</div>')

def bars(rows, title, note):
    """Horizontal ranking bars (lower rank = better). rows: [(name, rank, highlight)]"""
    mx = max(r for _, r, _ in rows)
    out = "".join(
        f'<div class="bar-r{" hi" if h else ""}"><span>{E(n)}</span><i style="--w:{max(6, 100 - (r - 1) / mx * 100):.0f}%"></i><b>{r}</b></div>'
        for n, r, h in rows)
    return f'<div class="bars"><span class="lbl gold">{E(title)}</span>{out}<p class="st-note">{E(note)}</p></div>'

def quote_page(text, by=None, bg=None):
    b = f'{img(bg)}<div class="st-shade"></div>' if bg else ""
    w = f'<span class="lbl gold">{E(by)}</span>' if by else ""
    return f'<div class="pg stat quote">{b}<div class="q-in"><span class="qm">“</span><p class="q">{E(text)}</p>{w}</div>{folio(True)}</div>'

def standouts_page(items, heading="Why this home", label="Standout points", bg=None, section=None):
    s = sec(section) if section else ""
    b = f'{img(bg)}<div class="st-shade"></div>' if bg else ""
    lis = "".join(f'<li><b>{i+1:02d}</b><span>{E(t)}</span></li>' for i, t in enumerate(items))
    return (f'<div class="pg stat"{s}>{b}<div class="st-in"><span class="lbl gold">{E(label)}</span><h2>{E(heading)}</h2>'
            f'<span class="rule"></span><ol class="stand">{lis}</ol></div>{folio(True)}</div>')


def film_page(poster, vimeo_id, label="The Film", title="See it in motion", duration=None, pos=None, section="The Film"):
    """Poster + muted looping Vimeo background video that starts when the page is open; button opens player with sound."""
    s = sec(section) if section else ""
    d = f'<span class="vdur">{E(duration)}</span>' if duration else ""
    return (f'<div class="pg full film" data-vimeo="{vimeo_id}"{s}>{img(poster, pos=pos, alt=title)}<div class="vbg"></div><div class="shade"></div>'
            f'<div class="cap cap-bl"><span class="lbl">{E(label)}</span><span class="ttl">{E(title)}</span>{d}'
            f'<button class="vplay" data-vimeo="{vimeo_id}" aria-label="Watch the film with sound">'
            f'<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><span>Watch with sound</span></button>'
            f'<a class="vlink" href="https://vimeo.com/{vimeo_id}" target="_blank" rel="noopener">Or watch on Vimeo →</a></div></div>')

def tour_page(poster, model_id, label="The 3D Tour", title="Walk through the home", note="Matterport · every room in 3D",
              pos=None, section="3D Tour"):
    """Matterport virtual tour: poster photo; the button opens the tour over the book (needs internet)."""
    s = sec(section) if section else ""
    url = f"https://my.matterport.com/show/?m={model_id}&play=1&qs=1"
    return (f'<div class="pg full tour"{s}>{img(poster, pos=pos, alt=title)}<div class="shade"></div>'
            f'<div class="cap cap-bl"><span class="lbl">{E(label)}</span><span class="ttl">{E(title)}</span>'
            f'<span class="vdur">{E(note)}</span>'
            f'<button class="vplay" data-tour="{E(url)}" aria-label="Open the 3D tour">'
            f'<svg viewBox="0 0 24 24"><path d="M12 2 3 7v10l9 5 9-5V7zm0 2.3 6.6 3.7L12 11.7 5.4 8zM5 9.7l6 3.4v6.6l-6-3.4zm8 10V13.1l6-3.4v6.6z"/></svg>'
            f'<span>Start the 3D tour</span></button>'
            f'<a class="vlink" href="https://my.matterport.com/show/?m={model_id}" target="_blank" rel="noopener">Or open it in a new tab →</a></div></div>')

def plan_page(keys_caps, label="Floor Plans", heading="The layout", section="Floor Plans", extra=""):
    s = sec(section) if section else ""
    cells = "".join(f'<figure>{img(k, "plan", alt=c)}<figcaption>{E(c)}</figcaption></figure>' for k, c in keys_caps)
    return (f'<div class="pg txt plans"{s}><div class="in"><span class="lbl">{E(label)}</span><h2>{E(heading)}</h2>'
            f'<span class="rule"></span><div class="plist">{cells}</div>{extra}</div>{folio()}</div>')


# ------------------------------------------------------------------ PULL-OUT PANELS
# Small magazine sidebars placed on photo pages: one headline fact, a line or two, a link.
# Facts checked November 2026 (AS_OF). No third-party agency sources.

def card(label, big, text, src=None, more=None, where="tr"):
    m = f'<a class="more" href="{more[1]}" target="_blank" rel="noopener">{E(more[0])} →</a>' if more else ""
    s = f'<span class="c-src">{E(src)}</span>' if src else ""
    return (f'<aside class="card card-{where}"><span class="lbl gold">{E(label)}</span><b class="c-big">{big}</b>'
            f'<p>{E(text)}</p>{m}{s}</aside>')

CARDS = {
    "area": lambda c: card("The South West", c.get("area_big", "Port Andratx"),
        c.get("area_text", "Mallorca's established luxury coast: Port Andratx, Santa Ponsa, Port Adriano and Puerto Portals, with marinas, "
        "beach clubs, golf and leading international schools, all within easy reach of Palma."),
        more=("Explore the south-west", "https://www.imperial-properties.com/en/blog/")),
    "island": lambda c: card("Living in Mallorca", "2,756 h",
        "of sunshine a year, with mild winters, long springs and autumns, and Palma's restaurants, culture and private clinics open all year.",
        src="AEMET, Palma", more=("The climate, month by month", BLOG + "southwest-mallorca-climate-data-by-month")),
    "access": lambda c: card("Getting here", "≈ 2 h",
        f"from London, Paris, Frankfurt and Zürich. Palma airport is {c.get('airport_time_words', 'a short drive away')}, "
        "with a private-jet terminal and non-stop New York flights in summer.",
        src="Aena; United Airlines"),
    "safety": lambda c: card("Safety & stability", "27th",
        "of 163 countries: Spain's place in the 2026 Global Peace Index, ahead of the UK and the US. An EU and euro member, "
        "with title protected by the public Land Registry.",
        src="Institute for Economics & Peace, 2026"),
    "family": lambda c: card("Family & education", "19",
        "international schools on the island, several close to the south-west, teaching British, IB, German, French and Swedish curricula.",
        more=("International schools guide", BLOG + "international-schools-in-mallorca-2026-the-complete-family-guide-1")),
    "market": lambda c: card("The prime market", "€15–25k",
        "per m² for the finest homes on Mallorca's prime coast. Finished, best-in-class homes are scarce, and demand for them is international.",
        src="Imperial Properties, 2026",
        more=("Mallorca property market report", BLOG + "mallorca-property-market-report-2026-prices-trends-and-what-the-data-shows")),
    "buying": lambda c: card("Buying with confidence", "Open to all",
        "No restrictions on foreign buyers. Title is recorded at the Land Registry, and we introduce trusted legal and tax advisers.",
        more=("Non-resident buyers: the facts", BLOG + "balearic-government-non-resident-property-restrictions"), where="tl"),
}


# ------------------------------------------------------------------ assembly
PANO_W, FULL_W, SMALL_W, PLAN_W = 1600, 1200, 760, 1100

def b64img(path, w, q=66):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):  # floor plans: flatten onto white
        bg = Image.new("RGB", im.size, "white"); im = im.convert("RGBA"); bg.paste(im, mask=im.split()[3]); im = bg
    im = im.convert("RGB")
    long_side = max(im.size)
    if long_side > w:
        r = w / long_side; im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

FONT_FILES = [
    ("Cormorant Garamond", 400, "normal", "fontsource-cormorant-garamond-5.3.0/package/files/cormorant-garamond-latin-400-normal.woff2"),
    ("Cormorant Garamond", 400, "italic", "fontsource-cormorant-garamond-5.3.0/package/files/cormorant-garamond-latin-400-italic.woff2"),
    ("Cormorant Garamond", 500, "normal", "fontsource-cormorant-garamond-5.3.0/package/files/cormorant-garamond-latin-500-normal.woff2"),
    ("DM Sans", 400, "normal", "fontsource-dm-sans-5.3.0/package/files/dm-sans-latin-400-normal.woff2"),
    ("DM Sans", 500, "normal", "fontsource-dm-sans-5.3.0/package/files/dm-sans-latin-500-normal.woff2"),
    ("Inter", 500, "normal", "fontsource-inter-5.3.0/package/files/inter-latin-500-normal.woff2"),
    ("Inter", 600, "normal", "fontsource-inter-5.3.0/package/files/inter-latin-600-normal.woff2"),
]

def assemble(P, pages, out_path):
    """pages: list of HTML strings (index 0 = cover, last = back cover)."""
    # keep the count even: insert a quote/photo page before the last spread if needed
    if len(pages) % 2:
        pages.insert(-2, quote_page(P.get("quote", "A rare opportunity in one of the Mediterranean's most coveted locations."),
                                    "Imperial Properties", bg=P.get("quote_bg")))
    folio_txt = "Private & Confidential" if P.get("offmarket") else "Imperial Properties"
    # numbering + contents
    toc = []
    for i, pg in enumerate(pages):
        pages[i] = pg.replace("%%N%%", f"{i:02d}").replace("%%FOLIO%%", folio_txt)
        m = re.search(r'data-sec="([^"]+)"', pg)
        if m and 0 < i < len(pages) - 1:
            toc.append((html.unescape(m.group(1)), i))
    toc_html = "".join(f'<li data-go="{p}"><span>{E(t)}</span><i></i><b>{p:02d}</b></li>' for t, p in toc)
    pages = [p.replace("%%TOC%%", toc_html) for p in pages]

    src = P["src_dir"]
    allp = "".join(pages)
    keys = sorted(set(re.findall(r"i-(p\d\d)", allp)))
    panos = set(re.findall(r'pano-l"[^>]*><i class="img i-(p\d\d)', allp))
    fulls = set(re.findall(r'class="pg (?:full|full film|full tour|cover|viewing|stat|stat quote)"[^>]*>\s*<i class="img i-(p\d\d)', allp))
    plans = set(re.findall(r'i-(p\d\d) plan"', allp))
    imgs = {k: b64img(os.path.join(src, k + ".jpg"),
                      PLAN_W if k in plans else PANO_W if k in panos else FULL_W if k in fulls else SMALL_W,
                      q=80 if k in plans else 66) for k in keys}
    css = ""
    import json as _json
    img_json = _json.dumps(imgs, separators=(",", ":"))
    fonts = "\n".join(
        f"@font-face{{font-family:'{f}';font-weight:{w};font-style:{s};font-display:swap;"
        f"src:url(data:font/woff2;base64,{base64.b64encode(open(os.path.join(FONTS, p), 'rb').read()).decode()}) format('woff2')}}"
        for f, w, s, p in FONT_FILES)
    svg = open(os.path.join(ROOT, "src", "logo.svg")).read()
    inner = re.sub(r'fill="(black|#2B2A29)"', 'fill="currentColor"', re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1))
    logo = f'<svg width="0" height="0" style="position:absolute"><symbol id="ip-logo" viewBox="0 0 126685 17300">{inner}</symbol></svg>'
    leaves = "".join(f'<div class="leaf" data-i="{i}"><div class="face front">{pages[2*i]}</div>'
                     f'<div class="face back">{pages[2*i+1]}</div></div>' for i in range(len(pages) // 2))
    ck = P.get("cover_key") or (re.search(r'class="pg cover">\s*<i class="img i-(p\d\d)', allp) or [None, keys[0]])[1]
    t1, t2 = P.get("splash_title", ("", ""))
    splash = (f'<div class="splash" id="splash" style="background-image:url({b64img(os.path.join(src, ck + ".jpg"), 640, 45)})">'
              f'<div class="sp-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>'
              f'<span class="sp-t">{E(t1)}<em>{E(t2)}</em></span><span class="sp-l">Opening the brochure</span><i class="sp-bar"></i></div></div>')
    tpl = open(os.path.join(ROOT, "template.html")).read()
    brand = (f'<b>{E(P["ref"])}</b> · ' + ("Private &amp; Confidential" if P.get("offmarket") else E(P["place"])))
    out = (tpl.replace("/*FONTS*/", fonts).replace("/*IMAGES*/", css).replace("<!--LOGO-->", logo)
              .replace("<!--LEAVES-->", leaves).replace("%%TITLE%%", E(P["doc_title"]))
              .replace("%%BRAND%%", brand).replace("%%WA%%", P["whatsapp"])
              .replace("<!--SPLASH-->", splash)
              .replace("<!--IMGDATA-->", f'<script id="imgdata" type="application/json">{img_json}</script>'))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w").write(out)
    print(out_path, f"{os.path.getsize(out_path)/1e6:.1f} MB,", len(pages), "pages,", len(keys), "photos")

BACK_COVER = '''<div class="pg bcover"><div class="bk-in"><svg class="logo" viewBox="0 0 126685 17300"><use href="#ip-logo"/></svg>
<span class="est">Since 1985 · A family business</span><span class="rule"></span>
<div class="offices"><div><span class="lbl gold">Santa Ponsa · Main office</span><p>Avinguda del Rei Jaume I, 111, Local 5<br>07180 Santa Ponça, Illes Balears</p></div>
<div><span class="lbl gold">Portals Nous · Marina office</span><p>Ctra. Andratx, 35<br>07181 Portals Nous, Illes Balears</p></div></div>
<p class="phones">+34 971 692 434 Spain · +44 208 089 7182 UK<br>+46 812 400 455 Sweden · +1 646 980 4180 USA</p>
<p class="web"><a href="https://www.imperial-properties.com" target="_blank" rel="noopener">imperial-properties.com</a> · <a href="mailto:info@imperial-properties.com">info@imperial-properties.com</a></p>
<p class="langs">English · Español · Deutsch · Français · Svenska · Русский · Cymraeg</p>
<p class="regs">Imperial Properties Inmobiliaria CB · GOIBE724294/2024 · Members of ABINI &amp; API</p></div></div>'''
