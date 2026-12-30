"""Translate the flipbook brochures.

    python3 tools/translate_brochure.py extract
        writes build/translate/strings.json: every English string in the four brochures, once.
    python3 tools/translate_brochure.py apply <lang> [<ref>]
        reads build/translate/<lang>.json ({id: translation}) and writes
        brochures/<lang>/<ref>.html for every brochure, in that language.

What is translated: the text between tags, aria-label / alt / title attributes, the text of the
WhatsApp message and the e-mail subject, the page title, and the few display words inside the
script (Cover, Back, the film/tour overlay). Links to the property go to its page in that
language. Photos, fonts and the layout are untouched, so the translated page can use the same
files on the CDN as the English one.
"""
import html, json, os, re, sys
from urllib.parse import quote, unquote

sys.path.insert(0, os.path.dirname(__file__))
from brochure_list import BROCHURES

FILES = {"ip2-10918": "brochures/ip2-10918.html", "ip2-10926": "brochures/ip2-10926.html", "ip9-10184": "brochures/ip9-10184.html", "ip2-10337": "brochures/ip2-10337.html",
         "ip2-10322": "brochures/ip2-10322.html", "ip2-10886": "brochures/ip2-10886.html"}
OUT = "build/translate"
SITE = "https://www.imperial-properties.com"
BLOG = {"sv": "blogg"}  # the blog index is /sv/blogg, not /sv/blog

# Display words inside the script. Each is (English as written in the script, what to look for).
SCRIPT_UI = ["Cover", "Back", "Property film (muted preview)", "3D tour", "Property film", "Close",
             "Needs an internet connection", "Open in a new tab", "Open on Vimeo"]

TOKEN = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<[^>]+>|[^<]+)", re.S)
ATTR = re.compile(r'\b(aria-label|alt|title)="([^"]*)"')
HAS_WORD = re.compile(r"[^\W\d_]", re.U)  # any letter


def tokens(page):
    face = -1
    for m in TOKEN.finditer(page):
        tok = m.group(1)
        if tok.startswith("<div class=\"face"):
            face += 1
        yield tok, face


def candidates(page):
    """Yield (english text, context) for everything to translate, in page order."""
    for tok, face in tokens(page):
        if tok.startswith("<script") or tok.startswith("<style") or tok.startswith("<svg"):
            continue
        if tok.startswith("<"):
            for name, val in ATTR.findall(tok):
                v = html.unescape(val)
                if HAS_WORD.search(v):
                    yield v, f"page {face} {name} attribute"
            m = re.search(r'href="https://wa\.me/[^"?]*\?text=([^"]*)"', tok)
            if m:
                yield unquote(m.group(1)), "WhatsApp message the visitor sends"
            m = re.search(r'href="mailto:[^"?]*\?subject=([^"]*)"', tok)
            if m:
                yield unquote(m.group(1)), "e-mail subject the visitor sends"
        else:
            v = html.unescape(tok).strip()
            if v and HAS_WORD.search(v):
                yield re.sub(r"\s+", " ", v), f"page {face} text"


def extract():
    """Writes strings.json. Strings already in it keep their ids, so earlier translations stay valid."""
    path = f"{OUT}/strings.json"
    out = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
    seen = {x["en"]: x["id"] for x in out if not x.get("script")}
    n = len(out)
    for ref, p in FILES.items():
        page = open(p, encoding="utf-8").read()
        for text, ctx in candidates(page):
            if text not in seen:
                n += 1
                seen[text] = f"s{n:03d}"
                out.append({"id": seen[text], "en": text, "context": f"{ref}, {ctx}"})
    have = {x["en"] for x in out if x.get("script")}
    for w in SCRIPT_UI:
        if w not in have:
            n += 1
            out.append({"id": f"s{n:03d}", "en": w, "context": "word shown by the brochure's script (button, page counter or film overlay); keep it short", "script": True})
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "strings,", sum(len(x["en"]) for x in out), "characters")


def apply(lang, only=None):
    strings = json.load(open(f"{OUT}/strings.json", encoding="utf-8"))
    tr = json.load(open(f"{OUT}/{lang}.json", encoding="utf-8"))
    by_en = {}
    for s in strings:
        if only and s["id"] not in tr:
            continue  # translating one brochure: the other brochures' strings are not needed
        if s["id"] not in tr:
            sys.exit(f"{lang}: no translation for {s['id']} {s['en']!r}")
        by_en.setdefault(s["en"], tr[s["id"]])
    script_tr = {s["en"]: tr[s["id"]] for s in strings if s.get("script")}
    missing = set()
    for brochure in BROCHURES:
        ref = brochure["ref"]
        if only and ref != only:
            continue
        page = open(FILES[ref], encoding="utf-8").read()
        parts = []
        for m in TOKEN.finditer(page):
            tok = m.group(1)
            if tok.startswith("<script") and 'id="imgdata"' not in tok[:60]:
                tok = script_ui(tok, script_tr)
            elif tok.startswith("<style") or tok.startswith("<svg") or tok.startswith("<script"):
                pass
            elif tok.startswith("<"):
                tok = ATTR.sub(lambda a: f'{a.group(1)}="{html.escape(by_en.get(html.unescape(a.group(2)), html.unescape(a.group(2))), quote=True)}"'
                               if HAS_WORD.search(html.unescape(a.group(2))) else a.group(0), tok)
                tok = re.sub(r'(href="https://wa\.me/[^"?]*\?text=)([^"]*)"',
                             lambda a: a.group(1) + quote(by_en.get(unquote(a.group(2)), unquote(a.group(2))), safe="") + '"', tok)
                tok = re.sub(r'(href="mailto:[^"?]*\?subject=)([^"]*)"',
                             lambda a: a.group(1) + quote(by_en.get(unquote(a.group(2)), unquote(a.group(2))), safe="") + '"', tok)
                # the listing's page in this language
                tok = re.sub(rf'href="{re.escape(SITE)}/en/IP[^"]*"', f'href="{SITE}{brochure["property"][lang]}"', tok)
                tok = tok.replace(f'href="{SITE}/en/blog/"', f'href="{SITE}/{lang}/{BLOG.get(lang, "blog")}"')
                if tok.startswith("<html"):
                    tok = tok.replace('lang="en"', f'lang="{lang}"', 1)
            else:
                v = html.unescape(tok).strip()
                if v and HAS_WORD.search(v):
                    key = re.sub(r"\s+", " ", v)
                    if key not in by_en:
                        missing.add(key)
                    lead = tok[:len(tok) - len(tok.lstrip())]
                    trail = tok[len(tok.rstrip()):]
                    tok = lead + html.escape(by_en.get(key, v), quote=False) + trail
            parts.append(tok)
        out = "".join(parts)
        assert 'lang="' + lang + '"' in out[:400], "html lang not set"
        os.makedirs(f"brochures/{lang}", exist_ok=True)
        open(f"brochures/{lang}/{ref}.html", "w", encoding="utf-8", newline="").write(out)
        print("written", f"brochures/{lang}/{ref}.html", len(out))
    if missing:
        print("not in the strings list:", sorted(missing)[:10])


def script_ui(script, t):
    """Replace the display words inside the page script (and nothing else in it)."""
    def q(w):  # a translated word safe inside a JS single-quoted string
        return t[w].replace("\\", "\\\\").replace("'", "\\'")
    pairs = [
        ("cur===0?'Cover':cur===N-1?'Back'", f"cur===0?'{q('Cover')}':cur===N-1?'{q('Back')}'"),
        ("f===0?'Cover':f===L?'Back'", f"f===0?'{q('Cover')}':f===L?'{q('Back')}'"),
        ("fr.title='Property film (muted preview)'", f"fr.title='{q('Property film (muted preview)')}'"),
        ("${tour?'3D tour':'Property film'}", f"${{tour?'{q('3D tour')}':'{q('Property film')}'}}"),
        ('aria-label="Close"', f'aria-label="{html.escape(t["Close"])}"'),
        ("Needs an internet connection ·", html.escape(t["Needs an internet connection"]) + " ·"),
        ("${tour?'Open in a new tab':'Open on Vimeo'}", f"${{tour?'{q('Open in a new tab')}':'{q('Open on Vimeo')}'}}"),
    ]
    for old, new in pairs:
        if old in script:
            script = script.replace(old, new)
    return script


if __name__ == "__main__":
    {"extract": extract, "apply": lambda: apply(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)}[sys.argv[1]]()
