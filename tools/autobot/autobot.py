"""
Бот блога AnchorVaultCoin: пишет подробную статью (RU + EN + ZH) по следующей теме
из topics.json, делает картинку, собирает страницы и готовит тексты для соцсетей.

Запуск (GitHub Actions, бесплатно через GitHub Models):
    python3 tools/autobot/autobot.py            # сгенерировать и собрать
    python3 tools/autobot/autobot.py --dry-run  # только текст в stdout, без записи

Ключ модели: GEMINI_API_KEY (бесплатно) / GROQ_API_KEY / DEEPSEEK_API_KEY / GitHub Models.
Результат для публикации в соцсети: tools/autobot/last.json
"""
import datetime as dt
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse

import requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DOCS = os.path.join(ROOT, "docs")
POSTS = os.path.join(DOCS, "posts")
BLOG = "https://blog.anchorvaultcoin.com"
SITE = "https://anchorvaultcoin.com"
STATE = os.path.join(HERE, "state.json")
LAST = os.path.join(HERE, "last.json")
FACTS = open(os.path.join(HERE, "facts.md"), encoding="utf-8").read()
TOPICS = json.load(open(os.path.join(HERE, "topics.json"), encoding="utf-8"))

BANNED = [r"штраф", r"\bUTXO\b", r"AnchorVault(?!Coin)", r"владел", r"гарантир\w* (доход|прибыл|сохранн)",
          r"penalt", r"guaranteed (profit|return|safety)", r"罚款"]

# ---------- модель ----------
def providers():
    """Бесплатные по умолчанию: Gemini (ключ aistudio.google.com), Groq; платный запасной — DeepSeek;
    последним — GitHub Models (без ключа, но не на всех аккаунтах отвечает)."""
    E = os.environ.get
    out = []
    if E("GEMINI_API_KEY"):
        for m in [E("AUTOBOT_MODEL") or "gemini-2.5-flash", "gemini-flash-latest"]:
            out.append(("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", E("GEMINI_API_KEY"), m))
    if E("GROQ_API_KEY"):
        out.append(("https://api.groq.com/openai/v1/chat/completions", E("GROQ_API_KEY"), "llama-3.3-70b-versatile"))
    if E("DEEPSEEK_API_KEY"):
        out.append(("https://api.deepseek.com/chat/completions", E("DEEPSEEK_API_KEY"), "deepseek-chat"))
    if E("GITHUB_TOKEN"):
        out.append(("https://models.github.ai/inference/chat/completions", E("GITHUB_TOKEN"), "openai/gpt-4.1"))
    return out


def chat(system, user, max_tokens=8000):
    prov = providers()
    if not prov:
        sys.exit("Нет ключа модели: добавьте секрет GEMINI_API_KEY (бесплатно, aistudio.google.com)")
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for attempt in range(2):
        for url, key, model in prov:
            try:
                r = requests.post(url, timeout=300, allow_redirects=False,
                                  json={"model": model, "temperature": 0.7, "max_tokens": max_tokens, "messages": msgs},
                                  headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
                print("модель:", model, r.status_code)
                txt = r.json()["choices"][0]["message"]["content"].strip()
                if len(txt) > 200:
                    return txt
            except Exception as e:
                print("  нет ответа:", str(e)[:120], getattr(r, "text", "")[:200] if "r" in dir() else "")
        time.sleep(60)
    sys.exit("Ни одна модель не ответила")


HEADER_FMT = """Ответ строго в формате:
TITLE: <заголовок до 60 символов, главный ключ в начале>
DESCRIPTION: <описание 120–160 символов>
SOCIAL: <анонс для соцсетей 300–600 символов, живой, 2–4 эмодзи, без ссылок и хэштегов>
IMAGE_PROMPT: <одна строка на английском: сцена для иллюстрации, без текста и логотипов>
---
<текст статьи в Markdown, без заголовка H1>"""

def parse(out):
    head, _, body = out.partition("\n---")
    meta = {}
    for line in head.splitlines():
        m = re.match(r"\s*\**(TITLE|DESCRIPTION|SOCIAL|IMAGE_PROMPT)\**\s*:\s*(.+)", line)
        if m:
            meta[m.group(1).lower()] = m.group(2).strip().strip('"«»')
    body = re.sub(r"^\s*#\s+.+\n", "", body.strip())  # убрать H1, если модель всё же написала
    if not all(k in meta for k in ("title", "description", "social")) or len(body) < 1500:
        raise ValueError("модель вернула неполный ответ")
    return meta, body


def lint(text):
    return [p for p in BANNED if re.search(p, text, re.I)]


def write_ru(t):
    system = ("Ты — главный редактор блога AnchorVaultCoin о безопасности криптовалюты. Пишешь по-русски, "
              "живо и подробно, как хороший журналист-расследователь: история, разбор механики атаки, выводы, "
              "практические шаги. Опираешься ТОЛЬКО на факты ниже; не выдумываешь цифры, случаи, функции.\n\n" + FACTS)
    user = f"""Напиши подробный разбор (1300–1700 слов) на тему:
{t['topic']}
Аудитория: {t['audience']}.

Структура: цепляющее вступление с жизненной ситуацией (вымышленный персонаж, явно как пример) →
что происходит и почему (механика, реальные случаи только из списка фактов) → чем рискуют {t['audience']} →
что может AnchorVaultCoin в этой ситуации (конкретные механизмы из фактов) и честные ограничения →
чек-лист из 5–7 практических шагов → короткий вывод. Подзаголовки H2 (##), абзацы короткие, списки где уместно.
В тексте ровно один раз дай ссылку на профильную страницу: {SITE}/{t['page']}/ и один раз на {SITE}/ .

Ключевые фразы (вставить естественно, каждую 1–2 раза, без переспама; главную — в TITLE): {', '.join(t['keys_ru'])}.

{HEADER_FMT}"""
    return parse(chat(system, user))


def translate(meta, body, lang, keys, page):
    name = {"en": "English", "zh": "Simplified Chinese"}[lang]
    pre = "" if lang == "ru" else lang + "/"
    system = (f"You are a native {name} editor of the AnchorVaultCoin crypto security blog. Translate and adapt "
              f"the article naturally (not word-for-word), keep facts, numbers, structure and Markdown. "
              f"Brand is always 'AnchorVaultCoin'. Never use the words 'penalty' or 'UTXO'.")
    user = f"""Translate into {name}. Use these SEO phrases naturally (1–2 times each, the first one in TITLE): {', '.join(keys)}.
Replace links {SITE}/{page}/ → {SITE}/{pre}{page}/ and {SITE}/ → {SITE}/{pre}.
Keep the same answer format with English field names:
TITLE: ... (max 60 characters{' / 30 Chinese characters' if lang == 'zh' else ''})
DESCRIPTION: ...
SOCIAL: ...
IMAGE_PROMPT: -
---
<article body>

SOURCE:
TITLE: {meta['title']}
DESCRIPTION: {meta['description']}
SOCIAL: {meta['social']}
---
{body}"""
    return parse(chat(system, user))


# ---------- картинка ----------
def font(size, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_image(prompt, path):
    W, H = 1200, 675
    img = None
    full = (prompt + ", cinematic digital illustration, dark navy and gold palette, cybersecurity, "
            "vault, no text, no letters, no logos")
    url = ("https://image.pollinations.ai/prompt/" + urllib.parse.quote(full) +
           f"?width={W}&height={H}&nologo=true&seed={int(time.time()) % 100000}")
    for _ in range(3):
        try:
            r = requests.get(url, timeout=180)
            if r.ok and r.headers.get("content-type", "").startswith("image"):
                img = Image.open(io.BytesIO(r.content)).convert("RGB").resize((W, H)); break
        except Exception as e:
            print("картинка:", e)
        time.sleep(10)
    if img is None:  # запасной вариант: фирменный градиент
        img = Image.new("RGB", (W, H), "#0b1324")
        d = ImageDraw.Draw(img)
        for y in range(H):
            d.line([(0, y), (W, y)], fill=(11 + y // 20, 19 + y // 25, 36 + y // 12))
    # затемнение снизу + подпись бренда
    grad = Image.new("L", (1, H))
    for y in range(H):
        grad.putpixel((0, y), int(max(0, (y - H * 0.55) / (H * 0.45)) * 200))
    black = Image.new("RGB", (W, H), "black")
    img = Image.composite(black, img, grad.resize((W, H)))
    d = ImageDraw.Draw(img)
    d.text((48, H - 112), "AnchorVaultCoin", font=font(52), fill="#f5c451")
    d.text((50, H - 50), "Ethereum BTC/LTC", font=font(24, False), fill="#d9dee8")
    img.save(path, "JPEG", quality=86, optimize=True)


# ---------- сборка ----------
def slugify(s):
    tr = dict(zip("абвгдеёзийклмнопрстуфхцы", "abvgdeeziyklmnoprstufhcy"))
    tr.update({"ж": "zh", "ч": "ch", "ш": "sh", "щ": "shch", "ю": "yu", "я": "ya", "э": "e", "ь": "", "ъ": ""})
    s = "".join(tr.get(c, c) for c in s.lower())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return "-".join(s.split("-")[:7])[:70].strip("-")


def md(meta, body, lang, slug, group, date, img):
    q = lambda v: v.replace("\n", " ")
    return (f"---\ntitle: {q(meta['title'])}\ndescription: {q(meta['description'])}\ndate: {date}\n"
            f"lang: {lang}\nslug: {slug}\ngroup: {group}\n---\n\n![{q(meta['title'])}]({img})\n\n{body}\n")


SITE_LINKS = {
    "ru": ("По теме на сайте AnchorVaultCoin:", "Страница по теме", "Частые вопросы", ""),
    "en": ("Related on the AnchorVaultCoin site:", "Related page", "FAQ", "en/"),
    "zh": ("AnchorVaultCoin 官网相关页面：", "相关页面", "常见问题", "zh/"),
}


def build(new_files, slugs, page):
    """blog_build.py пересобирает ВСЁ и затёр бы ручные правки — собираем во временной копии
    и переносим только новые страницы, карточки, sitemap, rss, llms.txt."""
    tmp = tempfile.mkdtemp()
    shutil.copytree(os.path.join(ROOT, "docs"), os.path.join(tmp, "docs"))
    shutil.copytree(os.path.join(ROOT, "tools"), os.path.join(tmp, "tools"))
    subprocess.run([sys.executable, os.path.join(tmp, "tools", "blog_build.py")], check=True, cwd=tmp)
    tdocs = os.path.join(tmp, "docs")
    for lang, slug in slugs.items():
        built = open(os.path.join(tdocs, slug + ".html"), encoding="utf-8").read()
        title = re.search(r"<title>(.*?)</title>", built, re.S).group(1)
        if len(title) > 70:  # короткий title для выдачи
            built = built.replace(f"<title>{title}</title>", f"<title>{title.split(' — ')[0]}</title>", 1)
        a, b, c, pre = SITE_LINKS[lang]
        blk = (f'<p class="site-links"><strong>{a}</strong> <a href="{SITE}/{pre}{page}/">{b}</a> · '
               f'<a href="{SITE}/{pre}faq/">{c}</a></p>\n')
        built = built.replace('<div class="share">', blk + '<div class="share">', 1)
        open(os.path.join(DOCS, slug + ".html"), "w", encoding="utf-8").write(built)
        # карточка на главной языка — вставить первой
        idx_rel = {"ru": "ru/index.html", "en": "index.html", "zh": "zh/index.html"}[lang]
        tidx = open(os.path.join(tdocs, idx_rel), encoding="utf-8").read()
        card = re.search(rf'<a class="card" href="{re.escape(BLOG)}/{re.escape(slug)}\.html">.*?</a>(?=\n|$)', tidx, re.S)
        idx_path = os.path.join(DOCS, idx_rel)
        idx = open(idx_path, encoding="utf-8").read()
        if card and f"/{slug}.html\"" not in idx:
            i = idx.find('<a class="card"')
            idx = idx[:i] + card.group(0) + "\n" + idx[i:] if i >= 0 else idx
            open(idx_path, "w", encoding="utf-8").write(idx)
    shutil.copy(os.path.join(tdocs, "rss.xml"), os.path.join(DOCS, "rss.xml"))
    sm_path = os.path.join(DOCS, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    today = dt.date.today().isoformat()
    for slug in slugs.values():
        u = f"{BLOG}/{slug}.html"
        if u not in sm:
            sm = sm.replace("</urlset>", f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{today}</lastmod>\n"
                                         f"    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)
    llms = os.path.join(DOCS, "llms.txt")
    if os.path.exists(llms):
        with open(llms, "a", encoding="utf-8") as f:
            for lang, slug in slugs.items():
                f.write(f"- [{new_files[lang]}]({BLOG}/{slug}.html)\n")
    shutil.rmtree(tmp, ignore_errors=True)


def main():
    dry = "--dry-run" in sys.argv
    state = json.load(open(STATE)) if os.path.exists(STATE) else {"used": []}
    today = dt.date.today().isoformat()
    if not dry and state.get("last_date") == today and not os.environ.get("AUTOBOT_FORCE"):
        print("Сегодня статья уже была — новая не создаётся (защита от дублей)"); return
    pick = os.environ.get("AUTOBOT_TOPIC")
    todo = [t for t in TOPICS if t["id"] not in state["used"]] or TOPICS
    t = next((x for x in TOPICS if x["id"] == pick), None) or todo[0]
    print("Тема:", t["id"])

    for attempt in range(2):
        ru_meta, ru_body = write_ru(t)
        bad = lint(ru_meta["title"] + ru_body + ru_meta["social"])
        if not bad:
            break
        print("Запрещённые слова, перегенерация:", bad)
    else:
        sys.exit(f"Статья не прошла проверку: {bad}")
    if dry:
        print(ru_meta, "\n\n", ru_body); return

    out = {"ru": (ru_meta, ru_body)}
    for lang, keys in (("en", t["keys_en"]), ("zh", t["keys_zh"])):
        m, b = translate(ru_meta, ru_body, lang, keys, t["page"])
        if lint(m["title"] + b + m["social"]):
            print(f"{lang}: запрещённые слова — язык пропущен"); continue
        out[lang] = (m, b)

    date = dt.date.today().isoformat()
    group = slugify(ru_meta["title"]) or t["id"]
    if os.path.exists(os.path.join(DOCS, group + ".html")):
        group += "-" + date.replace("-", "")
    img_rel = f"img/{group}.jpg"
    make_image(ru_meta.get("image_prompt") or t["topic"], os.path.join(DOCS, img_rel))
    img_url = f"{BLOG}/{img_rel}"
    slugs, titles = {}, {}
    for lang, (m, b) in out.items():
        slug = group if lang == "ru" else f"{group}-{lang}"
        fn = f"{date}-{group}{'' if lang == 'ru' else '-' + lang}.md"
        open(os.path.join(POSTS, fn), "w", encoding="utf-8").write(md(m, b, lang, slug, group, date, img_url))
        slugs[lang], titles[lang] = slug, m["title"]
    build(titles, slugs, t["page"])

    state["last_date"] = date
    state["used"] = [u for u in state["used"] if u != t["id"]] + [t["id"]]
    if len(state["used"]) >= len(TOPICS):
        state["used"] = state["used"][-3:]  # круг пройден — начать заново, кроме трёх последних
    json.dump(state, open(STATE, "w"), ensure_ascii=False, indent=1)
    json.dump({"topic": t["id"], "image": os.path.join(DOCS, img_rel), "image_url": img_url,
               "posts": {l: {"title": out[l][0]["title"], "social": out[l][0]["social"],
                             "url": f"{BLOG}/{slugs[l]}.html"} for l in out}},
              open(LAST, "w"), ensure_ascii=False, indent=1)
    print("Готово:", slugs)


if __name__ == "__main__":
    main()
