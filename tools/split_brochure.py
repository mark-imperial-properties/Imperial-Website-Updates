"""Split a self-contained brochure (flipbook) into a small page plus files for the CDN.

    python3 tools/split_brochure.py brochures/ip2-10886.html ip2-10886 <cdn base url> [output folder]

A website article body is limited to 256,000 bytes of UTF-8, so the embedded photos and
fonts move out of the page:
  - each embedded photo becomes its own .webp/.jpg/.png file;
  - each embedded font becomes a .woff2 file, named by its content so that all brochures
    share one copy; the @font-face rules stay in the page and point to it.
Writes build/<ref>/page.html (the article body) and build/<ref>/files/ (what to upload);
the page refers to the files at <cdn base url>/<file name>.
"""
import base64, hashlib, json, os, re, sys

EXT = {"image/webp": "webp", "image/jpeg": "jpg", "image/png": "png", "image/gif": "gif", "font/woff2": "woff2"}


def main(src, ref, cdn, outdir=None):
    page = open(src, encoding="utf-8").read()
    out = outdir or os.path.join("build", ref)
    files = os.path.join(out, "files")
    os.makedirs(files, exist_ok=True)
    names = {}

    def save(data_uri):
        if data_uri in names:
            return names[data_uri]
        mime, b64 = re.match(r"data:([^;]+);base64,(.*)", data_uri, re.S).groups()
        raw = base64.b64decode(b64)
        digest = hashlib.sha1(raw).hexdigest()[:10]
        name = f"brochure-font-{digest}.woff2" if mime == "font/woff2" else f"brochure-{ref}-{digest}.{EXT[mime]}"
        open(os.path.join(files, name), "wb").write(raw)
        names[data_uri] = name
        return name

    # Photos and fonts: every embedded one, wherever it is (attributes, CSS, @font-face, the lazy-loading JSON)
    page = re.sub(r"data:(?:image/(?:webp|jpeg|png|gif)|font/woff2);base64,[A-Za-z0-9+/=]+",
                  lambda m: f"{cdn}/{save(m.group(0))}", page)

    # The lazy loader decodes data URIs into blobs; let it use plain addresses as they are
    old = "const d=DATA[k]; if(!d) return '';"
    if old in page:
        page = page.replace(old, old + " if(!d.startsWith('data:')) return blobs[k]=d;", 1)

    if re.search(r"data:[a-z]+/[a-z0-9.+-]+;base64,", page):
        sys.exit("an embedded data address is left in the page")
    open(os.path.join(out, "page.html"), "w", encoding="utf-8", newline="").write(page)
    result = {"page_chars": len(page), "page_bytes": len(page.encode("utf-8")), "files": sorted(os.listdir(files))}
    print(json.dumps(result))
    return result


if __name__ == "__main__":
    main(*sys.argv[1:])
