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
import math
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
          r"penalt", r"##\s*5\s*[–-]\s*7", r"guaranteed (profit|return|safety)", r"罚款|惩",
          r"(Creator|создател)\w*\s+(этого\s+)?(сейфа|of the vault)", r"vault(['’]s)?\s+creator", r"(金库|保险库|保险箱)的?(创建者|Creator)",
          r"отмен\w*[^.\n]{0,70}(ключом|ключа|подписью)\s+Recovery", r"cancel\w*[^.\n]{0,70}(using|with|by)\s+(the\s+)?Recovery",
          r"слово\s+«?комисси"]

# ---------- модель ----------
def providers():
    """Бесплатные по умолчанию: Gemini (ключ aistudio.google.com), Groq; платный запасной — DeepSeek;
    последним — GitHub Models (без ключа, но не на всех аккаунтах отвечает)."""
    E = os.environ.get
    out = []
    if E("GEMINI_API_KEY"):
        for m in [E("AUTOBOT_MODEL") or "gemini-3.5-flash", "gemini-3.5-flash-lite", "gemini-flash-latest"]:
            out.append(("https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", E("GEMINI_API_KEY"), m, 64000))
    if E("GROQ_API_KEY"):
        out.append(("https://api.groq.com/openai/v1/chat/completions", E("GROQ_API_KEY"), "llama-3.3-70b-versatile", 32000))
    if E("DEEPSEEK_API_KEY"):
        out.append(("https://api.deepseek.com/chat/completions", E("DEEPSEEK_API_KEY"), "deepseek-chat", 8192))
    if E("GITHUB_TOKEN"):
        out.append(("https://models.github.ai/inference/chat/completions", E("GITHUB_TOKEN"), "openai/gpt-4.1", 8000))
    return out


def chat(system, user, max_tokens=16000):
    prov = providers()
    if not prov:
        sys.exit("Нет ключа модели: добавьте секрет GEMINI_API_KEY (бесплатно, aistudio.google.com)")
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for attempt in range(4):
        for url, key, model, cap in prov:
            r = None
            try:
                r = requests.post(url, timeout=300, allow_redirects=False,
                                  json={"model": model, "temperature": 0.7, "max_tokens": min(max_tokens, cap), "messages": msgs},
                                  headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
                print("модель:", model, r.status_code)
                c = r.json()["choices"][0]
                txt, end = (c["message"]["content"] or "").strip(), c.get("finish_reason")
                if end not in (None, "stop"):  # модель упёрлась в предел и замолчала на полуслове
                    print("  ответ не закончен:", end, len(txt))
                    max_tokens = min(max_tokens * 2, 64000) if end == "length" else max_tokens
                    continue
                if len(txt) > 200:
                    return txt
            except Exception as e:
                print("  нет ответа:", str(e)[:120], getattr(r, "text", "")[:200])
        time.sleep(90)  # 503 «высокая нагрузка» у бесплатного тарифа обычно проходит за минуту-две
    sys.exit("Ни одна модель не ответила")


HEADER_FMT = """Ответ строго в формате:
TITLE: <заголовок до 60 символов, главный ключ в начале>
DESCRIPTION: <описание 120–160 символов>
SOCIAL: <анонс для соцсетей 300–600 символов, живой, 2–4 эмодзи, без ссылок и хэштегов>
IMAGE_PROMPT: <одна строка на английском: сцена для иллюстрации, без текста и логотипов>
---
<текст статьи в Markdown, без заголовка H1>"""

def parse(out):
    out = sanitize(out.replace("\r", ""))
    if "\n---" in out:
        head, _, body = out.partition("\n---")
    else:  # модель забыла разделитель: тело — всё после строки IMAGE_PROMPT
        m = re.search(r"^\W*IMAGE_PROMPT\W*:.*$", out, re.M)
        head, body = (out[:m.end()], out[m.end():]) if m else (out, "")
    meta = {}
    for line in head.splitlines():
        m = re.match(r"\s*\**(TITLE|DESCRIPTION|SOCIAL|IMAGE_PROMPT)\**\s*:\s*(.+)", line)
        if m:
            meta[m.group(1).lower()] = m.group(2).strip().strip('"«»')
    body = re.sub(r"^\s*#\s+.+\n", "", body.strip())  # убрать H1, если модель всё же написала
    if not all(k in meta for k in ("title", "description", "social")) or len(body) < 1500:
        raise ValueError(f"модель вернула неполный ответ: поля {sorted(meta)}, тело {len(body)} симв.: {out[:300]!r}")
    return meta, body


CLOSING = {"ru": r"вывод|итог|главное|заключени", "en": r"conclusion|takeaway|bottom line|summary|final", "zh": r"结论|总结|小结|结语"}


def unfinished(body, lang="ru", src=None, link=""):
    """Почему статью нельзя публиковать: оборвана, нет вывода, перевод короче исходника. Пусто — всё на месте."""
    lines = [x.strip() for x in body.strip().splitlines() if x.strip()]
    h2 = [x for x in lines if x.startswith("## ")]
    if not re.search(r"[.!?…»”\")\]*。！？）]$", lines[-1]):
        return "оборвана: …" + lines[-1][-60:]
    if len(h2) < 4 or not re.search(CLOSING[lang], h2[-1], re.I):
        return "нет вывода, последний раздел: " + (h2[-1] if h2 else "—")
    if link and link not in body:
        return "нет ссылки на источник"
    if src:
        n = len(re.findall(r"^## ", src, re.M))
        if abs(len(h2) - n) > 1:
            return f"разделов {len(h2)}, в исходнике {n}"
        k = len(body) / max(len(src), 1)
        if not (0.2 < k < 0.9 if lang == "zh" else 0.6 < k < 1.7):
            return f"длина перевода {k:.2f} от исходника"
    return ""


def fees_ok(text):
    """Назвал комиссию экстренных операций — назови и обычную: 0,5 %."""
    big = r"\b(10|15|20)\s?%"
    fee = r"комисси|\bfees?\b|费"
    near = re.search(rf"({fee})[^\n]{{0,120}}{big}|{big}[^\n]{{0,120}}({fee})", text, re.I)
    return not near or bool(re.search(r"\b0[.,]5\s?%", text))


FIX = [(r"\bвладельц(ами|ам|ах|ев|ы)\b", lambda m: {"ами": "пользователями", "ам": "пользователям", "ах": "пользователях",
                                                    "ев": "пользователей", "ы": "пользователи"}[m.group(1)]),
       (r"\bвладельц(а|у|ем|е)\b", lambda m: "пользовател" + {"а": "я", "у": "ю", "ем": "ем", "е": "е"}[m.group(1)]),
       (r"\bвладелец\b", lambda m: "пользователь"), (r"\bВладелец\b", lambda m: "Пользователь"),
       (r"\bВладельц(ы)\b", lambda m: "Пользователи"),
       (r"\bштраф(ом|а|у|ы|ов)?\b", lambda m: "комиссия" if not m.group(1) else
            {"ом": "комиссией", "а": "комиссии", "у": "комиссии", "ы": "комиссии", "ов": "комиссий"}[m.group(1)]),
       (r"AnchorVault(?!Coin)", lambda m: "AnchorVaultCoin"), (r"\(?\bUTXO\b\)?[-‑]?", lambda m: ""), (r"(?<=\S)  +(?=\S)", lambda m: " "),
       (r"\bpenalt(y|ies)\b", lambda m: "fee" if m.group(1) == "y" else "fees")]


def sanitize(text):
    for pat, rep in FIX:
        text = re.sub(pat, rep, text)
    return text


def lists(body):
    """Перед списком нужна пустая строка, иначе страница покажет его сплошным абзацем."""
    item, out = r"\s{0,3}(?:[*+-]|\d+[.)])\s+\S", []
    for line in body.split("\n"):
        if re.match(item, line) and out and out[-1].strip() and not re.match(item + r"|\s{2,}\S|\s*[|>#]", out[-1]):
            out.append("")
        out.append(line)
    return "\n".join(out)


def tidy(body):
    """Голые адреса → ссылки, хвосты utm_ → вон, пустая строка перед списком."""
    body = lists(body)
    body = re.sub(r"[?&]utm_[^)\s]*", "", body)
    body = re.sub(r"(?<![\(\[<\w/])(https?://[^\s)<>\]]*[\w/])", lambda m: f"[{m.group(1).split('//')[1].strip('/')}]({m.group(1)})", body)
    return re.sub(r"\((https?://[^\s)]+)\)", lambda m: m.group(0) if m.string[m.start() - 1] == "]" else
                  f"([{m.group(1).split('//')[1].strip('/')}]({m.group(1)}))", body)


def lint(text):
    return [p for p in BANNED if re.search(p, text, re.I)] + ([] if fees_ok(text) else ["комиссия 10–20 % без обычной 0,5 %"])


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
чек-лист (5–7 пунктов, в заголовке число не писать) → короткий вывод, последний раздел назови «## Вывод». Подзаголовки H2 (##), абзацы короткие, списки где уместно.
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


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        if cur and d.textlength(cur + " " + w, font=f) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def make_image(title, path, kind="topic"):
    """Фирменная обложка: рисуем сами — без сторонних генераторов (они ставят водяной знак и выдают кашу из букв)."""
    W, H, S = 1200, 675, 2  # рисуем вдвое крупнее и уменьшаем: гладкие края
    seed = sum(map(ord, title))
    accent = "#e0584f" if kind == "hack" else ["#4fa3e0", "#3fb68b", "#9b7fe0"][seed % 3]
    img = Image.new("RGB", (W * S, H * S), "#0a1222")
    d = ImageDraw.Draw(img)
    for y in range(H * S):
        k = y / (H * S)
        d.line([(0, y), (W * S, y)], fill=(int(10 + 8 * k), int(18 + 14 * k), int(34 + 28 * k)))
    cx, cy = 940 * S, 320 * S
    glow = Image.new("L", img.size, 0)
    ImageDraw.Draw(glow).ellipse([cx - 330 * S, cy - 330 * S, cx + 330 * S, cy + 330 * S], fill=70)
    img.paste(Image.new("RGB", img.size, accent), mask=glow.filter(ImageFilter.GaussianBlur(90 * S)))
    d = ImageDraw.Draw(img)
    gold, dark, mid = "#f5c451", "#101b31", "#1b2a49"
    ring = lambda r, fill, line, w: d.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], fill=fill, outline=line, width=w * S)
    ring(222, mid, gold, 7); ring(186, dark, "#33466e", 4)
    for i in range(12):  # болты дверцы
        an = math.radians(i * 30 + seed % 30)
        x, y = cx + 204 * S * math.cos(an), cy + 204 * S * math.sin(an)
        d.ellipse([x - 7 * S, y - 7 * S, x + 7 * S, y + 7 * S], fill=gold)
    for i in range(3):  # штурвал
        an = math.radians(i * 60 + seed % 60)
        dx, dy = 140 * S * math.cos(an), 140 * S * math.sin(an)
        d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=gold, width=13 * S)
        for q in (1, -1):
            d.ellipse([cx + q * dx - 16 * S, cy + q * dy - 16 * S, cx + q * dx + 16 * S, cy + q * dy + 16 * S], fill=gold)
    ring(98, None, gold, 11); ring(46, dark, gold, 8)
    d.ellipse([cx - 13 * S, cy - 20 * S, cx + 13 * S, cy + 6 * S], fill=accent)  # замочная скважина
    d.polygon([(cx - 7 * S, cy), (cx + 7 * S, cy), (cx + 12 * S, cy + 26 * S), (cx - 12 * S, cy + 26 * S)], fill=accent)
    for size in (58, 52, 46, 40, 34):
        f = font(size * S); lines = wrap(d, title, f, 590 * S)
        if len(lines) * size * 1.25 <= 400 and all(d.textlength(x, font=f) <= 600 * S for x in lines):
            break
    d.rectangle([56 * S, 78 * S, 136 * S, 85 * S], fill=accent)
    y = 112 * S
    for x in lines:
        d.text((56 * S, y), x, font=f, fill="#f3f5fa"); y += int(size * 1.25 * S)
    d.text((56 * S, 556 * S), "AnchorVaultCoin", font=font(40 * S), fill=gold)
    d.text((58 * S, 608 * S), "Ethereum BTC/LTC", font=font(20 * S, False), fill="#b9c3d6")
    img.resize((W, H), Image.LANCZOS).save(path, "JPEG", quality=90, optimize=True)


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
    # "read also" links for the new article; a failure here must not stop the publication
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "related.py")], check=False)


DRAFTS_URL = "https://raw.githubusercontent.com/anchorvaultcoin-hash/anchor-vault-frontend/main/bot/drafts.json"
COMMON = {"Crypto", "Bitcoin", "Ethereum", "Hack", "Hacker", "Hackers", "Exploit", "After", "With", "From", "Says",
          "Million", "Billion", "Users", "Wallet", "Wallets", "Attack", "Attacker", "Stolen", "Funds", "DeFi", "North",
          "Korean", "Lazarus", "Phishing", "Scam", "This", "That", "What", "How", "Why", "Over", "Into", "Their", "Drained"}


def names(title):
    return {w.strip("’'\".,:;()") for w in title.split() if w[:1].isupper() and len(w) > 3} - COMMON


def pick_hack(state):
    """Свежая новость о взломе из сборщика (bot/drafts.json в репо сайта), ещё не разобранная
    и не о том же инциденте, что недавние разборы."""
    try:
        drafts = requests.get(DRAFTS_URL, timeout=30).json()
    except Exception as e:
        print("сборщик недоступен:", e); return None
    since = (dt.date.today() - dt.timedelta(days=6)).isoformat()
    used = set(state.get("hack_links", []))
    recent = set().union(*[set(n) for n in state.get("hack_names", [])[-12:]]) if state.get("hack_names") else set()
    for d in sorted(drafts, key=lambda x: x.get("collected", ""), reverse=True):
        if d.get("collected", "") < since or d["link"] in used or (names(d["title"]) & recent):
            continue
        try:
            html_ = requests.get(d["link"], timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text
        except Exception:
            continue
        txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html_, flags=re.S | re.I)
        paras = [re.sub(r"<[^>]+>", " ", p_) for p_ in re.findall(r"<p[^>]*>(.*?)</p>", txt, re.S | re.I)]
        text = re.sub(r"\s+", " ", " ".join(paras)).strip()
        if len(text) < 800:
            continue
        related = [x["title"] for x in drafts if names(x["title"]) & names(d["title"]) and x["link"] != d["link"]][:6]
        return {"draft": d, "text": text[:7000], "related": related}
    return None


def write_hack(h):
    d = h["draft"]
    system = ("Ты — главный редактор блога AnchorVaultCoin о безопасности криптовалюты. Пишешь по-русски подробные, "
              "интересные разборы свежих взломов. Факты об инциденте берёшь ТОЛЬКО из присланного текста источника "
              "(не копируешь его, пересказываешь своими словами); чего там нет — не утверждаешь, пишешь «по данным "
              "источника» и «детали уточняются». Факты о проекте — только из списка ниже.\n\n" + FACTS)
    user = f"""Напиши разбор свежего инцидента (1200–1600 слов).
Источник: {d['source']} — {d['title']} ({d['link']}), дата: {d.get('date','')}.
Другие заголовки по теме: {'; '.join(h['related']) or '—'}

Структура: что случилось (коротко, с цифрами из источника) → как, по имеющимся данным, сработала атака →
корень проблемы (одна точка отказа, подмена интерфейса, украденные ключи и т.п.) → жизненная ситуация: как такое
бьёт по обычному пользователю / DAO / бирже (вымышленный пример, явно как пример) → что изменил бы подход
AnchorVaultCoin и чего он НЕ решает (если механизм атаки не связан с хранением ключей — честно скажи) →
практические шаги (5–7 пунктов, в заголовке число не писать) → последний раздел «## Вывод». Подзаголовки H2 (##). После вывода строка «Источник: [{d['source']}]({d['link']})».
Один раз дай ссылку на {SITE}/security/ и один раз на {SITE}/ .
Ключевые фразы (естественно, 1–2 раза): защита криптовалюты от кражи, защита активов при компрометации кошелька, некастодиальный криптовалютный сейф.

ТЕКСТ ИСТОЧНИКА (только для фактов):
{h['text']}

{HEADER_FMT}"""
    return parse(chat(system, user))


HACK_TOPIC = {"id": "hack", "page": "security",
              "keys_en": ["protect crypto from theft", "wallet compromise protection", "non-custodial crypto vault"],
              "keys_zh": ["防止加密货币被盗", "钱包被盗后的资产保护"]}


def main():
    dry = "--dry-run" in sys.argv
    state = json.load(open(STATE)) if os.path.exists(STATE) else {"used": []}
    today = dt.date.today().isoformat()
    if not dry and state.get("last_date") == today and not os.environ.get("AUTOBOT_FORCE"):
        print("Сегодня статья уже была — новая не создаётся (защита от дублей)"); return
    pick = os.environ.get("AUTOBOT_TOPIC")
    todo = [t for t in TOPICS if t["id"] not in state["used"]] or TOPICS
    t = next((x for x in TOPICS if x["id"] == pick), None) or todo[0]
    hack = None
    # чередование: после плановой статьи — разбор свежего взлома из сборщика (если есть)
    if pick == "hack" or (not pick and state.get("last_kind") != "hack"):
        hack = pick_hack(state)
    if hack:
        t = HACK_TOPIC
        print("Разбор взлома:", hack["draft"]["title"])
    else:
        print("Тема:", t["id"])

    for attempt in range(3):
        try:
            ru_meta, ru_body = write_hack(hack) if hack else write_ru(t)
        except ValueError as e:
            print("Перегенерация:", e); bad = ["format"]; continue
        bad = lint(ru_meta["title"] + ru_body + ru_meta["social"])
        cut = unfinished(ru_body, "ru", link=hack["draft"]["link"].split("?")[0] if hack else "")
        if cut:
            bad = bad + [cut]
        if not bad:
            break
        print("Перегенерация:", bad)
    else:
        sys.exit(f"Статья не прошла проверку: {bad}")
    if dry:
        print(ru_meta, "\n\n", ru_body); return

    out = {"ru": (ru_meta, ru_body)}
    for lang, keys in (("en", t["keys_en"]), ("zh", t["keys_zh"])):
        for attempt in range(3):
            try:
                m, b = translate(ru_meta, ru_body, lang, keys, t["page"])
            except ValueError as e:
                print(f"{lang}: перевод заново:", e); continue
            why = lint(m["title"] + b + m["social"]) + [x for x in [unfinished(b, lang, src=ru_body)] if x]
            if not why:
                out[lang] = (m, b); break
            print(f"{lang}: перевод заново:", why)
        else:
            print(f"{lang}: язык пропущен")

    date = dt.date.today().isoformat()
    group = slugify(ru_meta["title"]) or t["id"]
    if os.path.exists(os.path.join(DOCS, group + ".html")):
        group += "-" + date.replace("-", "")
    kind = "hack" if hack else "topic"
    img_rel = f"img/{group}.jpg"
    make_image(ru_meta["title"], os.path.join(DOCS, img_rel), kind)
    img_url = f"{BLOG}/{img_rel}"
    img_en = img_url
    if "en" in out:  # английская обложка — для EN и ZH (китайского шрифта на сервере нет)
        make_image(out["en"][0]["title"], os.path.join(DOCS, f"img/{group}-en.jpg"), kind)
        img_en = f"{BLOG}/img/{group}-en.jpg"
    slugs, titles = {}, {}
    for lang, (m, b) in out.items():
        slug = group if lang == "ru" else f"{group}-{lang}"
        fn = f"{date}-{group}{'' if lang == 'ru' else '-' + lang}.md"
        open(os.path.join(POSTS, fn), "w", encoding="utf-8").write(md(m, tidy(b), lang, slug, group, date, img_url if lang == "ru" else img_en))
        slugs[lang], titles[lang] = slug, m["title"]
    build(titles, slugs, t["page"])

    state["last_date"] = date
    state["last_kind"] = "hack" if hack else "topic"
    if hack:
        state["hack_links"] = (state.get("hack_links", []) + [hack["draft"]["link"]])[-200:]
        state["hack_names"] = (state.get("hack_names", []) + [sorted(names(hack["draft"]["title"]))])[-30:]
    elif t["id"] in [x["id"] for x in TOPICS]:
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
