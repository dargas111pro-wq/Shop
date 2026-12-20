import os, json, hmac, hashlib, sqlite3, html, time, asyncio, contextlib, logging, re, secrets
from urllib.parse import parse_qsl
from aiohttp import web
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import (InlineKeyboardMarkup, InlineKeyboardButton,
                           WebAppInfo, MenuButtonWebApp)

TOKEN = (os.getenv("BOT_TOKEN") or os.getenv("API_TOKEN") or "").strip()
ADMINS = {int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()}
URL = os.getenv("WEBAPP_URL", "").strip()
PORT = int(os.getenv("PORT", "8080"))
D = os.path.dirname(os.path.abspath(__file__))
logging.basicConfig(level=logging.INFO)
if not TOKEN:
    logging.error("Не задан BOT_TOKEN (или API_TOKEN) — бот работать не будет")
if not URL.startswith("https://"):
    logging.warning("WEBAPP_URL не задан или не https: кнопка мини-приложения отключена")

DD = os.getenv("DATA_DIR", D)
os.makedirs(DD, exist_ok=True)
db = sqlite3.connect(os.path.join(DD, "shop.db"), check_same_thread=False)
db.row_factory = sqlite3.Row
db.execute("PRAGMA journal_mode=WAL")
db.executescript("""
create table if not exists users(id integer primary key,name text,uname text,avatar text,points integer default 0,admin integer default 0);
create table if not exists products(id integer primary key autoincrement,name text,cat text,price integer,stock integer,photo text);
create table if not exists orders(id integer primary key autoincrement,uid integer,items text,total integer,phone text,addr text,status text default 'new',ts integer);
create table if not exists giveaways(id integer primary key autoincrement,title text,text text,prize text,ts integer);
create table if not exists settings(key text primary key,value text);
create table if not exists reviews(id integer primary key autoincrement,pid integer,uid integer,uname text,rating integer,text text,ts integer,status text default 'ok');
create table if not exists point_logs(id integer primary key autoincrement,uid integer,delta integer,reason text,ts integer);
create table if not exists promos(code text primary key,uid integer,value integer,used integer default 0,ts integer);
create table if not exists favs(uid integer,pid integer,primary key(uid,pid));
""")

# --- миграции старой БД (колонки добавляются автоматически) ---
def add_col(table, col, ddl):
    cols = {r["name"] for r in db.execute("PRAGMA table_info(%s)" % table)}
    if col not in cols:
        db.execute("ALTER TABLE %s ADD COLUMN %s %s" % (table, col, ddl))

for c, d in (("ref", "integer"), ("rname", "text"), ("phone", "text"), ("addr", "text")):
    add_col("users", c, d)
for c, d in (("description", "text default ''"), ("flavors", "text default '[]'")):
    add_col("products", c, d)
for c, d in (("bonus", "integer default 0"), ("rname", "text"), ("payment", "text"),
             ("subtotal", "integer default 0"), ("discount", "integer default 0"),
             ("promo", "text"), ("promo_code", "text"), ("issued_code", "text"), ("gift", "text")):
    add_col("orders", c, d)
db.commit()

DEFAULT_SETTINGS = {
    "promo_enabled": "1",          # акция включена
    "promo_title": "Жидкость в подарок",
    "promo_min_total": "2000",     # минимальная сумма заказа для акции
    "promo_discount": "10",        # скидка % вместо подарка
    "promo_points": "100",         # бонусы за отказ от подарка
    "promo_value": "10",           # промокод % за отказ от подарка
    "promo_gift_cat": "Жидкости",  # категория товаров для подарка
}

def q(sql, *a):
    return [dict(r) for r in db.execute(sql, a).fetchall()]

def one(sql, *a):
    r = db.execute(sql, a).fetchone()
    return dict(r) if r else None

def ex(sql, *a):
    c = db.execute(sql, a); db.commit(); return c.lastrowid

def setting(key, default=""):
    r = one("select value from settings where key=?", key)
    return r["value"] if r else default

def set_setting(key, value):
    ex("insert into settings(key,value) values(?,?) on conflict(key) do update set value=excluded.value",
       key, str(value))

LV = [("Бронза", 0, 0), ("Серебро", 15000, 3), ("Золото", 40000, 5)]  # (название, сумма покупок ₽, скидка %)
BOT_USER = {}

def level(uid):
    s = q("select coalesce(sum(total),0) t from orders where uid=? and status='done'", uid)[0]["t"]
    return s, max(j for j, l in enumerate(LV) if s >= l[1])

def parse_flavors(raw):
    try:
        v = json.loads(raw or "[]")
    except Exception:
        v = [x.strip() for x in str(raw or "").split(",")]
    if not isinstance(v, list): v = [v]
    out = []
    for x in v:
        x = str(x).strip()
        if x and x not in out: out.append(x)
    return out

def product_view(p):
    d = dict(p)
    d["flavors"] = parse_flavors(d.get("flavors"))
    d["description"] = d.get("description") or ""
    r = q("select coalesce(round(avg(rating),1),0) r,count(*) c from reviews where pid=? and status='ok'", d["id"])[0]
    d["rating"] = r["r"]; d["reviews"] = r["c"]
    return d

def promo_cfg():
    return {
        "enabled": setting("promo_enabled", "1") == "1",
        "title": setting("promo_title", DEFAULT_SETTINGS["promo_title"]),
        "min_total": int(setting("promo_min_total", "2000") or 0),
        "discount": int(setting("promo_discount", "10") or 0),
        "points": int(setting("promo_points", "100") or 0),
        "promo_value": int(setting("promo_value", "10") or 0),
        "gift_cat": setting("promo_gift_cat", "Жидкости"),
    }

def new_promo(uid, value):
    code = secrets.token_hex(3).upper()
    while one("select 1 from promos where code=?", code):
        code = secrets.token_hex(3).upper()
    ex("insert into promos(code,uid,value,used,ts) values(?,?,?,0,?)", code, uid, int(value), int(time.time()))
    return code

J = lambda d, s=200: web.json_response(d, status=s)

def auth(init):
    """Проверка подписи Telegram.WebApp.initData + защита от старых данных."""
    if not init: return None
    d = dict(parse_qsl(init, keep_blank_values=True))
    h = d.pop("hash", "")
    d.pop("signature", None)          # signature не участвует в data_check_string
    if not h or "user" not in d or "auth_date" not in d: return None
    try:
        if time.time() - int(d["auth_date"]) > 86400: return None
    except (TypeError, ValueError):
        return None
    s = "\n".join(f"{k}={v}" for k, v in sorted(d.items()))
    k = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc = hmac.new(k, s.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(calc, h): return None
    try:
        return json.loads(d["user"])
    except json.JSONDecodeError:
        return None

bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# ---------------------------------------------------------------- расчёт заказа
def calc_order(uid, payload):
    """Единственный источник правды по цене. Возвращает err либо разобранный заказ."""
    items, subtotal = [], 0
    for raw in payload.get("items") or []:
        try:
            pid = int(raw.get("id")); qty = int(raw.get("qty"))
        except Exception:
            return {"err": "Некорректный состав заказа"}
        if qty < 1 or qty > 999:
            return {"err": "Некорректное количество"}
        p = one("select * from products where id=?", pid)
        if not p: return {"err": "Товар не найден"}
        if p["stock"] < qty:
            return {"err": "Недостаточно товара: " + p["name"]}
        flavor = str(raw.get("flavor") or "").strip()
        flavors = parse_flavors(p["flavors"])
        if flavor and flavors and flavor not in flavors:
            return {"err": "Вариант недоступен: " + p["name"]}
        price = int(p["price"])
        items.append({"id": pid, "n": p["name"], "q": qty, "p": price, "f": flavor})
        subtotal += price * qty
    if not items:
        return {"err": "Корзина пуста"}

    cfg = promo_cfg()
    _, lv = level(uid)
    lv_disc = subtotal * LV[lv][2] // 100
    after = subtotal - lv_disc

    g = payload.get("gift") or {}
    gtype = str(g.get("type") or "")
    gift, gift_disc, reward = None, 0, None

    if gtype:
        if not cfg["enabled"]:
            return {"err": "Акция временно недоступна"}
        if subtotal < cfg["min_total"]:
            return {"err": "Акция действует от %d ₽" % cfg["min_total"]}

    if gtype == "gift":
        try: gid = int(g.get("product_id") or 0)
        except Exception: gid = 0
        gp = one("select * from products where id=?", gid)
        if not gp: return {"err": "Подарочный товар не найден"}
        if (gp["cat"] or "").strip().lower() != cfg["gift_cat"].strip().lower():
            return {"err": "Этот товар не участвует в акции"}
        if gp["stock"] < 1: return {"err": "Подарочный товар закончился"}
        gflavors = parse_flavors(gp["flavors"])
        gflavor = str(g.get("flavor") or "").strip()
        if gflavors and gflavor not in gflavors:
            return {"err": "Выберите вкус подарка"}
        if any(i["id"] == gid for i in items):
            return {"err": "Этот товар уже есть в заказе"}
        gift = {"id": gid, "n": gp["name"], "q": 1, "p": 0, "f": gflavor, "gift": 1}
    elif gtype == "discount":
        gift_disc = after * cfg["discount"] // 100
    elif gtype == "none":
        reward = str(g.get("reward") or "promo")
        if reward not in ("promo", "points"):
            return {"err": "Некорректный выбор"}

    payable = after - gift_disc

    used_code, code_disc = None, 0
    raw_code = str(payload.get("promo_code") or "").strip().upper()
    if raw_code:
        pr = one("select * from promos where code=? and uid=? and used=0", raw_code, uid)
        if pr:
            used_code = pr["code"]
            code_disc = payable * int(pr["value"]) // 100
            payable -= code_disc

    pts = (one("select points from users where id=?", uid) or {}).get("points", 0) or 0
    spend = min(pts, payable * 15 // 100) if payload.get("spend") else 0
    total = max(0, payable - spend)

    return {"items": items, "subtotal": subtotal, "lv": lv, "lv_disc": lv_disc,
            "gift": gift, "gift_disc": gift_disc, "reward": reward, "cfg": cfg,
            "code": used_code, "code_disc": code_disc, "spend": spend, "total": total}

# ---------------------------------------------------------------- api
async def api(r):
    try:
        b = await r.json()
    except Exception:
        return J({"err": "bad json"}, 400)
    try:
        return await handle(b or {})
    except Exception:
        logging.exception("API error")
        return J({"err": "Внутренняя ошибка сервера"}, 500)

async def handle(b):
    u = auth(b.get("init", ""))
    if not u: return J({"err": "auth"}, 401)
    uid = u["id"]; a = b.get("act")
    ex("insert or ignore into users(id,name,uname) values(?,?,?)", uid, u.get("first_name", ""), u.get("username", ""))
    adm = uid in ADMINS or bool(q("select 1 from users where id=? and admin=1", uid))

    # ---------------- init ----------------
    if a == "init":
        sp, lv = level(uid)
        fr = q("select count(*) c from users where ref=?", uid)[0]["c"]
        ea = q("select coalesce(sum(delta),0) t from point_logs where uid=? and reason='Бонус за приглашение'", uid)[0]["t"]
        sold = {}
        for o in q("select items from orders where status!='cancel'"):
            try: its = json.loads(o["items"])
            except Exception: continue
            for i in its:
                if i.get("gift"): continue
                sold[i["id"]] = sold.get(i["id"], 0) + int(i.get("q", 0))
        prods = [product_view(p) for p in q("select * from products order by id desc")]
        for p in prods: p["sold"] = sold.get(p["id"], 0)
        reviews = {}
        for r in q("select pid,uid,uname,rating,text,ts from reviews where status='ok' order by id desc limit 300"):
            reviews.setdefault(r["pid"], []).append(dict(r))
        cfg = promo_cfg()
        gifts = [{"id": p["id"], "name": p["name"], "photo": p["photo"], "price": p["price"],
                  "stock": p["stock"], "flavors": p["flavors"]}
                 for p in prods
                 if (p["cat"] or "").strip().lower() == cfg["gift_cat"].strip().lower() and p["stock"] > 0]
        return J({"spent": sp, "lv": lv, "levels": LV, "bot": BOT_USER.get("n", ""), "friends": fr, "earned": ea,
                  "me": q("select * from users where id=?", uid)[0], "tg_photo": u.get("photo_url"), "admin": adm,
                  "products": prods, "favs": [r["pid"] for r in q("select pid from favs where uid=?", uid)],
                  "giveaways": q("select * from giveaways order by id desc"),
                  "orders": q("select * from orders where uid=? and (ts>? or status in ('new','work')) order by id desc", uid, int(time.time()) - 30 * 86400),
                  "reviews": reviews,
                  "point_logs": q("select delta,reason,ts from point_logs where uid=? order by id desc limit 50", uid),
                  "promos": q("select code,value,used,ts from promos where uid=? order by ts desc limit 20", uid),
                  "promo": dict(cfg, gifts=gifts)})

    # ---------------- избранное ----------------
    if a == "fav":
        pid = int(b.get("id") or 0)
        if q("select 1 from favs where uid=? and pid=?", uid, pid):
            ex("delete from favs where uid=? and pid=?", uid, pid)
        else:
            ex("insert into favs(uid,pid) values(?,?)", uid, pid)
        return J({"ok": 1})
    if a == "fav_clear":
        ex("delete from favs where uid=?", uid)
        return J({"ok": 1, "favs": []})

    # ---------------- профиль ----------------
    if a == "avatar":
        if not str(b.get("img", "")).startswith("data:image/"): return J({"err": "bad"}, 400)
        ex("update users set avatar=? where id=?", b["img"][:400000], uid); return J({"ok": 1})
    if a == "contacts":
        ex("update users set rname=?,phone=?,addr=? where id=?",
           str(b.get("rname", ""))[:60], str(b.get("phone", ""))[:30], str(b.get("addr", ""))[:300], uid)
        return J({"ok": 1})

    # ---------------- отзыв ----------------
    if a == "review_add":
        pid = int(b.get("pid") or 0)
        if not one("select id from products where id=?", pid): return J({"err": "Товар не найден"})
        bought = False
        for o in q("select items from orders where uid=? and status='done'", uid):
            try: its = json.loads(o["items"])
            except Exception: continue
            if any(int(i.get("id", 0)) == pid for i in its): bought = True; break
        if not bought: return J({"err": "Отзыв можно оставить после выполненного заказа"})
        rating = max(1, min(5, int(b.get("rating") or 5)))
        text = str(b.get("text") or "").strip()[:1000]
        old = one("select id from reviews where pid=? and uid=?", pid, uid)
        if old:
            ex("update reviews set rating=?,text=?,ts=?,status='ok' where id=?", rating, text, int(time.time()), old["id"])
        else:
            ex("insert into reviews(pid,uid,uname,rating,text,ts,status) values(?,?,?,?,?,?,'ok')",
               pid, uid, u.get("first_name", ""), rating, text, int(time.time()))
        return J({"ok": 1})

    # ---------------- заказ ----------------
    if a == "order":
        res = calc_order(uid, b)
        if res.get("err"): return J({"err": res["err"]})
        phone = str(b.get("phone") or "").strip()[:30]
        addr = str(b.get("addr") or "").strip()[:300]
        rname = str(b.get("rname") or "").strip()[:60]
        if not phone or not addr: return J({"err": "Укажите телефон и адрес доставки"})
        cfg = res["cfg"]
        issued = ""
        if res["reward"] == "points":
            ex("update users set points=points+? where id=?", cfg["points"], uid)
            ex("insert into point_logs(uid,delta,reason,ts) values(?,?,?,?)",
               uid, cfg["points"], "Бонусы за отказ от подарка", int(time.time()))
        if res["reward"] == "promo":
            issued = new_promo(uid, cfg["promo_value"])
        if res["spend"]:
            ex("update users set points=points-? where id=?", res["spend"], uid)
            ex("insert into point_logs(uid,delta,reason,ts) values(?,?,?,?)",
               uid, -res["spend"], "Оплата бонусами", int(time.time()))
        for i in res["items"]:
            ex("update products set stock=stock-? where id=?", i["q"], i["id"])
        if res["gift"]:
            ex("update products set stock=stock-1 where id=?", res["gift"]["id"])
        all_items = res["items"] + ([res["gift"]] if res["gift"] else [])
        promo_txt = ""
        if res["gift"]:
            promo_txt = "Подарок: " + res["gift"]["n"] + ((" (" + res["gift"]["f"] + ")") if res["gift"]["f"] else "")
        elif res["gift_disc"]:
            promo_txt = "Скидка по акции: %d%%" % cfg["discount"]
        elif res["reward"]:
            promo_txt = ("Отказ от подарка: бонусы +%d" % cfg["points"]) if res["reward"] == "points" else \
                        ("Отказ от подарка: промокод %s" % issued)
        gift_txt = res["gift"]["n"] if res["gift"] else ""
        total_disc = res["lv_disc"] + res["gift_disc"] + res["code_disc"]
        oid = ex("insert into orders(uid,items,total,phone,addr,ts,bonus,rname,payment,subtotal,discount,promo,promo_code,issued_code,gift) "
                 "values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                 uid, json.dumps(all_items, ensure_ascii=False), res["total"], phone, addr, int(time.time()),
                 res["spend"], rname, str(b.get("payment") or "Наличными при получении")[:60],
                 res["subtotal"], total_disc, promo_txt, res["code"] or "", issued or "", gift_txt)
        if res["code"]:
            ex("update promos set used=1 where code=?", res["code"])
        txt = (f"🛒 Заказ #{oid} от {html.escape(u.get('first_name',''))} (@{u.get('username','-')}, ID {uid})\n"
               + "\n".join(f"• {html.escape(i['n'])}" + (f" ({html.escape(i.get('f',''))})" if i.get("f") else "") + f" × {i['q']}" for i in all_items)
               + f"\nСумма: {res['subtotal']} ₽ → Итого: {res['total']} ₽"
               + (f"\n🎁 {html.escape(promo_txt)}" if promo_txt else "")
               + (f"\nОплачено бонусами: {res['spend']}" if res["spend"] else "")
               + f"\n👤 {html.escape(rname)}\n📞 {html.escape(phone)}\n📍 {html.escape(addr)}")
        for x in ADMINS:
            with contextlib.suppress(Exception): await bot.send_message(x, txt)
        return J({"ok": oid, "code": issued})

    # ---------------- админ ----------------
    if not adm: return J({"err": "forbidden"}, 403)

    if a == "admin_data":
        return J({"orders": q("select o.*,u.name,u.uname from orders o left join users u on u.id=o.uid order by o.id desc limit 50"),
                  "reviews": q("select * from reviews order by id desc limit 200"),
                  "settings": {k: setting(k, v) for k, v in DEFAULT_SETTINGS.items()}})

    if a == "prod_save":
        name = str(b.get("name") or "").strip()[:120]
        cat = str(b.get("cat") or "").strip()[:60]
        price = int(b.get("price") or 0); stock = int(b.get("stock") or 0)
        desc = str(b.get("description") or "")[:2000]
        fl = b.get("flavors")
        if isinstance(fl, list): fs = json.dumps([str(x).strip() for x in fl if str(x).strip()], ensure_ascii=False)
        else: fs = json.dumps([x.strip() for x in str(fl or "").split(",") if x.strip()], ensure_ascii=False)
        if not name: return J({"err": "Введите название"})
        old = one("select stock from products where id=?", int(b["id"])) if b.get("id") else None
        if b.get("id"):
            ex("update products set name=?,cat=?,price=?,stock=?,description=?,flavors=? where id=?",
               name, cat, price, stock, desc, fs, int(b["id"]))
            if b.get("photo"): ex("update products set photo=? where id=?", b["photo"], int(b["id"]))
        else:
            ex("insert into products(name,cat,price,stock,photo,description,flavors) values(?,?,?,?,?,?,?)",
               name, cat, price, stock, b.get("photo", ""), desc, fs)
        if old and old["stock"] <= 0 < stock:
            kb = (InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="💨 Открыть VAPE HUB", web_app=WebAppInfo(url=URL))]])
                  if URL.startswith("https://") else None)
            for f in q("select uid from favs where pid=?", int(b["id"])):
                with contextlib.suppress(Exception):
                    await bot.send_message(f["uid"], f"🔔 <b>{html.escape(name)}</b> снова в наличии! Успей заказать.", reply_markup=kb)
    elif a == "prod_del":
        ex("delete from products where id=?", int(b.get("id") or 0))
    elif a == "gv_add":
        ex("insert into giveaways(title,text,prize,ts) values(?,?,?,?)",
           str(b.get("title", ""))[:120], str(b.get("text", ""))[:1000], str(b.get("prize", ""))[:120], int(time.time()))
    elif a == "gv_del":
        ex("delete from giveaways where id=?", int(b.get("id") or 0))
    elif a == "promo_save":
        set_setting("promo_enabled", "1" if b.get("enabled") else "0")
        set_setting("promo_title", str(b.get("title") or DEFAULT_SETTINGS["promo_title"])[:120])
        set_setting("promo_min_total", max(0, int(b.get("min_total") or 0)))
        set_setting("promo_discount", max(0, min(100, int(b.get("discount") or 0))))
        set_setting("promo_points", max(0, int(b.get("points") or 0)))
        set_setting("promo_value", max(0, min(100, int(b.get("promo_value") or 0))))
        set_setting("promo_gift_cat", str(b.get("gift_cat") or "Жидкости")[:60])
    elif a == "review_del":
        ex("delete from reviews where id=?", int(b.get("id") or 0))
    elif a == "order_status":
        o = one("select * from orders where id=?", int(b.get("id") or 0))
        if not o: return J({"err": "Заказ не найден"})
        st = str(b.get("status") or "new")
        if st == "done" and o["status"] != "done":
            bonus = o["total"] // 20
            ex("update users set points=points+? where id=?", bonus, o["uid"])
            ex("insert into point_logs(uid,delta,reason,ts) values(?,?,?,?)", o["uid"], bonus, "Бонус за заказ", int(time.time()))
            rf = (one("select ref from users where id=?", o["uid"]) or {}).get("ref")
            if rf and q("select count(*) c from orders where uid=? and status='done'", o["uid"])[0]["c"] == 0:
                ex("update users set points=points+100 where id=?", rf)
                ex("insert into point_logs(uid,delta,reason,ts) values(?,?,?,?)", rf, 100, "Бонус за приглашение", int(time.time()))
        ex("update orders set status=? where id=?", st, int(b["id"]))
    elif a == "points":
        delta = int(b.get("delta") or 0)
        ex("update users set points=max(0,points+?) where id=?", delta, int(b.get("uid") or 0))
        ex("insert into point_logs(uid,delta,reason,ts) values(?,?,?,?)",
           int(b.get("uid") or 0), delta, "Начисление админом", int(time.time()))
    elif a == "admin" and uid in ADMINS:
        ex("insert or ignore into users(id,name) values(?,'')", int(b.get("uid") or 0))
        ex("update users set admin=? where id=?", int(b.get("on") or 0), int(b.get("uid") or 0))
    return J({"ok": 1})

# ---------------------------------------------------------------- web/telegram
@web.middleware
async def cors(request, handler):
    try:
        resp = web.Response() if request.method == "OPTIONS" else await handler(request)
    except web.HTTPException as e:
        resp = e
    resp.headers.update({"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Content-Type",
                         "Access-Control-Allow-Methods": "POST,GET,OPTIONS"})
    return resp

async def ping(r): return web.Response(text="ok")
async def page(r): return web.FileResponse(os.path.join(D, "index.html"))

async def asset(r):
    f = r.match_info["f"]
    if f not in ("bg.jpg", "logo.jpg"): raise web.HTTPNotFound()
    return web.FileResponse(os.path.join(D, f))

E = lambda i, f: f'<tg-emoji emoji-id="{i}">{f}</tg-emoji>'

@dp.message(CommandStart())
async def start(m, command: CommandObject):
    ar = command.args or ""
    if ar.startswith("ref_") and ar[4:].isdigit() and int(ar[4:]) != m.from_user.id:
        ref = int(ar[4:])
        ex("insert or ignore into users(id,name,uname) values(?,?,?)",
           m.from_user.id, m.from_user.first_name or "", m.from_user.username or "")
        ex("update users set ref=? where id=? and ref is null", ref, m.from_user.id)
    n = html.escape(m.from_user.first_name or "")
    t = (f"{E('5472055112702629499','👋')} Привет, <b>{n}</b>!\n\n"
         "Это <b>VAPE HUB</b> — твой проводник в мир качественного пара прямо в Telegram.\n\n"
         f"{E('5258204546391351475','💰')} <b>Бонусная система:</b> бонусы за заказы, рефералов и акции — их можно тратить на покупки.\n\n"
         f"{E('5445085952194124000','🚗')} <b>Доставка:</b> работаем по всему городу. Стоимость и условия доставки обсуждаем индивидуально.\n\n"
         f"{E('5258011929993026890','👤')} <b>Личный кабинет:</b> история заказов, бонусы, промокоды и реферальная ссылка.\n\n"
         f"{E('5891211339170326418','🕐')} <b>На связи 24/7:</b> работаем круглосуточно, без выходных.\n\n"
         f"{E('5260348422266822411','💬')} <b>Менеджер:</b> всегда поможет с выбором и ответит на вопросы.\n\n"
         f"{E('5884479287171485878','📦')} <b>Ассортимент:</b> одноразки, POD-системы, премиальные жидкости и картриджи.\n\n"
         f"{E('5429139425818854423','🔞')} <b>18+.</b> <i>Информация носит ознакомительный характер.</i>")
    rows = [[InlineKeyboardButton(text="💬 Менеджер", url="https://t.me/gumixizz")]]
    if URL.startswith("https://"):
        rows.insert(0, [InlineKeyboardButton(text="💨 Открыть VAPE HUB", web_app=WebAppInfo(url=URL))])
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    try:
        await m.answer(t, reply_markup=```python
kb)
    except Exception:
        logging.exception("отправка с премиум-эмодзи не удалась, шлю обычными")
        await m.answer(re.sub(r"</?tg-emoji[^>]*>", "", t), reply_markup=kb)

# Временно: админ шлёт боту премиум-эмодзи, бот отвечает их ID. Потом можно удалить.
@dp.message(F.entities)
async def emoji_ids(m):
    ids = [e.custom_emoji_id for e in m.entities if e.type == "custom_emoji"]
    if ids and m.from_user.id in ADMINS:
        await m.answer("\n".join(ids), parse_mode=None)

async def main():
    if not TOKEN:
        raise SystemExit("Не задан BOT_TOKEN (или API_TOKEN). Проверь переменные окружения.")
    app = web.Application(client_max_size=6 * 1024 ** 2, middlewares=[cors])
    app.add_routes([web.get("/", page), web.get("/ping", ping), web.get("/{f}", asset), web.post("/api", api)])
    rn = web.AppRunner(app); await rn.setup()
    logging.info("Переменные окружения (только имена): %s", ", ".join(sorted(os.environ)))
    extra = [int(v) for k, v in os.environ.items() if "PORT" in k.upper() and v.isdigit()]
    for p in dict.fromkeys([PORT, *extra, 8080, 8000, 3000, 80]):
        try:
            await web.TCPSite(rn, "0.0.0.0", p).start(); logging.info("Сайт слушает порт %s", p)
        except OSError:
            logging.warning("Порт %s занят или недоступен", p)
    if URL.startswith("https://"):
        await bot.set_chat_menu_button(menu_button=MenuButtonWebApp(text="Каталог", web_app=WebAppInfo(url=URL)))
    await bot.delete_webhook(drop_pending_updates=True)
    BOT_USER["n"] = (await bot.get_me()).username
    logging.info("Бот запущен: @%s", BOT_USER["n"])
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())