# Adds a "read also" block (3 articles on close topics) to article pages that have no such block yet.
# Topic closeness is measured on the Russian versions and applied to all languages of the article.
#   python3 tools/related.py
import collections, glob, html, math, os, re

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
BLOG = "https://blog.anchorvaultcoin.com"
LABEL = {"ru": "Читайте также", "en": "Read also", "zh": "相关阅读"}
MARK = '<nav class="related"'


def load():
    pages = {}
    for p in sorted(glob.glob(os.path.join(DOCS, "*.html"))):
        s = open(p, encoding="utf-8").read()
        slug = os.path.basename(p)[:-5]
        if '<div class="share">' not in s or 'http-equiv="refresh"' in s:
            continue
        lang = re.search(r'<html lang="(\w\w)', s).group(1)
        alt = dict(re.findall(r'rel="alternate" hreflang="(\w\w)" href="' + re.escape(BLOG) + r'/([^"]+)\.html"', s))
        h1 = re.search(r"<h1>(.*?)</h1>", s, re.S).group(1).strip()
        body = s.split("<h1>", 1)[1].split('<div class="share">', 1)[0]
        pages[slug] = {"path": p, "html": s, "lang": lang, "group": alt.get("ru", slug), "h1": h1,
                       "text": html.unescape(re.sub(r"<[^>]+>", " ", body)).lower()}
    return pages


def main():
    pages = load()
    by_group = collections.defaultdict(dict)
    for slug, p in pages.items():
        by_group[p["group"]][p["lang"]] = slug
    vec, df = {}, collections.Counter()
    for g, langs in by_group.items():
        src = pages[langs.get("ru") or next(iter(langs.values()))]
        words = collections.Counter(w[:6] for w in re.findall(r"[а-яёa-z]{4,}", src["text"] + (" " + src["h1"].lower()) * 5))
        vec[g] = words
        df.update(words.keys())
    n = len(vec)
    for g, w in vec.items():
        v = {k: (1 + math.log(c)) * math.log(n / df[k]) for k, c in w.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        vec[g] = {k: x / norm for k, x in v.items()}
    used, changed = collections.Counter(), 0
    for slug, p in pages.items():
        if MARK in p["html"]:
            continue
        g = p["group"]
        cand = [o for o in vec if o != g and p["lang"] in by_group[o]]
        # links are spread evenly: an article that already got many links scores lower
        score = {o: sum(x * vec[o].get(k, 0) for k, x in vec[g].items()) / (1 + 0.25 * used[(p["lang"], o)]) for o in cand}
        pick = sorted(cand, key=lambda o: (-score[o], o))[:3]
        if not pick:
            continue
        for o in pick:
            used[(p["lang"], o)] += 1
        items = "".join(f'<li><a href="{BLOG}/{by_group[o][p["lang"]]}.html">{pages[by_group[o][p["lang"]]]["h1"]}</a></li>' for o in pick)
        block = f'{MARK} aria-label="{LABEL[p["lang"]]}"><p><strong>{LABEL[p["lang"]]}</strong></p><ul>{items}</ul></nav>\n'
        with open(p["path"], "w", encoding="utf-8") as f:
            f.write(p["html"].replace('<div class="share">', block + '<div class="share">', 1))
        changed += 1
    print("related blocks added:", changed)


if __name__ == "__main__":
    main()
