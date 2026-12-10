"""Create, update or pull website articles through the RealtyWare Websites API.

    RW_SESSION=<session id> python3 publish.py update <key> [<key> ...]
    RW_SESSION=<session id> python3 publish.py create <key>
    RW_SESSION=<session id> python3 publish.py pull <key> [<key> ...]

<key> is an entry of articles.json (for example styleSheet, brochures.en, propertyBrochureButton).
The session id is private: pass it in RW_SESSION, never commit it. The API token is added by
the cloud environment's network secret for nova.realtyware.net.

Before an update, the live article is compared with the version committed to Git (HEAD):
if someone changed it on the website since, the update stops, so their edit is never lost.
Pull it, look at the difference, and commit before trying again.
Brochure pages (type 26) are published with tools/publish_brochure.py instead.

An article body holds at most 256,000 bytes in UTF-8 (accented and Cyrillic letters take
2 bytes each); a larger body is refused before anything is sent. After publishing, the
website's cache is reloaded so menu, settings and style sheet changes show at once.
"""
import json, os, subprocess, sys, urllib.request


def call(api, method, path, body=None):
    base = f"https://nova.realtyware.net/api/v1/{os.environ['RW_SESSION']}/{api['origin']}/websites/{api['website']}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{base}/{path}", data=data, method=method,
                                 headers={"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as res:
        return json.loads(res.read() or "null")


LIMIT = 256000  # bytes of UTF-8 in an article body


def refresh_cache(api):
    """Reload the website's cached settings, menu, special pages and style sheet."""
    urllib.request.urlopen(f"https://{api['host']}/api/rBuLv1i7tYXQhjnubfpaFg", timeout=60).read()


def committed(path):
    r = subprocess.run(["git", "show", f"HEAD:{path}"], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def main(action, *keys):
    manifest = json.load(open("articles.json", encoding="utf-8"))
    api = manifest["_api"]
    for key in keys:
        entry = manifest[key]
        path = entry["file"]
        if action == "pull":
            body = call(api, "GET", f"articles/{entry['id']}")["data"]["body"]
            open(path, "w", encoding="utf-8", newline="").write(body)
            print(f"pulled {key} -> {path}")
            continue
        body = open(path, encoding="utf-8", newline="").read()
        if len(body.encode("utf-8")) > LIMIT:
            sys.exit(f"{key}: {len(body.encode('utf-8'))} bytes, over the {LIMIT}-byte article limit")
        fields = {k: v for k, v in entry["fields"].items() if v not in (None, "")}
        if action == "create":
            entry["id"] = call(api, "POST", "articles", {**fields, "body": body})["data"]
            json.dump(manifest, open("articles.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
            print(f"created {key} ({entry['id']})")
        elif action == "update":
            live = call(api, "GET", f"articles/{entry['id']}")["data"]["body"]
            last = committed(path)
            if last is not None and live.strip() != last.strip() and live.strip() != body.strip():
                sys.exit(f"{key}: the live article differs from the committed {path}; "
                         f"someone changed it on the website. Pull it and compare first.")
            call(api, "PUT", f"articles/{entry['id']}", {"body": body, **{k: v for k, v in fields.items() if k != "type"}})
            print(f"updated {key}")
        else:
            sys.exit("action must be update, create or pull")
    if action in ("update", "create"):
        refresh_cache(api)
        print("website cache reloaded")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
