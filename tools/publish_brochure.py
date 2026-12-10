"""Publish a finished flipbook as /brochures/<ref>.html on the website.

    RW_SESSION=<session id> python3 tools/publish_brochure.py ip2-10886

Takes brochures/<ref>.html (the book built by flipbook/, copied there), and:
  1. splits it into a page of about 100,000 characters plus photo and font files
     (a website article holds at most 256,000 bytes of UTF-8);
  2. uploads to the CDN the files that are not there yet (their names carry a hash
     of their content, so a changed photo gets a new name);
  3. uploads the card cover brochures/covers/brochure-<ref>-cover.jpg if it is missing
     (make it first with tools/brochure_cover.js);
  4. creates the StandaloneHtmlDocument article at /brochures/<ref>.html, or updates it,
     and records it in articles.json.
Run from the repository root. The session id is private: never write it in a file.
"""
import json, os, sys, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from split_brochure import main as split


def api(manifest, method, path, data=None, ctype="application/json", website=True):
    a = manifest["_api"]
    base = f"https://nova.realtyware.net/api/v1/{os.environ['RW_SESSION']}/{a['origin']}"
    if website:
        base += f"/websites/{a['website']}"
    body = json.dumps(data).encode() if ctype == "application/json" and data is not None else data
    req = urllib.request.Request(f"{base}/{path}", data=body, method=method,
                                 headers={"Content-Type": ctype, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as res:
        return json.loads(res.read() or "null")


def main(ref):
    ref = ref.lower()
    src = f"brochures/{ref}.html"
    if not os.path.exists(src):
        sys.exit(f"{src} not found: copy the finished book there first")
    manifest = json.load(open("articles.json", encoding="utf-8"))
    origin = manifest["_api"]["origin"]
    cdn = f"https://media.realtyware.net/origins/{origin}/documents"

    result = split(src, ref, cdn)
    size = len(open(os.path.join("build", ref, "page.html"), encoding="utf-8").read().encode("utf-8"))
    if size > 256000:
        sys.exit(f"page is {size} bytes, over the 256,000-byte article limit")

    on_cdn = {d["name"] for d in api(manifest, "GET", "websites/documents", website=False)["data"]}
    uploads = [(os.path.join("build", ref, "files", n), n) for n in result["files"]]
    cover = f"brochure-{ref}-cover.jpg"
    if os.path.exists(f"brochures/covers/{cover}"):
        uploads.append((f"brochures/covers/{cover}", cover))
    else:
        print(f"note: no cover yet; run: node tools/brochure_cover.js {ref}")
    sent = 0
    for path, name in uploads:
        if name in on_cdn:
            continue
        ans = api(manifest, "POST", "websites/documents?name=" + urllib.parse.quote(name),
                  open(path, "rb").read(), "application/octet-stream", website=False)["data"]
        got = ans[0]["name"] if isinstance(ans, list) else ans.get("name")
        if got != name:
            sys.exit(f"the CDN stored {name} as {got}; the page refers to {name}")
        sent += 1
    print(f"uploaded {sent} new files ({len(uploads) - sent} already on the CDN)")

    body = open(os.path.join("build", ref, "page.html"), encoding="utf-8", newline="").read()
    location = f"/brochures/{ref}.html"
    title = body.split("<title>", 1)[1].split("</title>", 1)[0]
    import html
    name = ("Brochure · " + html.unescape(title).split(" · Imperial")[0])[:125]
    existing = [a for a in api(manifest, "GET", "articles")["data"] if a.get("location") == location]
    if existing:
        aid = existing[0]["id"]
        api(manifest, "PUT", f"articles/{aid}", {"body": body, "name": name})
        print(f"updated {location} ({aid})")
    else:
        aid = api(manifest, "POST", "articles", {"type": 26, "name": name, "location": location,
                                                 "body": body, "publish": True})["data"]
        print(f"created {location} ({aid})")
    key = "brochure" + ref.split("-")[-1]
    manifest[key] = {"id": aid, "file": f"build/{ref}/page.html", "source": src,
                     "fields": {"type": 26, "name": name, "location": location, "publish": True}}
    json.dump(manifest, open("articles.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    urllib.request.urlopen(f"https://{manifest['_api']['host']}/api/rBuLv1i7tYXQhjnubfpaFg", timeout=60).read()
    print(f"website cache reloaded\nlive: https://{manifest['_api']['host']}{location}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
