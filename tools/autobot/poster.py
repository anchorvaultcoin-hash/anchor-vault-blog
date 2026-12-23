"""
Публикует последнюю статью бота (tools/autobot/last.json) в VK, MAX и Instagram
(Telegram — бот канала в anchor-vault-frontend, читает last.json отсюда).

Защита от дублей: журнал tools/autobot/posted.json — пара (ссылка, сеть) публикуется
ровно один раз; повторный запуск ничего не дублирует. Сеть без ключей пропускается.

Секреты (GitHub → Settings → Secrets → Actions):
  TG_BOT_TOKEN, TG_CHAT_ID            — бот-админ канала, chat_id вида @AnchorVaultCoin
  VK_TOKEN, VK_GROUP_ID               — токен пользователя-админа (wall, photos, offline), id группы числом
  IG_USER_ID, IG_TOKEN                — Instagram Business + Graph API (долгоживущий токен)
  MAX_BOT_TOKEN, MAX_CHAT_ID          — бот MAX (business.max.ru), админ канала; chat_id числом
"""
import json
import os
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
LAST = os.path.join(HERE, "last.json")
LOG = os.path.join(HERE, "posted.json")
E = os.environ.get


def utm(url, source, campaign="blog"):
    """Метка площадки для статистики: только сеть и тип поста, никаких данных о человеке."""
    return f"{url}{'&' if '?' in url else '?'}utm_source={source}&utm_medium=social&utm_campaign={campaign}"


def wait_live(url, minutes=10):
    for _ in range(minutes * 6):
        try:
            if requests.head(url, timeout=20, allow_redirects=True).status_code == 200:
                return True
        except Exception:
            pass
        time.sleep(10)
    return False


def tg(post, img):
    if not (E("TG_BOT_TOKEN") and E("TG_CHAT_ID")):
        return None
    cap = f"{post['title']}\n\n{post['social']}\n\n👉 {post['url']}"[:1024]
    r = requests.post(f"https://api.telegram.org/bot{E('TG_BOT_TOKEN')}/sendPhoto",
                      data={"chat_id": E("TG_CHAT_ID"), "caption": cap},
                      files={"photo": open(img, "rb")}, timeout=60)
    j = r.json()
    if not j.get("ok"):
        raise RuntimeError(j)
    return j["result"]["message_id"]


def vk(post, img):
    if not (E("VK_TOKEN") and E("VK_GROUP_ID")):
        return None
    api = lambda m, **p: requests.post(f"https://api.vk.ru/method/{m}",
                                       data={**p, "access_token": E("VK_TOKEN"), "v": "5.199"}, timeout=60).json()
    gid = E("VK_GROUP_ID").lstrip("-")
    link = utm(post["url"], "vk")
    att = link
    up = api("photos.getWallUploadServer", group_id=gid)
    if "response" in up:
        u = requests.post(up["response"]["upload_url"], files={"photo": open(img, "rb")}, timeout=60).json()
        s = api("photos.saveWallPhoto", group_id=gid, photo=u["photo"], server=u["server"], hash=u["hash"])
        if "response" in s:
            ph = s["response"][0]
            att = f"photo{ph['owner_id']}_{ph['id']},{link}"
    r = api("wall.post", owner_id=f"-{gid}", from_group=1,
            message=f"{post['title']}\n\n{post['social']}\n\n👉 {link}", attachments=att)
    if "response" not in r:
        raise RuntimeError(r)
    return r["response"]["post_id"]


def ig(post, img_url):
    if not (E("IG_USER_ID") and E("IG_TOKEN")):
        return None
    g = f"https://graph.facebook.com/v21.0/{E('IG_USER_ID')}"
    cap = f"{post['title']}\n\n{post['social']}\n\nСсылка на статью — в шапке профиля / blog.anchorvaultcoin.com"
    c = requests.post(f"{g}/media", data={"image_url": img_url, "caption": cap[:2200],
                                          "access_token": E("IG_TOKEN")}, timeout=60).json()
    if "id" not in c:
        raise RuntimeError(c)
    time.sleep(15)
    p = requests.post(f"{g}/media_publish", data={"creation_id": c["id"], "access_token": E("IG_TOKEN")}, timeout=60).json()
    if "id" not in p:
        raise RuntimeError(p)
    return p["id"]


def max_post(post, img_url):
    if not (E("MAX_BOT_TOKEN") and E("MAX_CHAT_ID")):
        return None
    text = f"{post['title']}\n\n{post['social']}\n\n👉 {post['url']}"[:4000]
    h = {"Authorization": E("MAX_BOT_TOKEN"), "Content-Type": "application/json"}
    u = f"https://platform-api.max.ru/messages?chat_id={E('MAX_CHAT_ID')}"
    r = requests.post(u, headers=h, timeout=60, json={"text": text, "attachments": [
        {"type": "image", "payload": {"url": img_url}}]})
    if r.status_code >= 400:  # картинка не принята — хотя бы текст со ссылкой
        r = requests.post(u, headers=h, timeout=60, json={"text": text})
    j = r.json()
    if r.status_code >= 400 or "message" not in j:
        raise RuntimeError(j)
    return j["message"].get("body", {}).get("mid", "ok")


def main():
    if not os.path.exists(LAST):
        sys.exit("нет last.json — публиковать нечего")
    last = json.load(open(LAST, encoding="utf-8"))
    log = json.load(open(LOG)) if os.path.exists(LOG) else {}
    post = last["posts"].get("ru") or next(iter(last["posts"].values()))
    url = post["url"]
    if not wait_live(url) or not wait_live(last["image_url"]):
        sys.exit(f"страница ещё не открылась: {url} — соцсети не трогаю")
    # Telegram и MAX публикует бот каналов в репозитории сайта (anchor-vault-frontend/bot/post_next.py) —
    # здесь не дублируем.
    for net, fn in (("vk", lambda: vk(post, last["image"])),
                    ("instagram", lambda: ig(post, last["image_url"]))):
        key = f"{url}|{net}"
        if key in log:
            print(net, "— уже опубликовано, пропуск"); continue
        try:
            rid = fn()
            if rid is None:
                print(net, "— нет ключей, пропуск"); continue
            log[key] = {"id": rid, "at": time.strftime("%Y-%m-%d %H:%M")}
            print(net, "— опубликовано", rid)
        except Exception as e:
            print(net, "— ошибка:", e)
        json.dump(log, open(LOG, "w"), ensure_ascii=False, indent=1)  # сохранять сразу после каждой сети


if __name__ == "__main__":
    main()
