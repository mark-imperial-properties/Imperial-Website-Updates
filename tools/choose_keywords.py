"""Choose keywords for blog posts that have none, from the post's own words.

    python3 tools/choose_keywords.py <site.json> <out.json>

<site.json> holds the website's articles with their bodies ({"articles": [...], "full": [...]}).
For each published blog post (type 30) without keywords, the candidates are phrases of one to
four words from its address (slug) and its title. The main keyword is the candidate that gives
the post the best SEO score (tools/seo_score.py), preferring longer phrases on a tie; up to two
more candidates follow it, all within 75 characters. Nothing is written to the website.
"""
import json
import re
import sys
import urllib.parse

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from seo_score import norm, seo_score

STOP = {
    "en": "a an the and or of in on at to for with from by is are be how what why when your our you we it its this that as into about vs one most more best top all coming soon".split(),
    "es": "el la los las un una unos unas y o de del en a al con por para que como su sus es son se lo qué cómo".split(),
    "de": "der die das den dem des ein eine einen einem und oder in im am an auf zu zum zur für mit von vom bei ist sind wie was warum ihr ihre".split(),
    "fr": "le la les l un une des et ou de du d en au aux à a avec pour par sur que qui est sont comment pourquoi votre vos".split(),
    "ru": "и в во на с со к по для от до из за о об что как это или не".split(),
    "sv": "en ett och eller i på av till för med från om är som hur vad varför din ditt er".split(),
}


# Words too general to be a main keyword on their own on this website
GENERIC = {norm(w) for w in """mallorca majorca majorque mallorcas mallorcan mallorquin mallorquina mallorquines spain spanish espana
espagne spanien spaniens испания испании майорка майорки майорке майорку island islands isla insel ile ön остров острова balearic
baleares balearen baleares baléares балеарских guide guia guía führer reiseführer guida гид путеводитель new nuevo neue nouveau
новый nya 2024 2025 2026 2027""".split()}


def candidates(a):
    """Phrases of one to four words from the title, as written (accents and capitals kept)."""
    lang = (a.get("language") or "en")[:2]
    stop = {norm(w) for w in STOP.get(lang, [])} | ({"de", "del", "la", "el"} if lang == "ru" else set())
    title = a.get("title") or a.get("name") or ""
    out = {}
    # Phrases stay inside one part of the title: "Sa Dragonera: complete guide" has two parts
    for part in re.split(r"\s+[-–—|]\s+|[:;,.!?()]+", title):
        words = [re.sub(r"['’]s$", "", w.strip("'’\"«»“”")) for w in re.split(r"[\s/«»“”\"]+", part)]
        words = [w for w in words if w]
        cap = [w[:1].isupper() for w in words]
        content = [norm(w) not in stop for w in words]
        # Capitals mark names only where a title is not written in title case (German capitalises every noun)
        names = lang != "de" and any(k and not c and len(w) >= 4 for w, c, k in zip(words, cap, content))
        for n in range(1, 5):
            for i in range(len(words) - n + 1):
                p = words[i:i + n]
                np = [norm(w) for w in p]
                if np[0] in stop or np[-1] in stop or all(w.isdigit() for w in np):
                    continue
                if n == 1 and np[0] in GENERIC:
                    continue
                if names and ((i > 0 and cap[i - 1] and cap[i]) or (i + n < len(words) and cap[i + n - 1] and cap[i + n])):
                    continue  # would cut a name such as "Steven Spielberg" or "Puerto Portals" in two
                phrase = " ".join(p)
                if len(phrase) >= 4:
                    out.setdefault(norm(phrase), (phrase, title.find(p[0])))
    return out


def choose(a, paths):
    scored = []
    for key, (phrase, pos) in candidates(a).items():
        s, _ = seo_score({**a, "keywords": phrase}, paths)
        scored.append((s, phrase, pos, len(key.split())))
    if not scored:
        return None, None
    best = max(s for s, *_ in scored)
    # People search for phrases: a 2-3 word phrase wins when it still scores 80 or more (or within 2 of the best);
    # otherwise the best-scoring phrase, nearest the start of the title on a tie
    phrases = [x for x in scored if 2 <= x[3] <= 3 and (x[0] >= 80 or x[0] >= best - 2)]
    main = max(phrases, key=lambda x: (x[0], -x[2])) if phrases else max(scored, key=lambda x: (x[0], -x[2]))
    used = set(norm(main[1]).split())
    words = [main[1]]
    for s, phrase, pos, n in sorted(scored, key=lambda x: (-x[0], x[2])):
        nw = set(norm(phrase).split())
        if nw & used or n > 3:
            continue
        if n == 1 and not phrase[:1].isupper():
            continue  # a lone common word is no keyword; a name such as "Netflix" is
        if len(", ".join(words + [phrase])) > 75:
            continue
        words.append(phrase); used |= nw
        if len(words) == 3:
            break
    return main[0], ", ".join(words)


if __name__ == "__main__":
    site = json.load(open(sys.argv[1], encoding="utf-8"))
    paths = [x.get("location") for x in site["articles"] if x.get("location")]
    out = []
    for a in site["full"]:
        if a["type"] != 30 or a.get("publish") is False or (a.get("keywords") or "").strip():
            continue
        before, _ = seo_score(a, paths)
        score, kws = choose(a, paths)
        out.append({"id": a["id"], "language": a.get("language"), "location": a.get("location"), "title": a.get("title") or a.get("name"),
                    "stored": a.get("seoScore"), "before": before, "after": score, "keywords": kws})
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "posts")
