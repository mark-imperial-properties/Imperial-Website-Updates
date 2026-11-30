#!/usr/bin/env python3
"""Download a listing's gallery photos (1920px where available) and print its key data.

Usage:  python3 fetch_listing.py LISTING_URL OUT_DIR
Writes OUT_DIR/p01.jpg, p02.jpg ... in gallery order, plus OUT_DIR/listing.json
(name, description, image URLs, Matterport ID, Vimeo IDs).

How the 1920px trick works (RealtyWare image hashes):
  In the image hash (75-77 hex characters), chars 32-33 hold width/16 in hex (3c = 960 px).
  Double it (78 = 1920 px) and add the old width/16 to the 32-bit big-endian
  number in chars 34-41 (with carry).  e.g. ...3c02aa697c9... -> ...7802aa69b89...
If the 1920px file is missing, the 960px original is kept.
"""
import json, os, re, sys, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Imperial Properties flipbook kit)"}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()

def upscale(url, factor=2):
    m = re.search(r"/image/([0-9a-f]{70,80})\.(jpg|jpeg|png|webp)$", url)
    if not m:
        return None
    h = m.group(1)
    w16 = int(h[32:34], 16)
    nw16 = w16 * factor
    if nw16 > 0xFF:
        return None
    num = (int(h[34:42], 16) + w16 * (factor - 1)) & 0xFFFFFFFF
    nh = h[:32] + f"{nw16:02x}" + f"{num:08x}" + h[42:]
    return url.replace(h, nh)

def main(listing, out):
    os.makedirs(out, exist_ok=True)
    page = get(listing).decode("utf-8", "replace")
    data = {}
    for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try:
            d = json.loads(block)
        except ValueError:
            continue
        if isinstance(d, dict) and d.get("@type") == "RealEstateListing":
            data = d
            break
    imgs = data.get("image") or []
    if isinstance(imgs, str):
        imgs = [imgs]
    info = {
        "listing": listing,
        "name": data.get("name"),
        "description": data.get("description"),
        "images": imgs,
        "matterport": sorted(set(re.findall(r"my\.matterport\.com/show/\?m=([A-Za-z0-9]+)", page))),
        "vimeo": sorted(set(re.findall(r"player\.vimeo\.com/video/(\d+)", page))),
    }
    for i, u in enumerate(imgs, 1):
        dest = os.path.join(out, f"p{i:02d}.jpg")
        big = upscale(u)
        blob, size = None, "960"
        if big:
            try:
                blob, size = get(big), "1920"
            except Exception:
                blob = None
        if blob is None:
            blob = get(u)
        open(dest, "wb").write(blob)
        try:
            from PIL import Image
            w, h = Image.open(dest).size
            size = f"{w}x{h}" + ("  <- small, avoid full pages" if max(w, h) < 1200 else "")
        except Exception:
            size += "px"
        print(f"p{i:02d}.jpg  {size}  {len(blob)//1024} KB")
    json.dump(info, open(os.path.join(out, "listing.json"), "w"), indent=2, ensure_ascii=False)
    print(f"\n{len(imgs)} photos -> {out}")
    print("Matterport:", ", ".join(info["matterport"]) or "none", "| Vimeo:", ", ".join(info["vimeo"]) or "none (check in a browser)")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
