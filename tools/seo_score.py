"""RealtyWare's SEO score for a page or blog post, as described in Gerrit's "RealtyWare API guide"
(section SEO score, 21 December 2026). Used to choose keywords and to predict a post's score.

    from seo_score import seo_score
    total, parts = seo_score(article, all_paths)
"""
import html
import re
import unicodedata

CJK = ("zh", "ja", "ko")


def norm(s):
    """Lower case, no accents, dashes / slashes / underscores read as spaces, single spaces."""
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r"[-/_]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def text_of(fragment):
    t = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", fragment or "", flags=re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


# RealtyWare matches the keyword as plain text, also inside longer words ("notario" in "notarios")
def contains(haystack, kw):
    return bool(kw) and kw in haystack


def position(haystack, kw):
    i = haystack.find(kw) if kw else -1
    return i if i >= 0 else None


def rnd(x):
    """Round halves up, as RealtyWare does (Python's round() rounds halves to even)."""
    return int(x + 0.5)


def part(checks):
    """checks: list of (weight, passed) with passed None for a check that is left out."""
    total = sum(w for w, p in checks if p is not None)
    got = sum(w for w, p in checks if p)
    return rnd(got / total * 100) if total else 0


def seo_score(a, all_paths=()):
    lang = (a.get("language") or "")[:2]
    cjk = lang in CJK
    kw = norm((a.get("keywords") or "").split(",")[0])
    name = a.get("name") or ""
    title = a.get("title") or name
    desc = a.get("description") or ""
    body = a.get("body") or ""
    is_post = a.get("type") == 30

    # Page title
    t_min, t_max = (15, 30) if cjk else (30, 60)
    nt = norm(title)
    tpos = position(nt, kw)
    title_part = part([
        (35, t_min <= len(title) <= t_max),
        (30, tpos is not None),
        (15, tpos is not None and tpos <= len(nt) / 4),
        (20, bool(name) and len(name) <= (45 if cjk else 90)),
    ])

    # Description
    d_min, d_max = (35, 80) if cjk else (70, 155)
    nd = norm(desc)
    dpos = position(nd, kw)
    desc_part = part([
        (30, bool(desc)),
        (30, d_min <= len(desc) <= d_max),
        (25, dpos is not None),
        (15, dpos is not None and dpos <= len(nd) * 0.4),
    ])

    # Content
    text = text_of(body)
    nbody = norm(text)
    words = len(text) / 2 if cjk else len(text.split())
    first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", body, re.I)
    headings = [norm(text_of(h)) for h in re.findall(r"<h[1-6][^>]*>([\s\S]*?)</h[1-6]>", body, re.I)]
    levels = [int(x) for x in re.findall(r"<h([1-6])[\s>]", body, re.I)]
    count = nbody.count(kw) if kw else 0
    kw_words = (len(kw) / 2 if cjk else len(kw.split())) if kw else 0
    density = count * kw_words / words * 100 if words else 0
    imgs = re.findall(r"<img\b[^>]*>", body, re.I)
    media = imgs or re.search(r"<(video|iframe)\b", body, re.I)
    if is_post:
        order = (not levels or levels[0] == 2) and 1 not in levels
    else:
        order = levels.count(1) <= 1 and (1 not in levels or levels[0] == 1)
    order = order and all(b - a <= 1 for a, b in zip(levels, levels[1:]))
    path = a.get("location") or ""
    unique = bool(path) and sum(1 for p in all_paths if p.lower() == path.lower()) <= 1
    content_part = part([
        (15, bool(first_p) and contains(norm(text_of(first_p.group(1))), kw)),
        (15, count >= 2 and density <= 3),
        (10, any(contains(h, kw) for h in headings)),
        (15, words >= (600 if cjk else 300)),
        (10, re.search(r"<a\b[^>]*href=", body, re.I) is not None),
        (10, bool(media)),
        (10, bool(a.get("imageUrl"))),
        (5, all(re.search(r'\balt="[^"]+"', i) for i in imgs) if imgs else None),
        (5, order),
        (5, unique),
        (5, contains(norm(path), kw) if kw else None),
    ])
    total = rnd(title_part * 0.25 + desc_part * 0.25 + content_part * 0.5)
    return total, {"title": title_part, "description": desc_part, "content": content_part, "count": count, "density": round(density, 2)}
