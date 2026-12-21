"""Save planned keywords to blog posts that have none.

    RW_SESSION=<id> python3 tools/save_keywords.py <plan.json> <log.json> [limit]

<plan.json> comes from tools/choose_keywords.py. Each post is read first: it is skipped if it
already has keywords or its title changed since the plan was made (so no one's edit is
overwritten). Only the keywords field is sent. <log.json> records each post's id, its state
before (keywords, modified) and the result, and is written as it goes.
"""
import json
import os
import sys
import urllib.request

ORIGIN = "44840e1891b9509a52c739e68c104369"
WEBSITE = "66197cc090c64950e0663a22d87be349"


def call(method, path, body=None):
    base = f"https://nova.realtyware.net/api/v1/{os.environ['RW_SESSION']}/{ORIGIN}/websites/{WEBSITE}"
    req = urllib.request.Request(f"{base}/{path}", data=json.dumps(body).encode() if body is not None else None, method=method,
                                 headers={"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as res:
        return json.loads(res.read() or "null")


if __name__ == "__main__":
    plan = [p for p in json.load(open(sys.argv[1], encoding="utf-8")) if p["keywords"]]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else len(plan)
    log = []
    for p in plan[:limit]:
        a = call("GET", f"articles/{p['id']}")["data"]
        entry = {"id": p["id"], "location": p["location"], "before": {"keywords": a.get("keywords"), "modified": a.get("modified")},
                 "keywords": p["keywords"]}
        if (a.get("keywords") or "").strip():
            entry["result"] = "skipped: has keywords"
        elif (a.get("title") or a.get("name")) != p["title"]:
            entry["result"] = "skipped: title changed"
        else:
            call("PUT", f"articles/{p['id']}", {"keywords": p["keywords"]})
            b = call("GET", f"articles/{p['id']}")["data"]
            same = all(b.get(k) == a.get(k) for k in ("body", "title", "description", "location", "publish", "language", "contentId"))
            entry["result"] = "saved" if b.get("keywords") == p["keywords"] and same else "CHECK"
            entry["seoScore"] = [a.get("seoScore"), b.get("seoScore")]
        log.append(entry)
        json.dump(log, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(Counter(e["result"] for e in log))
