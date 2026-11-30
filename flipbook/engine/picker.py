#!/usr/bin/env python3
"""Build a self-contained photo pick list + intake form for one property.
Usage: python3 picker.py REF "Title" SRC_DIR [OUT]
"""
import base64, glob, html, io, json, os, sys
from PIL import Image

ref, title, src = sys.argv[1], sys.argv[2], sys.argv[3]
out = sys.argv[4] if len(sys.argv) > 4 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", f"{ref}-picklist.html")
ROOT = os.path.dirname(os.path.abspath(__file__))

thumbs = []
for f in sorted(glob.glob(os.path.join(src, "p[0-9][0-9].jpg"))):
    im = Image.open(f).convert("RGB"); im.thumbnail((480, 480))
    b = io.BytesIO(); im.save(b, "JPEG", quality=62, optimize=True)
    thumbs.append({"n": os.path.basename(f)[1:3], "d": base64.b64encode(b.getvalue()).decode()})

def font(fam, w, path):
    d = base64.b64encode(open(os.path.join(ROOT, "fonts", path), "rb").read()).decode()
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{d}) format('woff2')}}"
fonts = "\n".join([font("Cormorant Garamond", 500, "fontsource-cormorant-garamond-5.3.0/package/files/cormorant-garamond-latin-500-normal.woff2"),
                   font("DM Sans", 400, "fontsource-dm-sans-5.3.0/package/files/dm-sans-latin-400-normal.woff2"),
                   font("Inter", 600, "fontsource-inter-5.3.0/package/files/inter-latin-600-normal.woff2")])
SECTIONS = [("area", "The area (e.g. South West)"), ("island", "Living in Mallorca"), ("access", "Getting here"),
            ("safety", "Safety & stability"), ("family", "Family & education"), ("market", "The prime market"),
            ("buying", "Buying with confidence")]
E = html.escape
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(ref)} · Flipbook pick list · Imperial Properties</title><meta name="robots" content="noindex">
<style>{fonts}
:root{{--cream:#FAF8F5;--warm:#EDE8DF;--dark:#1A1815;--dark2:#2B2724;--gold:#C9A96E;--gold2:#B8935A;--sub:#5C564E;--muted:#8A8378;--border:#DDD6CC}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--cream);color:var(--dark2);font:15px/1.55 'DM Sans',system-ui,sans-serif}}
header{{background:var(--dark);color:var(--cream);padding:28px 32px}}
.lbl{{font:600 11px 'Inter',system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--gold2)}}
header .lbl{{color:var(--gold)}}
h1,h2{{font-family:'Cormorant Garamond',serif;font-weight:500;margin:.2em 0 .1em}}h1{{font-size:38px}}h2{{font-size:28px}}
header p{{margin:6px 0 0;color:rgba(250,248,245,.75);max-width:70ch}}
main{{max-width:1280px;margin:0 auto;padding:24px 32px 220px}}
.how{{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:13px;color:var(--sub);margin-bottom:18px}}
.how b{{color:var(--gold2)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px}}
.ph{{position:relative;aspect-ratio:3/2;background:var(--warm) center/cover;cursor:pointer;outline:2px solid transparent;outline-offset:2px;transition:outline-color .15s,opacity .15s}}
.ph .n{{position:absolute;left:6px;top:6px;background:rgba(26,24,21,.75);color:#fff;font:600 11px Inter,sans-serif;padding:3px 7px}}
.ph .o{{position:absolute;right:6px;top:6px;min-width:28px;height:28px;border-radius:14px;display:none;place-items:center;padding:0 8px;
  background:var(--gold);color:var(--dark);font:600 12px Inter,sans-serif}}
.ph.on{{outline-color:var(--gold)}}.ph.on .o{{display:grid}}
.ph.cover .o{{background:var(--dark);color:var(--gold)}}
.grid.has .ph:not(.on){{opacity:.55}}
.tools{{position:absolute;left:6px;bottom:6px;display:flex;gap:6px}}
.tools button{{border:0;background:rgba(250,248,245,.92);color:var(--dark2);font:600 10px Inter,sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:5px 8px;cursor:pointer}}
.ph.cover .tools .bc,.ph.spread .tools .bs{{background:var(--gold);color:var(--dark)}}
section.form{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:36px}}
@media(max-width:820px){{section.form{{grid-template-columns:1fr}}main{{padding:20px 16px 240px}}}}
label.f{{display:block;margin-bottom:16px}}label.f span{{display:block;margin-bottom:6px}}
textarea,input[type=text],select{{width:100%;font:inherit;border:1px solid var(--border);background:#fff;padding:10px 12px;color:var(--dark2)}}
textarea{{min-height:150px;resize:vertical}}
.chk{{display:flex;align-items:center;gap:10px;padding:7px 0;border-bottom:1px solid var(--border)}}
.bar{{position:fixed;left:0;right:0;bottom:0;background:var(--dark);color:var(--cream);padding:14px 32px;display:flex;gap:18px;align-items:center}}
.bar .sum{{flex:1;font:12px/1.5 Inter,sans-serif;letter-spacing:.04em;color:rgba(250,248,245,.8);max-height:60px;overflow:auto;white-space:pre-wrap}}
.bar button{{background:var(--gold);color:var(--dark);border:0;padding:13px 20px;font:600 12px Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;cursor:pointer}}
.bar button.g{{background:transparent;color:var(--cream);border:1px solid rgba(250,248,245,.4)}}
#outbox{{position:fixed;inset:10% 10% auto;background:#fff;border:1px solid var(--border);padding:20px;display:none;box-shadow:0 20px 60px rgba(0,0,0,.4)}}
#outbox textarea{{min-height:260px;font:13px/1.5 ui-monospace,monospace}}
</style></head><body>
<header><span class="lbl">Flipbook pick list · {E(ref)}</span><h1>{E(title)}</h1>
<p>Click photos in the order you want them. Your first pick is the cover unless you star another. Then add headlines and choose sections, and press <b>Copy</b> to paste the result back to Claude.</p></header>
<main>
<div class="how"><span><b>Click</b> to pick / unpick</span><span><b>★ Cover</b> to choose the cover</span><span><b>⤢ Spread</b> to give a photo a full two-page spread</span><span><b>{len(thumbs)}</b> photos</span></div>
<div class="grid" id="grid"></div>
<section class="form">
<div><h2>Headlines & standout points</h2>
<label class="f"><span class="lbl">Main headline (cover title)</span><input type="text" id="headline" placeholder="e.g. Three Villas Above the Port"></label>
<label class="f"><span class="lbl">Standout points · one per line</span><textarea id="stand" placeholder="e.g. The only three-villa compound above the port&#10;Walk to the Club de Vela"></textarea></label>
<label class="f"><span class="lbl">Tone, things to stress or avoid</span><textarea id="notes" style="min-height:90px"></textarea></label></div>
<div><h2>Sections & delivery</h2>
<span class="lbl">Drop-in sections</span>
{"".join(f'<label class="chk"><input type="checkbox" class="sec" value="{k}" checked> {E(v)}</label>' for k, v in SECTIONS)}
<label class="chk" style="margin-top:18px"><input type="checkbox" id="off"> Off-market (private &amp; confidential, no public listing link)</label>
<label class="f" style="margin-top:12px"><span class="lbl">Prepared for (optional)</span><input type="text" id="pf" placeholder="e.g. Mr &amp; Mrs Smith"></label>
<label class="f"><span class="lbl">Language</span><select id="lang"><option>English</option><option>Español</option><option>Deutsch</option><option>Svenska</option><option>Français</option></select></label></div>
</section></main>
<div class="bar"><div class="sum" id="sum">No photos picked yet.</div><button class="g" id="clear">Clear</button><button id="copy">Copy</button></div>
<div id="outbox"><span class="lbl">Copy this and send it to Claude</span><textarea id="outtxt" readonly></textarea><p><button id="close" class="g" style="background:var(--dark);color:#fff;border:0;padding:10px 16px">Close</button></p></div>
<script>
const T={json.dumps(thumbs)}, REF={json.dumps(ref)};
let order=[], cover=null, spreads=new Set();
const g=document.getElementById('grid');
T.forEach(t=>{{const d=document.createElement('div');d.className='ph';d.dataset.n=t.n;d.style.backgroundImage=`url(data:image/jpeg;base64,${{t.d}})`;
 d.innerHTML=`<span class="n">${{t.n}}</span><span class="o"></span><div class="tools"><button class="bc" title="Use as cover">★ Cover</button><button class="bs" title="Full two-page spread">⤢ Spread</button></div>`;
 d.onclick=e=>{{const n=t.n;
  if(e.target.closest('.bc')){{cover=cover===n?null:n; if(!order.includes(n)) order.unshift(n);}}
  else if(e.target.closest('.bs')){{spreads.has(n)?spreads.delete(n):spreads.add(n); if(!order.includes(n)) order.push(n);}}
  else {{const i=order.indexOf(n); if(i>=0){{order.splice(i,1); if(cover===n) cover=null; spreads.delete(n);}} else order.push(n);}}
  render();}};
 g.appendChild(d);}});
const $=id=>document.getElementById(id);
function cov(){{return cover||order[0]||null}}
function text(){{const c=cov(), rest=order.filter(n=>n!==c);
 const st=$('stand').value.split('\\n').map(s=>s.trim()).filter(Boolean);
 const secs=[...document.querySelectorAll('.sec:checked')].map(x=>x.value);
 return [`FLIPBOOK PICK LIST · ${{REF}}`, `Cover: ${{c||'(none)'}}`, `Photos in order: ${{rest.join(', ')||'(none)'}}`,
  `Full spreads: ${{[...spreads].join(', ')||'(none)'}}`, `Headline: ${{$('headline').value.trim()||'(keep current)'}}`,
  `Standout points:${{st.length?'\\n- '+st.join('\\n- '):' (keep current)'}}`, `Notes: ${{$('notes').value.trim()||'-'}}`,
  `Sections: ${{secs.join(', ')||'none'}}`, `Off-market: ${{$('off').checked?'yes':'no'}}`,
  `Prepared for: ${{$('pf').value.trim()||'-'}}`, `Language: ${{$('lang').value}}`].join('\\n');}}
function render(){{const c=cov();
 document.querySelectorAll('.ph').forEach(d=>{{const n=d.dataset.n,i=order.indexOf(n);d.classList.toggle('on',i>=0);
  d.classList.toggle('cover',n===c);d.classList.toggle('spread',spreads.has(n));
  d.querySelector('.o').textContent=n===c?'COVER':(i>=0?order.filter(x=>x!==c).indexOf(n)+1:'');}});
 g.classList.toggle('has',order.length>0);
 $('sum').textContent=order.length?`Cover ${{c}} · ${{order.length-1}} more photos · ${{spreads.size}} spreads`:'No photos picked yet.';}}
['headline','stand','notes','off','pf','lang'].forEach(id=>$(id).addEventListener('input',render));
$('clear').onclick=()=>{{order=[];cover=null;spreads.clear();render()}};
$('copy').onclick=async()=>{{const t=text(); $('outtxt').value=t; $('outbox').style.display='block'; $('outtxt').select();
 try{{await navigator.clipboard.writeText(t); $('copy').textContent='Copied ✓'; setTimeout(()=>$('copy').textContent='Copy',2000)}}catch(e){{}}}};
$('close').onclick=()=>$('outbox').style.display='none';
</script></body></html>'''
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write(page)
print(out, f"{os.path.getsize(out)/1e6:.1f} MB", len(thumbs), "photos")
