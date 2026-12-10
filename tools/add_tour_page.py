"""Add a Matterport 3D tour page to a brochure that has a film page but no tour support.

    python3 tools/add_tour_page.py brochures/ip2-10322.html <matterport id> <poster key> <poster position> <back key> <back caption> <at page> <title> <caption>

<at page> is the even page where the tour goes (a new leaf is inserted there, so everything
from that page on moves two pages later). Ports the tour style and the newer film/tour
overlay from IP2-10886 and renumbers leaves, contents, folios and links.
"""
import re, sys

path, mid, pk, ppos, bk, bcap, at, title, cap = sys.argv[1:10]
at = int(at); assert at % 2 == 0
t = open(path, encoding="utf-8").read()
ref = open("brochures/ip2-10886.html", encoding="utf-8").read()
assert ".vbox.tour" not in t

def sub1(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new, 1)

# style
sub1(".vbox .vf{position:relative;width:min(92vw,calc(84vh*16/9));aspect-ratio:16/9;background:#000}",
     ".vbox .vf{position:relative;width:min(92vw,calc(84vh*16/9));aspect-ratio:16/9;background:#000}\n"
     ".vbox.tour .vf{width:min(94vw,calc(84vh*16/9));max-height:84vh}\n"
     "@media (max-aspect-ratio:1/1){.vbox.tour .vf{width:94vw;height:78vh;aspect-ratio:auto}}")
# overlay that also opens tours
a = ref.index("let vbox=null;"); z = ref.index("function closeFilm")
b = t.index("let vbox=null;"); y = t.index("function closeFilm")
t = t[:b] + ref[a:z] + t[y:]

# the older click handler passed only the film id to the overlay; the newer one takes the button
if "openFilm(vp_.dataset.vimeo)" in t:
    t = t.replace("openFilm(vp_.dataset.vimeo)", "openFilm(vp_)")

# renumber from the insertion point
t = re.sub(r'<div class="leaf" data-i="(\d+)">', lambda m: f'<div class="leaf" data-i="{int(m.group(1)) + (1 if int(m.group(1)) >= at // 2 else 0)}">', t)
t = re.sub(r'(<li data-go="\d+"><span>[^<]*</span><i></i><b>)(\d+)(</b></li>)', lambda m: m.group(1) + (f"{int(m.group(2)) + 2:02d}" if int(m.group(2)) >= at else m.group(2)) + m.group(3), t)
t = re.sub(r'(<div class="folio[^"]*"><span>)(\d+)(</span>)', lambda m: m.group(1) + (f"{int(m.group(2)) + 2:02d}" if int(m.group(2)) >= at else m.group(2)) + m.group(3), t)
t = re.sub(r'data-go="(\d+)"', lambda m: f'data-go="{int(m.group(1)) + (2 if int(m.group(1)) >= at else 0)}"', t)
# contents: put the tour before the first entry on or after its page
m = next(re.finditer(rf'<li data-go="{at + 2}"', t)) if re.search(rf'<li data-go="{at + 2}"', t) else None
entry = f'<li data-go="{at}"><span>{title}</span><i></i><b>{at:02d}</b></li>'
if m: t = t[:m.start()] + entry + t[m.start():]
else:
    lis = list(re.finditer(r'<li data-go="(\d+)">', t)); nxt = next(x for x in lis if int(x.group(1)) > at); t = t[:nxt.start()] + entry + t[nxt.start():]

tour = (f'<div class="pg full tour" data-sec="{title}"><i class="img i-{pk} " data-k="{pk}" role="img" aria-label="{cap}" style="background-position:{ppos}"></i><div class="shade"></div>'
        f'<div class="cap cap-bl"><span class="lbl">The 3D Tour</span><span class="ttl">{cap}</span><span class="vdur">Matterport · explore every room</span>'
        f'<button class="vplay" data-tour="https://my.matterport.com/show/?m={mid}&amp;play=1&amp;qs=1" aria-label="Open the 3D tour"><svg viewBox="0 0 24 24"><path d="M12 2 3 7v10l9 5 9-5V7zm0 2.3 6.6 3.7L12 11.7 5.4 8zM5 9.7l6 3.4v6.6l-6-3.4zm8 10V13.1l6-3.4v6.6z"/></svg><span>Start the 3D tour</span></button>'
        f'<a class="vlink" href="https://my.matterport.com/show/?m={mid}" target="_blank" rel="noopener">Or open it in a new tab →</a></div></div>')
back = (f'<div class="pg full"><i class="img i-{bk} " data-k="{bk}" role="img" aria-label="{bcap}" style="background-position:50% 50%"></i><div class="shade"></div>'
        f'<div class="cap cap-bl"><span class="lbl">The Villa</span><span class="ttl">{bcap}</span></div></div>')
leaf = f'<div class="leaf" data-i="{at // 2}"><div class="face front">{tour}</div><div class="face back">{back}</div></div>'
sub1(f'<div class="leaf" data-i="{at // 2 + 1}">', leaf + f'<div class="leaf" data-i="{at // 2 + 1}">')
open(path, "w", encoding="utf-8").write(t)
print("done", len(t))
