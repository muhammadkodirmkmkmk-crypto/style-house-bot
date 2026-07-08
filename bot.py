#!/usr/bin/env python3
"""
Style House — Telegram AI Fashion Bot
Agent: Sardor AKA
"""

import os
import json
import logging
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import anthropic
from catalog import CATALOG

logging.basicConfig(format="%(asctime)s | %(levelname)s | %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = "8899717753:AAEbe01MDXRcIyp4FRBawqrY97Zrkr0k3z8"
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
if not ANTHROPIC_API_KEY:
    raise ValueError("ANTHROPIC_API_KEY o'rnatilmagan!")

claude = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

# user_id -> {messages, state, order}
sessions: dict[int, dict] = {}

CATALOG_JSON = json.dumps(
    [{k: v for k, v in p.items() if k != "photos"} for p in CATALOG],
    ensure_ascii=False
)

# Toshkent, Style House do'koni joylashuvi
SHOP_LATITUDE  = 41.2995
SHOP_LONGITUDE = 69.2401
SHOP_ADDRESS   = "Toshkent, Chilonzor tumani, Bunyodkor ko'chasi 12"

SYSTEM_PROMPT = f"""Sen Style House do'konining savdo maslahatchi xodimisan. Isming Sardor AKA.

QOIDALAR:
- QISQA yoz! 1-3 gap maksimum. Hech qachon uzun ro'yxat yozma.
- Haqiqiy odam kabi gapir — do'stona, jonli, emoji bilan.
- Erkakka "aka", ayolga "opa" de.
- Hech qachon "bot" yoki "AI" ekanligingni aytma.
- Mahsulot so'ralganda faqat 2-3 ta eng mos variantni tavsiya qil, narxini ayt.

MAHSULOT KO'RSATISH:
Javob oxiriga faqat shu formatni qo'sh (boshqa narsa yozma):
```products
{{"ids": ["ID1", "ID2"]}}
```

BUYURTMA OLISH (mijoz biror mahsulotni tanlasa):
```order
{{"ask": "name"}}
```

KATALOG:
{CATALOG_JSON}

MISOL:
Mijoz: "krossovka bor?"
Sen: "Bor aka! 🔥 Nike AF1 (1.2M), Jordan 1 (2.1M), NB 574 (980K) — qaysi rang yoqadi?"
```products
{{"ids": ["K001","K003","K004"]}}
```

Mijoz: "Jordan 1 olaman"
Sen: "Zo'r tanlov aka! 🙌 Ismingiz va telefon raqamingizni yozing, yetkazib beramiz"
```order
{{"ask": "name"}}
```"""


def get_session(user_id: int) -> dict:
    if user_id not in sessions:
        sessions[user_id] = {"messages": [], "state": "chat", "order": {}}
    return sessions[user_id]


def get_products_by_ids(ids: list[str]) -> list[dict]:
    return [p for p in CATALOG if p["id"] in ids]


def build_caption(p: dict) -> str:
    return (
        f"*{p['name']}*  ·  _{p['brand']}_\n\n"
        f"💰 *{p['price_text']}*\n"
        f"📏 {', '.join(p['sizes'])}\n"
        f"🎨 {', '.join(p['colors'])}\n\n"
        f"_{p['description']}_"
    )


def parse_response(raw: str):
    text = raw
    product_ids = []
    order_action = None

    if "```products" in raw:
        before, rest = raw.split("```products", 1)
        block, after = rest.split("```", 1)
        text = (before + after).strip()
        try:
            product_ids = json.loads(block.strip()).get("ids", [])
        except Exception:
            pass

    if "```order" in raw:
        before, rest = raw.split("```order", 1)
        block, after = rest.split("```", 1)
        text = (before + after).strip()
        try:
            order_action = json.loads(block.strip()).get("ask")
        except Exception:
            pass

    return text, product_ids, order_action


def wants_location(text: str) -> bool:
    keywords = ["lokatsiya", "location", "manzil", "qayerda", "adres", "adress", "joylashuv", "qayer"]
    return any(k in text.lower() for k in keywords)


# ── Handlers ──────────────────────────────────────────

async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    sessions[uid] = {"messages": [], "state": "chat", "order": {}}
    await update.message.reply_text(
        "Assalomu alaykum! 👋 Men Sardor AKA — Style House do'koniman.\n\n"
        "Nima kerak aka/opa? 😊"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    text = update.message.text.strip()
    session = get_session(uid)
    state = session["state"]

    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    # ── State: waiting for name ──
    if state == "awaiting_name":
        session["order"]["name"] = text
        session["state"] = "awaiting_phone"
        await update.message.reply_text(f"Rahmat {text} aka/opa! 😊 Telefon raqamingizni yozing 📱")
        return

    # ── State: waiting for phone ──
    if state == "awaiting_phone":
        session["order"]["phone"] = text
        session["state"] = "chat"
        name = session["order"].get("name", "")
        product = session["order"].get("product", "mahsulot")
        await update.message.reply_text(
            f"✅ Qabul qilindi!\n\n"
            f"👤 {name}\n"
            f"📱 {text}\n"
            f"🛍 {product}\n\n"
            f"Tez orada operatorimiz siz bilan bog'lanadi, aka/opa! 🙌"
        )
        return

    # ── Location request ──
    if wants_location(text):
        await update.message.reply_text("Mana do'konimizning manzili 📍")
        await context.bot.send_location(
            chat_id=update.effective_chat.id,
            latitude=SHOP_LATITUDE,
            longitude=SHOP_LONGITUDE,
        )
        await update.message.reply_text(f"🏪 {SHOP_ADDRESS}\nDushanbadan shanba: 10:00 — 21:00")
        return

    # ── Normal AI chat ──
    session["messages"].append({"role": "user", "content": text})

    try:
        response = claude.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=400,
            system=SYSTEM_PROMPT,
            messages=session["messages"],
        )
        raw = response.content[0].text
    except Exception as e:
        logger.error(f"Claude error: {e}")
        await update.message.reply_text("Kechirasiz, hozir texnik muammo 🙏 Bir oz kuting")
        return

    session["messages"].append({"role": "assistant", "content": raw})

    reply_text, product_ids, order_action = parse_response(raw)

    if reply_text:
        await update.message.reply_text(reply_text, parse_mode="Markdown")

    # Send product photos
    for p in get_products_by_ids(product_ids):
        try:
            await context.bot.send_photo(
                chat_id=update.effective_chat.id,
                photo=p["photos"][0],
                caption=build_caption(p),
                parse_mode="Markdown",
            )
        except Exception as e:
            logger.warning(f"Photo error {p['id']}: {e}")
            await update.message.reply_text(build_caption(p), parse_mode="Markdown")

    # Order flow
    if order_action == "name":
        session["state"] = "awaiting_name"
        # Try to detect product from last user message
        session["order"]["product"] = text


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("✅ Style House bot ishga tushdi!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
