"""Build the visual photo picker for a new brochure (publish the result as an artifact page).

    python3 tools/make_photo_picker.py <photo dir with p01.jpg ..> "<title>" <out.html>

Every photo has three buttons: Front cover (one only), Two page (runs across a whole spread) and
Include. Photos with nothing pressed are left out. "Copy" gives text to paste back into the chat.
"""
import base64, glob, io, json, os, sys
from PIL import Image

src, title, out = sys.argv[1:4]
imgs = {}
for f in sorted(glob.glob(os.path.join(src, "p*.jpg"))):
    k = os.path.basename(f)[:-4]
    im = Image.open(f).convert("RGB"); im.thumbnail((620, 440))
    b = io.BytesIO(); im.save(b, "WEBP", quality=70)
    imgs[k] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@TITLE@@ brochure photo picker</title>
<meta name="claude:search" content="A photo picker for choosing the pictures of a property brochure. Every photo has buttons for front cover, two-page spread and include, plus a copy button that gives text to paste into the chat. Shown as a grid of thumbnails.">
<style>
*{box-sizing:border-box}body{margin:0;font:15px/1.4 system-ui,sans-serif;background:#16130f;color:#f3ece0;padding:18px}
h1{font-weight:500;margin:0 0 4px}p.s{margin:0 0 16px;color:#b9ad98}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.c{background:#231f19;border-radius:10px;overflow:hidden;border:2px solid transparent}.c.on{border-color:#c9a55c}
.c img{width:100%;display:block;aspect-ratio:3/2;object-fit:cover}
.r{display:flex;gap:6px;padding:8px;align-items:center}.r b{flex:1;font-weight:500;color:#c9a55c}
button{font:inherit;border:1px solid #5a5040;background:#2d2820;color:#f3ece0;padding:7px 9px;border-radius:7px;cursor:pointer}
button.on{background:#c9a55c;color:#16130f;border-color:#c9a55c}
.bar{position:sticky;bottom:0;margin-top:16px;background:#16130fee;padding:12px 0;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
pre{white-space:pre-wrap;background:#231f19;padding:10px;border-radius:8px;margin:8px 0 0;flex-basis:100%}
</style></head><body>
<h1>@@TITLE@@</h1><p class="s">On each photo press Front cover (one only), Two page or Include. Anything left unpressed is left out. Then Copy and paste the text into the chat.</p>
<div class="grid" id="g"></div>
<div class="bar"><button id="cp">Copy picks</button><span id="m"></span><pre id="o"></pre></div>
<script>
const IMG=@@IMG@@;const st={};const g=document.getElementById('g');
for(const k of Object.keys(IMG)){const d=document.createElement('div');d.className='c';d.id='c'+k;
d.innerHTML='<img src="'+IMG[k]+'" alt=""><div class="r"><b>'+k+'</b><button data-m="cover">Front cover</button><button data-m="two">Two page</button><button data-m="inc">Include</button></div>';
d.querySelectorAll('button').forEach(b=>b.onclick=()=>{const m=b.dataset.m;
 if(m==='cover'){for(const j in st)if(st[j]==='cover')delete st[j];}
 if(st[k]===m)delete st[k];else st[k]=m;draw();});g.appendChild(d);}
function draw(){for(const k in IMG){const d=document.getElementById('c'+k);d.classList.toggle('on',!!st[k]);
 d.querySelectorAll('button').forEach(b=>b.classList.toggle('on',st[k]===b.dataset.m));}
 const by=m=>Object.keys(IMG).filter(k=>st[k]===m);
 const out='Front cover: '+(by('cover')[0]||'(none)')+'\nTwo page: '+(by('two').join(', ')||'(none)')+'\nInclude: '+(by('inc').join(', ')||'(none)')+'\nLeft out: '+(Object.keys(IMG).filter(k=>!st[k]).join(', ')||'(none)');
 document.getElementById('o').textContent=out;return out;}
document.getElementById('cp').onclick=async()=>{const t=draw();try{await navigator.clipboard.writeText(t);document.getElementById('m').textContent='Copied'}catch(e){document.getElementById('m').textContent='Select the text below and copy it'}};
draw();
</script></body></html>"""
open(out, "w", encoding="utf-8").write(PAGE.replace("@@TITLE@@", title).replace("@@IMG@@", json.dumps(imgs)))
print("written", out, len(imgs), "photos")
