"""Add a film page to an older brochure that was built before film support.

    python3 tools/add_film_page.py brochures/ip2-10337.html <vimeo id> <poster class> <poster position> <page-3 photo class> <page-3 caption>

Ports the film style and script from IP2-10886, puts a "The Film" page right after the
contents page (a new leaf, so the two-page photo pairs further on stay paired), gives the new
leaf's back page a full-page photo, and renumbers leaves, contents, folios and links.
"""
import re, sys

path, vimeo, poster, pos, back_cls, back_cap = sys.argv[1:7]
t = open(path, encoding="utf-8").read()
ref = open("brochures/ip2-10886.html", encoding="utf-8").read()
assert "syncFilms" not in t and t.count("</style>") == 1

# --- style: the film rules from the newer brochure (not its floor-plan rules)
a = ref.index(".vbg{"); z = ref.index("@media print{.vplay,.vlink{display:none}}") + len("@media print{.vplay,.vlink{display:none}}")
css = "\n".join(l for l in ref[a:z].split("\n") if not l.startswith(".plans"))
t = t.replace("</style>", "/* film */\n" + css + "\n</style>", 1)

# --- script
def sub1(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new, 1)

film_js = ref[ref.index("/* film: muted background loop"):ref.index("/* swipe */")]
sub1("function render(){\n", "function render(){\n  if(typeof syncFilms==='function') setTimeout(syncFilms,0);\n")
sub1("  if(e.target.closest('a')) return;\n  const li=e.target", "  if(e.target.closest('a')) return;\n  const vp_=filmHit(e); if(vp_){openFilm(vp_);return}\n  const li=e.target")
sub1("/* swipe */", film_js + "/* swipe */")
sub1("vp.addEventListener('pointerdown',e=>{down=true;", "vp.addEventListener('pointerdown',e=>{ if(filmHit(e)){down=false;return} down=true;")
sub1("onLink=e.target.closest('a,[data-go]');", "onLink=e.target.closest('a,[data-go]')||filmHit(e);")
sub1("addEventListener('keydown',e=>{\n", "addEventListener('keydown',e=>{\n  if(vbox){ if(e.key==='Escape') closeFilm(); return }\n")

# --- renumber: leaves, contents, folios, links (everything from the old leaf 1 on moves by one leaf = two pages)
t = re.sub(r'<div class="leaf" data-i="(\d+)">', lambda m: f'<div class="leaf" data-i="{int(m.group(1)) + (1 if int(m.group(1)) >= 1 else 0)}">', t)
t = re.sub(r'(<li data-go="\d+"><span>[^<]*</span><i></i><b>)(\d+)(</b></li>)', lambda m: m.group(1) + f"{int(m.group(2)) + 2:02d}" + m.group(3), t)
t = re.sub(r'(<div class="folio[^"]*"><span>)(\d+)(</span>)', lambda m: m.group(1) + (f"{int(m.group(2)) + 2:02d}" if int(m.group(2)) >= 2 else m.group(2)) + m.group(3), t)
t = re.sub(r'data-go="(\d+)"', lambda m: f'data-go="{int(m.group(1)) + 2}"', t)
sub1('<ol><li data-go="4">', '<ol><li data-go="2"><span>The Film</span><i></i><b>02</b></li><li data-go="4">')

# --- the new leaf: film (page 2) and a full-page photo (page 3)
film = (f'<div class="pg full film" data-vimeo="{vimeo}" data-sec="The Film"><i class="img {poster} " role="img" aria-label="See the estate in motion" style="background-position:{pos}"></i>'
        '<div class="vbg"></div><div class="shade"></div><div class="cap cap-bl"><span class="lbl">The Film</span><span class="ttl">See the estate in motion</span>'
        f'<button class="vplay" data-vimeo="{vimeo}" aria-label="Watch the film with sound"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><span>Watch with sound</span></button>'
        f'<a class="vlink" href="https://vimeo.com/{vimeo}" target="_blank" rel="noopener">Or watch on Vimeo →</a></div></div>')
back = (f'<div class="pg full"><i class="img {back_cls} " role="img" aria-label="{back_cap}"></i><div class="shade"></div>'
        f'<div class="cap cap-bl"><span class="lbl">The Estate</span><span class="ttl">{back_cap}</span></div></div>')
leaf = f'<div class="leaf" data-i="1"><div class="face front">{film}</div><div class="face back">{back}</div></div>'
sub1('<div class="leaf" data-i="2">', leaf + '<div class="leaf" data-i="2">')
open(path, "w", encoding="utf-8").write(t)
print("done", len(t))
