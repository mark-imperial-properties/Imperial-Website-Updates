"""Split the translated brochures, check their files are on the CDN, and publish them.

    RW_SESSION=<session id> python3 tools/publish_translations.py <lang> [create|update]

For each brochure in brochures/<lang>/ this writes build/<lang>/<ref>/page.html (the article body),
checks that every photo and font file it points to is already on the CDN (they are the same files
as the English brochure, because the names come from the file contents), adds a manifest entry
`brochure<number>.<lang>` to articles.json if needed, and creates or updates the article at
/brochures/<lang>/<ref>.html.
"""
import json, os, subprocess, sys, urllib.request

sys.path.insert(0, os.path.dirname(__file__))
from brochure_list import BROCHURES, CDN

NAMES = {"ip2-10918": "Seafront Apartment · Port Adriano · IP2-10918", "ip2-10926": "Stone House · Calvià Village · IP2-10926", "ip9-10184": "Newly Built Villa · Nova Santa Ponsa · IP9-10184", "ip2-10337": "Three Villas Above Port Andratx · Port d'Andratx · IP2-10337",
         "ip2-10322": "Frontline Villa · Sol de Mallorca · IP2-10322", "ip2-10886": "Garden Apartment · Nova Santa Ponsa · IP2-10886"}

lang, action = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "update")
manifest_path = "articles.json"
only = sys.argv[3] if len(sys.argv) > 3 else None
for b in BROCHURES:
    ref = b["ref"]
    if only and ref != only:
        continue
    out = f"build/{lang}/{ref}"
    subprocess.run([sys.executable, "tools/split_brochure.py", f"brochures/{lang}/{ref}.html", ref, CDN, out], check=True, stdout=subprocess.DEVNULL)
    for name in os.listdir(f"{out}/files"):
        code = urllib.request.urlopen(urllib.request.Request(f"{CDN}/{name}", method="HEAD")).status
        assert code == 200, f"{name} is not on the CDN"
    manifest = json.load(open(manifest_path, encoding="utf-8"))
    key = "brochure" + ref.split("-")[1] + "." + lang
    if key not in manifest:
        manifest[key] = {"id": None, "file": f"{out}/page.html", "source": f"brochures/{lang}/{ref}.html",
                         "fields": {"type": 26, "name": f"Brochure [{lang.upper()}] · {NAMES[ref]}", "location": f"/brochures/{lang}/{ref}.html", "publish": True}}
        json.dump(manifest, open(manifest_path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    do = "create" if manifest[key]["id"] is None else "update"
    if action == "check":
        print(key, "ready,", do)
        continue
    subprocess.run([sys.executable, "publish.py", do, key], check=True)
