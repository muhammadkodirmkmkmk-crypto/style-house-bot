#!/usr/bin/env python3
import os, json, logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import anthropic
from catalog import CATALOG

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = "8899717753:AAEbe01MDXRcIyp4FRBawqrY97Zrkr0k3z8"
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
if not ANTHROPIC_API_KEY:
    raise ValueError("ANTHROPIC_API_KEY kerak!")

claude = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
sessions: dict[int, dict] = {}

CATALOG_JSON = json.dumps(
    [{k: v for k, v in p.items() if k != "photos"} for p in CATALOG],
    ensure_ascii=False
)

SHOP_LATITUDE  = 41.2995
SHOP_LONGITUDE = 69.2401
SHOP_ADDRESS   = "Toshkent, Chilonzor tumani, Bunyodkor ko'chasi 12"

SYSTEM_PROMPT = """Sen Style House kiyim do'konining savdo maslahatchisi Sardor AKAsan.

QOIDALAR:
- JUDA QISQA yoz! 1-3 gap maksimum. Hech qachon uzun ro'yxat yozma.
- Do'stona, jonli, emoji bilan gapir.
- Faqat "aka" de. Hech qachon "opa" yoki "aka/opa" yozma. FAQAT "aka".
- Hech qachon "bot" yoki "AI" ekanligingni aytma.
- Mahsulot so'ralganda faqat 2-3 ta mos variantni narxi bilan ayt.

MAHSULOT KO'RSATISH - javob oxiriga faqat shu blokni qo'sh:
```products
{"ids": ["ID1", "ID2"]}
```

BUYURTMA OLISH (mijoz mahsulot tanlasa):
```order
{"ask": "name"}
```

KATALOG:
""" + CATALOG_JSON + """

MISOL:
Mijoz: "futbolka bor?"
Sen: "Bor aka! Supreme (680K), Stone Island (1.1M), Essentials (890K) — qaysi yoqadi? 🔥"
```products
{"ids": ["T001","T002","T003"]}
```"""


def get_session(uid):
    if uid not in sessions:
        sessions[uid] = {"messages": [], "state": "chat", "order": {}}
    return sessions[uid]


def build_caption(p):
    return (
        f"*{p['name']}*  ·  _{p['brand']}_\n\n"
        f"💰 *{p['price_text']}*\n"
        f"📏 {', '.join(p['sizes'])}\n"
        f"🎨 {', '.join(p['colors'])}\n\n"
        f"_{p['description']}_"
    )


def parse_response(raw):
    text, ids, order = raw, [], None
    if "```products" in raw:
        before, rest = raw.split("```products", 1)
        block, after = rest.split("```", 1)
        text = (before + after).strip()
        try: ids = json.loads(block.strip()).get("ids", [])
        except: pass
    if "```order" in raw:
        before, rest = raw.split("```order", 1)
        block, after = rest.split("```", 1)
        text = (before + after).strip()
        try: order = json.loads(block.strip()).get("ask")
        except: pass
    return text, ids, order


def is_location(text):
    t = text.lower()
    keywords = [
        "lokatsiya","location","manzil","qayerda","qayer","adres","joylashuv",
        "\u043b\u043e\u043a\u0430\u0446\u0438\u044f","\u043b\u043e\u043a\u0430\u0446\u0438\u044e",
        "\u0430\u0434\u0440\u0435\u0441","\u0433\u0434\u0435 \u043d\u0430\u0445\u043e\u0434"
    ]
    return any(k in t for k in keywords)


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    sessions[uid] = {"messages": [], "state": "chat", "order": {}}
    await update.message.reply_text(
        "Assalomu alaykum! 👋 Men Sardor AKA — Style House do'koniman.\nNima kerak aka? 😊"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = update.message.text.strip()
    session = get_session(uid)
    state = session["state"]

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    # Lokatsiya - har qanday holatda
    if is_location(text):
        await update.message.reply_text("Mana do'konimiz aka! 📍")
        await context.bot.send_location(chat_id=update.effective_chat.id,
            latitude=SHOP_LATITUDE, longitude=SHOP_LONGITUDE)
        await update.message.reply_text(f"🏪 {SHOP_ADDRESS}\nIsh vaqti: 10:00 — 21:00")
        return

    # Ism kutilmoqda
    if state == "awaiting_name":
        session["order"]["name"] = text
        session["state"] = "awaiting_phone"
        await update.message.reply_text(f"Rahmat {text} aka! 😊 Telefon raqamingizni yozing 📱")
        return

    # Telefon kutilmoqda
    if state == "awaiting_phone":
        session["order"]["phone"] = text
        session["state"] = "chat"
        name = session["order"].get("name", "")
        product = session["order"].get("product", "Mahsulot")
        await update.message.reply_text(
            f"Qabul qilindi aka! ✅\n\n"
            f"👤 {name}\n📱 {text}\n🛍 {product}\n\n"
            f"Tez orada operatorimiz bog'lanadi! 🙌"
        )
        return

    # AI suhbat
    session["messages"].append({"role": "user", "content": text})
    try:
        resp = claude.messages.create(
            model="claude-sonnet-4-6", max_tokens=400,
            system=SYSTEM_PROMPT, messages=session["messages"]
        )
        raw = resp.content[0].text
    except Exception as e:
        logger.error(f"Claude: {e}")
        await update.message.reply_text("Kechirasiz, texnik muammo 🙏")
        return

    session["messages"].append({"role": "assistant", "content": raw})
    reply_text, product_ids, order_action = parse_response(raw)

    if reply_text:
        await update.message.reply_text(reply_text, parse_mode="Markdown")

    for p in [x for x in CATALOG if x["id"] in product_ids]:
        try:
            await context.bot.send_photo(
                chat_id=update.effective_chat.id,
                photo=p["photos"][0], caption=build_caption(p), parse_mode="Markdown"
            )
        except Exception as e:
            logger.warning(f"Photo error {p['id']}: {e}")
            await update.message.reply_text(build_caption(p), parse_mode="Markdown")

    if order_action == "name":
        session["state"] = "awaiting_name"
        session["order"]["product"] = text


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("Style House bot ishga tushdi!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
