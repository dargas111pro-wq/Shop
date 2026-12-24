import os, json, hmac, hashlib, sqlite3, html, time, asyncio, contextlib, logging, re
from urllib.parse import parse_qsl
from aiohttp import web
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import (InlineKeyboardMarkup, InlineKeyboardButton,
                           WebAppInfo, MenuButtonWebApp)

TOKEN = os.getenv("BOT_TOKEN") or os.environ["API_TOKEN"]
ADMINS = {int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()}
URL = os.getenv("WEBAPP_URL", "")
PORT = int(os.getenv("PORT", "8080"))
D = os.path.dirname(os.path.abspath(__file__))
# Сообщения покупателю при смене статуса заказа. Пустая строка = не отправлять.
NOTIFY = {"work": "🛠 Ваш заказ #{id} в работе", "done": "✅ Ваш заказ #{id} доставлен. Спасибо за покупку!", "cancel": "❌ Ваш заказ #{id} отменён"}
logging.basicConfig(level=logging.INFO)
if not URL.startswith("https://"): logging.warning("WEBAPP_URL не задан или не https: кнопка мини-приложения отключена")

DD = os.getenv("DATA_DIR", D); os.makedirs(DD, exist_ok=True)
db = sqlite3.connect(os.path.join(DD, "shop.db"), check_same_thread=False)
db.row_factory = sqlite3.Row
db.executescript("""
create table if not exists users(id integer primary key,name text,uname text,avatar text,points integer default 0,admin integer default 0);
create table if not exists products(id integer primary key autoincrement,name text,cat text,price integer,stock integer,photo text);
create table if not exists orders(id integer primary key autoincrement,uid integer,items text,total integer,phone text,addr text,status text default 'new',ts integer);
create table if not exists giveaways(id integer primary key autoincrement,title text,text text,prize text,ts integer);
""")
for c in ("ref integer", "rname text", "phone text", "addr text"):
    with contextlib.suppress(Exception): db.execute("alter table users add column " + c)
with contextlib.suppress(Exception): db.execute("alter table orders add column bonus integer default 0")
with contextlib.suppress(Exception): db.execute("alter table products add column flavors text")
for c in ("old_price integer", "chars text", "descr text", "badge text", "gift integer default 0"):
    with contextlib.suppress(Exception): db.execute("alter table products add column " + c)
db.execute("create table if not exists reviews(id integer primary key autoincrement, pid integer, uid integer, name text, stars integer, text text, photos text, ts integer)")
db.execute("create table if not exists notify(uid integer, pid integer, v text, primary key(uid,pid,v))")
db.execute("create table if not exists settings(k text primary key, v text)")
db.execute("create table if not exists plog(id integer primary key autoincrement, uid integer, delta integer, bal integer, note text, ts integer)")
db.execute("create table if not exists favs(uid integer, pid integer, primary key(uid,pid))")
db.commit()

def q(sql, *a):
    return [dict(r) for r in db.execute(sql, a).fetchall()]

def ex(sql, *a):
    c = db.execute(sql, a); db.commit(); return c.lastrowid

def padd(uid, delta, note):
    ex("update users set points=max(0,points+?) where id=?", delta, uid)
    bal = q("select points from users where id=?", uid)[0]["points"]
    ex("insert into plog(uid,delta,bal,note,ts) values(?,?,?,?,?)", uid, delta, bal, note, int(time.time()))

def take(pid, f, n):
    pr = q("select flavors from products where id=?", pid)
    if not pr: return
    fl = json.loads(pr[0]["flavors"] or "[]")
    if fl:
        for x in fl:
            if x["n"] == f: x["s"] -= n
        ex("update products set flavors=?, stock=? where id=?", json.dumps(fl, ensure_ascii=False), sum(x["s"] for x in fl), pid)
    else:
        ex("update products set stock=stock-? where id=?", n, pid)

def cfg(k, d=""):
    r = q("select v from settings where k=?", k)
    return r[0]["v"] if r else d

def uid_of(w):
    w = str(w or "").strip().lstrip("@")
    if w.isdigit(): return int(w)
    r = q("select id from users where lower(uname)=lower(?)", w)
    return r[0]["id"] if r else None

LV = [("Бронза", 0, 0), ("Серебро", 15000, 3), ("Золото", 40000, 5)]  # (название, сумма покупок ₽, скидка %)
BOT_USER = {}

def level(uid):
    s = q("select coalesce(sum(total),0) t from orders where uid=? and status='done'", uid)[0]["t"]
    return s, max(j for j, l in enumerate(LV) if s >= l[1])

J = lambda d, s=200: web.json_response(d, status=s)

def auth(init):
    d = dict(parse_qsl(init)); h = d.pop("hash", "")
    s = "\n".join(f"{k}={v}" for k, v in sorted(d.items()))
    k = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(hmac.new(k, s.encode(), hashlib.sha256).hexdigest(), h):
        return None
    return json.loads(d["user"])

bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

async def push(uid, text):
    kb = (InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="💨 Открыть VAPE HUB", web_app=WebAppInfo(url=URL))]])
          if URL.startswith("https://") else None)
    with contextlib.suppress(Exception): await bot.send_message(uid, text, reply_markup=kb)

async def api(r):
    b = await r.json(); u = auth(b.get("init", ""))
    if not u: return J({"err": "auth"}, 401)
    uid = u["id"]; a = b.get("act")
    ex("insert or ignore into users(id,name,uname) values(?,?,?)", uid, u.get("first_name", ""), u.get("username", ""))
    adm = uid in ADMINS or bool(q("select 1 from users where id=? and admin=1", uid))

    if a == "init":
        sp, lv = level(uid)
        fr = q("select count(*) c from users where ref=?", uid)[0]["c"]
        ea = q("select count(distinct u.id) c from users u join orders o on o.uid=u.id and o.status='done' where u.ref=?", uid)[0]["c"] * 100
        sold = {}
        for o in q("select items from orders where status!='cancel'"):
            for i in json.loads(o["items"]): sold[i["id"]] = sold.get(i["id"], 0) + i["q"]
        rt = {x["pid"]: x for x in q("select pid, avg(stars) a, count(*) c from reviews group by pid")}
        prods = [dict(p, sold=sold.get(p["id"], 0), rating=round(rt[p["id"]]["a"], 1) if p["id"] in rt else 0, rcount=rt[p["id"]]["c"] if p["id"] in rt else 0)
                 for p in q("select * from products order by id desc")]
        return J({"spent": sp, "lv": lv, "levels": LV, "bot": BOT_USER.get("n", ""), "friends": fr, "earned": ea,
                  "cfg": {"gift_text": cfg("gift_text", "АКЦИЯ: возьми жидкость в подарок к покупке либо скидку вместо подарка"), "gift_disc": int(cfg("gift_disc", "200") or 0), "rev_buyers": cfg("rev_buyers") == "1"},
                  "nf": [f'{x["pid"]}|{x["v"]}' for x in q("select pid,v from notify where uid=?", uid)],
                  "me": q("select * from users where id=?", uid)[0], "tg_photo": u.get("photo_url"), "admin": adm,
                  "hist": q("select * from plog where uid=? order by id desc limit 60", uid), "tickets": q("select coalesce(sum(total/500),0) t from orders where uid=? and status='done'", uid)[0]["t"], "products": prods, "favs": [r["pid"] for r in q("select pid from favs where uid=?", uid)],
                  "giveaways": q("select * from giveaways order by id desc"),
                  "orders": q("select * from orders where uid=? and (ts>? or status in ('new','work')) order by id desc", uid, int(time.time()) - 30 * 86400)})
    if a == "avatar":
        if not str(b.get("img", "")).startswith("data:image/"): return J({"err": "bad"}, 400)
        ex("update users set avatar=? where id=?", b["img"][:400000], uid); return J({"ok": 1})
    if a == "fav_clear":
        ex("delete from favs where uid=?", uid); return J({"ok": 1})
    if a == "fav":
        pid = int(b["id"])
        if q("select 1 from favs where uid=? and pid=?", uid, pid): ex("delete from favs where uid=? and pid=?", uid, pid)
        else: ex("insert into favs(uid,pid) values(?,?)", uid, pid)
        return J({"ok": 1})
    if a == "reviews":
        rs = q("select id,name,stars,text,photos,ts from reviews where pid=? order by id desc limit 50", int(b["pid"]))
        for x in rs: x["photos"] = json.loads(x["photos"] or "[]")
        return J({"reviews": rs})
    if a == "review_add":
        pid = int(b["pid"]); st = max(1, min(5, int(b["stars"])))
        if cfg("rev_buyers") == "1" and not q("select 1 from orders where uid=? and status='done' and items like ?", uid, f'%"id": {pid},%'):
            return J({"err": "Отзыв можно оставить после выполненного заказа с этим товаром"})
        ph = [x for x in (b.get("photos") or [])[:3] if str(x).startswith("data:image/") and len(x) < 400000]
        ex("insert into reviews(pid,uid,name,stars,text,photos,ts) values(?,?,?,?,?,?,?)",
           pid, uid, (u.get("first_name") or "")[:40], st, str(b.get("text", ""))[:1000], json.dumps(ph), int(time.time()))
        return J({"ok": 1})
    if a == "notify":
        pid = int(b["pid"]); v = str(b.get("v") or "")
        if q("select 1 from notify where uid=? and pid=? and v=?", uid, pid, v): ex("delete from notify where uid=? and pid=? and v=?", uid, pid, v)
        else: ex("insert into notify(uid,pid,v) values(?,?,?)", uid, pid, v)
        return J({"ok": 1})
    if a == "contacts":
        ex("update users set rname=?,phone=?,addr=? where id=?", b["rname"][:60], b["phone"][:30], b["addr"][:300], uid)
        return J({"ok": 1})
    if a == "order":
        its, tot, pb, need = [], 0, 0, {}
        D_ = int(cfg("gift_disc", "200") or 0)

        def add_line(p, f, qty, price, mark=""):
            its.append({"id": p["id"], "f": f, "n": mark + p["name"] + (f" ({f})" if f else ""), "q": qty, "p": price})
            need[(p["id"], f)] = need.get((p["id"], f), 0) + qty
        for i in b["items"]:
            qty = int(i["qty"]); f = str(i.get("f") or "")
            p = q("select * from products where id=?", i["id"])
            if not p or qty < 1: return J({"err": "Товар недоступен"})
            p = p[0]; price = p["price"]; pm = i.get("promo") or {}
            if p["gift"] and pm.get("mode") == "disc": price = max(0, price - D_)
            add_line(p, f, qty, price); tot += price * qty
            if p["gift"] and pm.get("mode") in ("gift", "disc"): pb += price * qty
            if p["gift"] and pm.get("mode") == "gift":
                g = q("select * from products where id=? and cat='Жидкости'", int(pm.get("gid") or 0))
                if not g: return J({"err": "Подарок недоступен"})
                add_line(g[0], str(pm.get("gf") or ""), qty, 0, "🎁 ")
        for (pid_, f), n in need.items():
            p = q("select * from products where id=?", pid_)[0]; fl = json.loads(p["flavors"] or "[]")
            fx = next((x for x in fl if x["n"] == f), None)
            if (fl and (not fx or fx["s"] < n)) or (not fl and p["stock"] < n):
                return J({"err": "Нет в наличии: " + p["name"] + (f" ({f})" if f else "")})
        if not its: return J({"err": "Корзина пуста"})
        sp_, lv = level(uid); sub = tot; tot = sub - sub * LV[lv][2] // 100
        pts = q("select points from users where id=?", uid)[0]["points"]
        spend = min(pts, max(0, tot - pb) * 15 // 100) if b.get("spend") else 0
        tot -= spend
        for i in its: take(i["id"], i["f"], i["q"])
        oid = ex("insert into orders(uid,items,total,phone,addr,ts,bonus) values(?,?,?,?,?,?,?)",
                 uid, json.dumps(its, ensure_ascii=False), tot, b["phone"][:30], b["addr"][:300], int(time.time()), spend)
        if spend: padd(uid, -spend, f"Оплата заказа #{oid}")
        txt = (f"🛒 Заказ #{oid} от {html.escape(u.get('first_name',''))} (@{u.get('username','-')}, ID {uid})\n"
               + "\n".join(f"• {html.escape(i['n'])} × {i['q']}" for i in its)
               + f"\nИтого: {tot} ₽" + (f" (оплачено бонусами: {spend})" if spend else "") + f"\n📞 {html.escape(b['phone'])}\n📍 {html.escape(b['addr'])}")
        for x in ADMINS:
            with contextlib.suppress(Exception): await bot.send_message(x, txt)
        return J({"ok": oid})

    if not adm: return J({"err": "forbidden"}, 403)
    if a == "prod_save":
        pid = int(b["id"]) if b.get("id") else 0
        oldp = q("select * from products where id=?", pid) if pid else []
        ofl = json.loads(oldp[0]["flavors"] or "[]") if oldp else []
        oav = {x["n"]: x["s"] for x in ofl} if ofl else ({"": oldp[0]["stock"]} if oldp else {})
        fl = []
        for ln in str(b.get("vars", b.get("flavors", ""))).splitlines():
            ln = ln.strip()
            if not ln: continue
            sep = "|" if "|" in ln else ":"
            n_, _, s_ = ln.rpartition(sep) if sep in ln else (ln, "", "0")
            fl.append({"n": n_.strip()[:60], "s": int(s_.strip()) if s_.strip().isdigit() else 0})
        stock = sum(x["s"] for x in fl) if fl else max(0, int(b.get("stock") or 0))
        v = (str(b["name"])[:120], b["cat"], int(b["price"]), stock, json.dumps(fl, ensure_ascii=False), int(b.get("old") or 0),
             str(b.get("chars", ""))[:80], str(b.get("descr", ""))[:2000], b.get("badge") if b.get("badge") in ("TOP", "HIT", "NEW") else "", 1 if b.get("gift") else 0)
        if pid:
            ex("update products set name=?,cat=?,price=?,stock=?,flavors=?,old_price=?,chars=?,descr=?,badge=?,gift=? where id=?", *v, pid)
            if b.get("photo"): ex("update products set photo=? where id=?", b["photo"], pid)
            elif b.get("pdel"): ex("update products set photo='' where id=?", pid)
        else:
            pid = ex("insert into products(name,cat,price,stock,flavors,old_price,chars,descr,badge,gift,photo) values(?,?,?,?,?,?,?,?,?,?,?)", *v, b.get("photo", ""))
        nm = html.escape(str(b["name"])); sent = set()
        for vn, s in ({x["n"]: x["s"] for x in fl} if fl else {"": stock}).items():
            if oldp and s > 0 and oav.get(vn, 0) <= 0:
                for r_ in q("select uid from notify where pid=? and v=?", pid, vn):
                    await push(r_["uid"], f"🔔 <b>{nm}</b>" + (f" ({html.escape(vn)})" if vn else "") + " снова в наличии! Успей заказать."); sent.add(r_["uid"])
                ex("delete from notify where pid=? and v=?", pid, vn)
        if oldp and oldp[0]["stock"] <= 0 < stock:
            for f_ in q("select uid from favs where pid=?", pid):
                if f_["uid"] not in sent: await push(f_["uid"], f"🔔 <b>{nm}</b> снова в наличии! Успей заказать.")
    elif a == "prod_del": ex("delete from products where id=?", b["id"])
    elif a == "gv_add":
        ex("insert into giveaways(title,text,prize,ts) values(?,?,?,?)", b["title"], b["text"], b["prize"], int(time.time()))
    elif a == "gv_del": ex("delete from giveaways where id=?", b["id"])
    elif a == "orders":
        return J({"orders": q("select o.*,u.name,u.uname from orders o left join users u on u.id=o.uid order by o.id desc limit 100")})
    elif a == "order_del": ex("delete from orders where id=? and status in ('done','cancel')", int(b["id"]))
    elif a == "orders_clear": ex("delete from orders where status='done'")
    elif a == "reviews_all":
        rs = q("select r.id,r.stars,r.text,r.photos,r.ts,r.name,p.name pname from reviews r left join products p on p.id=r.pid order by r.id desc limit 100")
        for x in rs: x["photos"] = json.loads(x["photos"] or "[]")
        return J({"reviews": rs})
    elif a == "review_del": ex("delete from reviews where id=?", int(b["id"]))
    elif a == "admins": return J({"admins": q("select id,name,uname from users where admin=1"), "owners": sorted(ADMINS)})
    elif a == "settings":
        for k_ in ("gift_text", "gift_disc", "rev_buyers"):
            if k_ in b: ex("insert or replace into settings(k,v) values(?,?)", k_, str(b[k_])[:600])
    elif a == "order_status":
        o = q("select * from orders where id=?", b["id"])[0]
        if b["status"] == "done" and o["status"] != "done":
            if o["total"] // 20: padd(o["uid"], o["total"] // 20, f"Начисление за заказ #{o['id']}")
            rf = q("select ref from users where id=?", o["uid"])[0]["ref"]
            if rf and q("select count(*) c from orders where uid=? and status='done'", o["uid"])[0]["c"] == 0:
                padd(rf, 100, "Бонус за приглашённого друга")
        if b["status"] == "cancel" and o["status"] != "cancel":
            for i in json.loads(o["items"]): take(i["id"], i.get("f", ""), -i["q"])
        if b["status"] == "cancel" and o["status"] != "cancel" and o["bonus"]:
            padd(o["uid"], o["bonus"], f"Возврат бонусов за заказ #{o['id']}")
        ex("update orders set status=? where id=?", b["status"], b["id"])
        msg = NOTIFY.get(b["status"])
        if msg and o["status"] != b["status"]: await push(o["uid"], msg.format(id=o["id"]))
    elif a == "points":
        t_ = uid_of(b.get("who") or b.get("uid"))
        if not t_: return J({"err": "Пользователь не найден (он должен хотя бы раз открыть бота)"})
        padd(t_, int(b["delta"]), "Корректировка администратором")
    elif a == "admin" and uid in ADMINS:
        t_ = uid_of(b.get("who") or b.get("uid"))
        if not t_: return J({"err": "Пользователь не найден (он должен хотя бы раз открыть бота)"})
        ex("insert or ignore into users(id,name) values(?,'')", t_)
        ex("update users set admin=? where id=?", int(b["on"]), t_)
    return J({"ok": 1})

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
        ex("insert or ignore into users(id,name,uname,ref) values(?,?,?,?)",
           m.from_user.id, m.from_user.first_name or "", m.from_user.username or "", int(ar[4:]))
    n = html.escape(m.from_user.first_name or "")
    t = (f"{E('5472055112702629499','👋')} Привет, <b>{n}</b>!\n\n"
         "Это <b>VAPE HUB</b> — твой проводник в мир качественного пара прямо в Telegram.\n\n"
         f"{E('5258204546391351475','💰')} <b>Бонусная система:</b> крути колесо каждый день и забирай бонусы, которыми можно оплачивать свои покупки.\n\n"
         f"{E('5445085952194124000','🚗')} <b>Доставка:</b> работаем по всему городу. Стоимость и условия доставки обсуждаем индивидуально — зависит от района и времени.\n\n"
         f"{E('5258011929993026890','👤')} <b>Личный кабинет:</b> удобное управление адресами и отслеживание статуса заказа в пару кликов.\n\n"
         f"{E('5891211339170326418','🕐')} <b>На связи 24/7:</b> работаем круглосуточно, без выходных.\n\n"
         f"{E('5260348422266822411','💬')} <b>Менеджер:</b> вежливый и компетентный сотрудник всегда поможет с выбором и ответит на вопросы.\n\n"
         f"{E('5884479287171485878','📦')} <b>Ассортимент:</b> одноразки, POD-системы, премиальные жидкости и картриджи — всё в наличии.\n\n"
         f"{E('5429139425818854423','🔞')} <b>18+.</b> <i>Информация носит ознакомительный характер.</i>")
    rows = [[InlineKeyboardButton(text="💬 Менеджер", url="https://t.me/gumixizz")]]
    if URL.startswith("https://"):
        rows.insert(0, [InlineKeyboardButton(text="💨 Открыть VAPE HUB", web_app=WebAppInfo(url=URL))])
    kb = InlineKeyboardMarkup(inline_keyboard=rows)
    try:
        await m.answer(t, reply_markup=kb)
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
