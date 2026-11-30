"""Phone page-turn fix for the flipbook brochures.

    python3 tools/phone_flip_fix.py brochures/ip2-10337.html [...]

On a phone one page fills the screen, and each turn was a 3D flip with a dimming layer
(45% black over the whole page) on top. On iPhones that showed as a grey flash and the odd
blank frame. In single-page view (body.single) the fix turns the page with a short
cross-fade instead: no 3D rotation, no dimming layer. Two-page spreads are unchanged.
Safe to run twice.
"""
import sys

MARK = "/* phone page turn: cross-fade */"

CSS = MARK + """
body.single .face::before{display:none!important}
body.single .leaf,body.single .leaf.flipped,body.single .leaf.fwd,body.single .leaf.bwd{transform:none!important;transition:none!important}
body.single .face,body.single .face.back{transform:none;backface-visibility:visible;-webkit-backface-visibility:visible;visibility:hidden;opacity:0}
body.single .face.prev{visibility:visible;opacity:1;z-index:1}
body.single .face.on{visibility:visible;opacity:1;z-index:2;animation:pgin .3s ease-out}
body.single .leaf.pg-under{z-index:40!important}
body.single .leaf.pg-top{z-index:50!important}
body.single .face.back::after{background:linear-gradient(to right,rgba(0,0,0,.26) 0,rgba(0,0,0,.08) 2.2%,rgba(0,0,0,0) 7%)}
@keyframes pgin{from{opacity:0}to{opacity:1}}
@media print{body.single .face{visibility:visible!important;opacity:1!important;animation:none!important}}
"""

JS = MARK + """
let lastFace=null, prevTimer=0;
function syncFaces(){
  const all=[...book.querySelectorAll('.face')];
  if(!single){ all.forEach(fc=>fc.classList.remove('on','prev')); leaves.forEach(l=>l.classList.remove('pg-top','pg-under')); lastFace=null; return }
  const l=leaves[Math.floor(cur/2)], fc=l&&l.querySelector(cur%2?'.back':'.front');
  if(!fc||fc===lastFace) return;
  all.forEach(x=>x.classList.remove('prev')); leaves.forEach(x=>x.classList.remove('pg-top','pg-under'));
  if(lastFace){ lastFace.classList.remove('on'); lastFace.classList.add('prev');
    const pl=lastFace.closest('.leaf'); if(pl!==l) pl.classList.add('pg-under'); }
  fc.classList.add('on'); l.classList.add('pg-top'); lastFace=fc;
  clearTimeout(prevTimer); prevTimer=setTimeout(()=>{ all.forEach(x=>x.classList.remove('prev')); leaves.forEach(x=>x.classList.remove('pg-under')) },350);
}
"""


def apply_fix(t):
    if MARK in t:
        return t
    assert t.count("</style>") == 1
    t = t.replace("</style>", CSS + "</style>", 1)
    old = "function shift(){\n  if(single) return (cur%2===0)?-pw:0;"
    assert old in t
    t = t.replace(old, JS + "\nfunction shift(){\n  if(single) return -pw;", 1)
    old = "  hydrate(); if(typeof syncFilms==='function') setTimeout(syncFilms,0);"
    if old not in t:
        old = "function render(){"
        t = t.replace(old, old + "\n  syncFaces();", 1)
    else:
        t = t.replace(old, old + " syncFaces();", 1)
    return t


if __name__ == "__main__":
    for p in sys.argv[1:]:
        s = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(apply_fix(s))
        print("patched", p)
